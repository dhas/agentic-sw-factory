# Color Palette & House Style

**This is the single source of truth for all colors and style choices for the
Software Factory figures.** The figures use a hand-drawn, black-ink look with a
single light-blue accent for emphasis. Match it exactly so new figures sit
alongside the existing ones.

---

## Global Style (apply to every element)

| Property | Value | Notes |
|----------|-------|-------|
| `roughness` | `1` | Hand-drawn, organic edges (NOT 0). |
| `fontFamily` | `5` | Excalifont (the hand-drawn font). Always 5 for text. |
| `strokeWidth` | `2` | Standard. Use `1` for thin lines, `4` only for rare emphasis. |
| `strokeStyle` | `solid` | Use `dotted`/`dashed` only for zone boundaries. |
| `fillStyle` | `hachure` | For filled shapes. Gives the sketchy blue shading. |
| `opacity` | `100` | Always. No transparency for hierarchy. |
| Canvas background | `#ffffff` | White. |

---

## Ink & Fill Colors

The vocabulary is intentionally small: black ink, one blue accent, muted gray labels.

| Purpose | Color | Use For |
|---------|-------|---------|
| Primary ink | `#1e1e1e` | All strokes, arrows, shape outlines, primary text/labels. |
| Emphasis fill | `#a5d8ff` | Hachure fill on the ONE shape a figure wants to foreground (e.g. a hub, a gate body). Pair with `fillStyle: hachure`. |
| Muted label | `#495057` | Secondary free-floating labels (arrow captions, annotations, sub-labels). Keeps them subordinate to black headings. |

**Rule**: Default everything to black ink on white. Reserve `#a5d8ff` hachure for
emphasis only — if everything is filled, nothing stands out.

---

## Optional Accent Fills (use sparingly)

Only when a figure genuinely needs to distinguish categories of thing. Keep to
light, desaturated hachure fills with the same black `#1e1e1e` stroke.

| Accent | Fill | Typical meaning |
|--------|------|-----------------|
| Blue | `#a5d8ff` | Primary emphasis / verification |
| Green | `#b2f2bb` | Success / release / passing |
| Purple | `#eebefa` | AI / agentic elements |
| Gray | `#ced4da` | Neutral / inactive / infrastructure |

---

## Text Hierarchy

Create hierarchy with size and the two ink colors, not boxes.

| Level | Color | Size | Use For |
|-------|-------|------|---------|
| Heading | `#1e1e1e` | 28 | Stage names, major nodes (e.g. "Verification"). |
| Label (in-shape) | `#1e1e1e` | 16–20 | Text inside a shape. |
| Caption / annotation | `#495057` | 15–16 | Arrow captions, sub-labels, metadata. |

---

## Shapes

| Concept | Shape | Notes |
|---------|-------|-------|
| Stage / process / check | `rectangle` (rounded) | `roundness: {type: 3}`. |
| Gate / decision | `diamond` | Classic decision symbol. |
| Hub / emphasized region / state | `ellipse` | Blue hachure fill for the focal one. |
| Zone / grouping boundary | `rectangle` with `strokeStyle: dotted` | Groups related elements without a solid wall. |
| Hierarchy / timeline | `line` + free-floating text | Prefer lines over boxes. |

---

## Notes for matching the existing figures

- Keep most of the canvas black-on-white; a figure usually has exactly one
  blue-hachure focal shape.
- Arrow captions ("candidate change", "rework", "release") are muted gray
  `#495057`, size ~16, free-floating near the arrow.
- Stage/node names are black, size ~28.
- Dotted rectangles denote conceptual zones (e.g. a "Verification" boundary
  around several gates).
</content>
