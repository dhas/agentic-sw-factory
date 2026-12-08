# Excalidraw drawing tools

Tooling for creating the figures in this repo. Two parts:

1. **Authoring guidance** (`SKILL.md`, `color-palette.md`, `element-templates.md`,
   `json-schema.md`) — tells a coding agent how to produce `.excalidraw` JSON in
   this project's hand-drawn house style.
2. **Render pipeline** (`render_excalidraw.py`, `render_template.html`,
   `excalidraw-render-bundle.js`, `fonts/`) — turns a `.excalidraw` file into a
   PNG so the result can be inspected and iterated on.

Figures live in `../../img/` as paired `name.excalidraw` (source, editable) and
`name.png` (what the document embeds). Always commit both.

## Setup (once)

Requires [`uv`](https://docs.astral.sh/uv/) and a Chromium/Chrome browser.

```bash
cd tools/excalidraw
uv sync                         # install Python deps (Playwright)
uv run playwright install chromium   # or rely on a system google-chrome/chromium
```

That's all you need to **render**. The Excalidraw render bundle and the fonts are
vendored here, so `npm install` is NOT required.

## Render a figure

```bash
cd tools/excalidraw
uv run python render_excalidraw.py ../../img/sw-dev-cycle.excalidraw
# writes ../../img/sw-dev-cycle.png next to the source
```

Options: `--output path.png`, `--scale 2`, `--width 1920`.

## Workflow for a new/updated figure

1. Read the prose the figure illustrates and agree on a short brief.
2. Author or edit `../../img/<name>.excalidraw` (house style — see
   `color-palette.md`). Use the hand-drawn settings: `roughness: 1`,
   `fontFamily: 5`, black `#1e1e1e` ink, `#a5d8ff` hachure for emphasis.
3. Render to PNG with the command above.
4. Open the PNG and check for defects (clipped text, overlaps, stray arrows,
   unbalanced spacing). Fix the JSON and re-render. Repeat until clean.
5. Update the `<img>` + caption in the document if needed.
6. Commit the `.excalidraw` source **and** the `.png`.

A coding agent that supports skills can do steps 2–4 autonomously: point it at
`SKILL.md` ("follow tools/excalidraw/SKILL.md to draw/update figure X"). It
generates the JSON, renders, views the PNG, and iterates.

## Fonts / hand-drawn look

The render script inlines the vendored woff2 files in `fonts/` into the exported
SVG before rasterizing. Without this, text falls back to serif. If you add a new
font family, drop its `fonts/<Family>/*.woff2` here.

## Rebuilding the render bundle (rarely needed)

`excalidraw-render-bundle.js` is prebuilt and committed. Only rebuild it to bump
the Excalidraw version:

```bash
cd tools/excalidraw
npm install                     # pulls @excalidraw/excalidraw + esbuild
npx esbuild excalidraw-render-entry.js --bundle --format=iife \
  --outfile=excalidraw-render-bundle.js --loader:.woff2=dataurl
# then refresh vendored fonts:
cp -rL node_modules/@excalidraw/excalidraw/dist/prod/fonts/. fonts/
```
