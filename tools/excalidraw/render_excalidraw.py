"""Render Excalidraw JSON to PNG using Playwright + headless Chromium.

Usage:
    cd .claude/skills/excalidraw-diagram/references
    uv run python render_excalidraw.py <path-to-file.excalidraw> [--output path.png] [--scale 2] [--width 1920]

First-time setup:
    cd .claude/skills/excalidraw-diagram/references
    uv sync
    uv run playwright install chromium
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path
from shutil import which


def validate_excalidraw(data: dict) -> list[str]:
    """Validate Excalidraw JSON structure. Returns list of errors (empty = valid)."""
    errors: list[str] = []

    if data.get("type") != "excalidraw":
        errors.append(f"Expected type 'excalidraw', got '{data.get('type')}'")

    if "elements" not in data:
        errors.append("Missing 'elements' array")
    elif not isinstance(data["elements"], list):
        errors.append("'elements' must be an array")
    elif len(data["elements"]) == 0:
        errors.append("'elements' array is empty — nothing to render")

    return errors


def compute_bounding_box(elements: list[dict]) -> tuple[float, float, float, float]:
    """Compute bounding box (min_x, min_y, max_x, max_y) across all elements."""
    min_x = float("inf")
    min_y = float("inf")
    max_x = float("-inf")
    max_y = float("-inf")

    for el in elements:
        if el.get("isDeleted"):
            continue
        x = el.get("x", 0)
        y = el.get("y", 0)
        w = el.get("width", 0)
        h = el.get("height", 0)

        # For arrows/lines, points array defines the shape relative to x,y
        if el.get("type") in ("arrow", "line") and "points" in el:
            for px, py in el["points"]:
                min_x = min(min_x, x + px)
                min_y = min(min_y, y + py)
                max_x = max(max_x, x + px)
                max_y = max(max_y, y + py)
        else:
            min_x = min(min_x, x)
            min_y = min(min_y, y)
            max_x = max(max_x, x + abs(w))
            max_y = max(max_y, y + abs(h))

    if min_x == float("inf"):
        return (0, 0, 800, 600)

    return (min_x, min_y, max_x, max_y)


def render(
    excalidraw_path: Path,
    output_path: Path | None = None,
    scale: int = 2,
    max_width: int = 1920,
) -> Path:
    """Render an .excalidraw file to PNG. Returns the output PNG path."""
    # Import playwright here so validation errors show before import errors
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: playwright not installed.", file=sys.stderr)
        print("Run: cd .claude/skills/excalidraw-diagram/references && uv sync && uv run playwright install chromium", file=sys.stderr)
        sys.exit(1)

    # Read and validate
    raw = excalidraw_path.read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON in {excalidraw_path}: {e}", file=sys.stderr)
        sys.exit(1)

    errors = validate_excalidraw(data)
    if errors:
        print(f"ERROR: Invalid Excalidraw file:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    # Compute viewport size from element bounding box
    elements = [e for e in data["elements"] if not e.get("isDeleted")]
    min_x, min_y, max_x, max_y = compute_bounding_box(elements)
    padding = 80
    diagram_w = max_x - min_x + padding * 2
    diagram_h = max_y - min_y + padding * 2

    # Cap viewport width, let height be natural
    vp_width = min(int(diagram_w), max_width)
    vp_height = max(int(diagram_h), 600)

    # Output path
    if output_path is None:
        output_path = excalidraw_path.with_suffix(".png")

    # Template path (same directory as this script)
    template_path = Path(__file__).parent / "render_template.html"
    if not template_path.exists():
        print(f"ERROR: Template not found at {template_path}", file=sys.stderr)
        sys.exit(1)

    template_url = template_path.as_uri()

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(headless=True)
        except Exception as e:
            system_browser = next(
                (path for name in ("google-chrome", "chromium", "chromium-browser") if (path := which(name))),
                None,
            )
            if system_browser is None:
                if "Executable doesn't exist" in str(e) or "browserType.launch" in str(e):
                    print("ERROR: No Playwright or system Chromium browser found.", file=sys.stderr)
                    print("Install Google Chrome/Chromium or run: uv run playwright install chromium", file=sys.stderr)
                    sys.exit(1)
                raise
            browser = p.chromium.launch(headless=True, executable_path=system_browser)

        page = browser.new_page(
            viewport={"width": vp_width, "height": vp_height},
            device_scale_factor=scale,
        )

        # Load the template
        page.goto(template_url)

        # Wait for the ES module to load (imports from esm.sh)
        page.wait_for_function("window.__moduleReady === true", timeout=30000)

        # Inject the diagram data and render
        json_str = json.dumps(data)
        result = page.evaluate(f"window.renderDiagram({json_str})")

        if not result or not result.get("success"):
            error_msg = result.get("error", "Unknown render error") if result else "renderDiagram returned null"
            print(f"ERROR: Render failed: {error_msg}", file=sys.stderr)
            browser.close()
            sys.exit(1)

        # Wait for render completion signal
        page.wait_for_function("window.__renderComplete === true", timeout=15000)

        # Grab the exported SVG markup and its dimensions.
        svg = page.evaluate("document.querySelector('#root svg').outerHTML")
        svg_w = page.evaluate("document.querySelector('#root svg').getAttribute('width')")
        svg_h = page.evaluate("document.querySelector('#root svg').getAttribute('height')")
        if not svg:
            print("ERROR: No SVG element found after render.", file=sys.stderr)
            browser.close()
            sys.exit(1)

        # The exported SVG references its @font-face woff2 files by remote URL
        # (esm.sh). Screenshotting the live SVG races/fails on those loads and
        # falls back to serif. Inline the local woff2 files as base64 data URIs so
        # the font travels inside the SVG, then rasterize it via a self-contained
        # <img>, which reliably paints the embedded font.
        svg = _inline_fonts(svg)

        b64_svg = base64.b64encode(svg.encode("utf-8")).decode("ascii")
        img_html = (
            '<!DOCTYPE html><body style="margin:0;background:#fff">'
            f'<img id="render" width="{svg_w}" height="{svg_h}" '
            f'src="data:image/svg+xml;base64,{b64_svg}"></body>'
        )
        img_page = browser.new_page(device_scale_factor=scale)
        img_page.set_content(img_html)
        img_page.wait_for_timeout(600)
        img_el = img_page.query_selector("#render")
        if img_el is None:
            print("ERROR: Failed to rasterize SVG.", file=sys.stderr)
            browser.close()
            sys.exit(1)
        img_el.screenshot(path=str(output_path))
        browser.close()

    return output_path


# Local directory holding the Excalidraw woff2 font files, laid out as
# fonts/<Family>/<file>.woff2 (vendored from @excalidraw/excalidraw/dist/prod/fonts).
# These are inlined into the exported SVG so rendered text uses the hand-drawn
# fonts instead of a serif fallback.
_FONT_PKG_DIR = Path(__file__).parent / "fonts"


def _inline_fonts(svg: str) -> str:
    """Replace remote woff2 @font-face URLs in an exported SVG with base64 data URIs
    sourced from the locally installed Excalidraw font files."""
    import re

    # Match any .../fonts/<Family>/<file>.woff2 URL in the SVG's @font-face blocks.
    pattern = re.compile(r'(https?://[^"\')\s]*?/fonts/([^/]+)/([^"\')\s]+\.woff2))')
    seen: dict[str, str] = {}

    def to_data_uri(url: str, family: str, filename: str) -> str | None:
        local = _FONT_PKG_DIR / family / filename
        if not local.exists():
            return None
        encoded = base64.b64encode(local.read_bytes()).decode("ascii")
        return f"data:font/woff2;base64,{encoded}"

    for full_url, family, filename in pattern.findall(svg):
        if full_url in seen:
            continue
        data_uri = to_data_uri(full_url, family, filename)
        if data_uri:
            seen[full_url] = data_uri

    for url, data_uri in seen.items():
        svg = svg.replace(url, data_uri)
    return svg


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Excalidraw JSON to PNG")
    parser.add_argument("input", type=Path, help="Path to .excalidraw JSON file")
    parser.add_argument("--output", "-o", type=Path, default=None, help="Output PNG path (default: same name with .png)")
    parser.add_argument("--scale", "-s", type=int, default=2, help="Device scale factor (default: 2)")
    parser.add_argument("--width", "-w", type=int, default=1920, help="Max viewport width (default: 1920)")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"ERROR: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    png_path = render(args.input, args.output, args.scale, args.width)
    print(str(png_path))


if __name__ == "__main__":
    main()
