# Advanced Packaging Reconstruction Profile

This profile is for source-faithful reconstruction of semiconductor packaging, device, process-flow, cross-section, equipment, and lab-diagram images. It is intentionally shorter than the general page decision tree so a page worker spends its context on the source page and geometry.

## Source strategy

Classify each visible object before writing the manifest. Use the representation that preserves both fidelity and the editability the object can realistically have:

| Source object | Preferred PPT representation | Reason |
| --- | --- | --- |
| Text, labels, dimensions, legends | Native text box | Content and position must remain editable. |
| Substrate, die, mold compound, interposer, package layers | Native rect/freeform polygons | Layer boundaries and colors are structural. |
| Cube or exploded block | Three native freeform polygons (top, front, side) | Independent faces keep perspective and grouping editable. |
| Cylinder, wafer, nozzle, vessel | Native rect plus top/bottom ellipses, or a freeform silhouette | Avoid image generation changing diameter or wall thickness. |
| Solder balls, vias, bump arrays | Repeated native ellipses/circles | Repetition is easy to edit and align. |
| Bond wires, arrows, dimension lines, callouts | Native lines, polylines, or freeform polygons | Preserve endpoints and direction. |
| Equipment frame, stage, chamber, fixture | Native rect/ellipse/line composition | The diagram is a set of structural parts. |
| SEM/micrograph, device photo, photographic texture | Independent source-preserved raster image | Re-generating measured texture or defects reduces fidelity. |
| Complex 3D render or irregular mechanical detail | Independent source-preserved raster image, with editable labels around it | Preserve the evidence-bearing visual rather than inventing geometry. |
| Irregular foreground icon or illustration | One source-faithful image asset only when it cannot be represented by the rows above | Use image editing only for separation/cleanup, not redesign. |

The first seven rows are native structural geometry even when they contain circles, lines, or rectangles. Do not route them through an asset sheet or `image_gen`. The last three rows may use a source-preserved raster, but record why the detail is irreducible and keep all surrounding annotations native.

## Geometry recipes

- Cube: define the shared top/front/side vertices in source pixels; use three closed `polygon_px` shapes with consistent stroke and z-order. Do not use a generated “3D cube” image.
- Cylinder: use a body `rect` behind a top `ellipse` and a bottom `ellipse`; match the ellipse height to the visible source curvature. Hide the rear half of the bottom ellipse behind the body when needed by layering, or use a freeform silhouette for a cutaway.
- Layer stack: draw the lowest layer first, then each layer with its measured thickness; use a separate native label and leader line for every callout.
- Bump array: create a regular set of ellipses with a shared diameter and spacing, then add only the visible partial rows at the boundary.
- Bond wire: use a polyline or narrow freeform polygon through measured anchor points. Preserve crossings with z-order rather than baking them into an image.
- Equipment: decompose outer frame, stage, chamber, ports, controls, and labels. A real equipment photo is a raster exception; a simplified line diagram is native geometry.

Use `box_px`, `points_px`, and `polygon_px` from the source image. Keep repeated objects numerically aligned instead of estimating each one independently. Record `native structural` in the inventory description and a short `geometry_recipe` when a composite object is used.

## Strict image policy

The profile requires the `builtin-imagegen` backend with an empty fallback order. Call the built-in `image_gen` tool only when a complex background is visibly occluded and needs local completion, or when an irreducible irregular asset must be separated. If the tool is unavailable or fails, stop that page and report the failure; do not call `editppt image`, read `OPENAI_API_KEY`, or silently substitute a native approximation.

When a source photo, SEM, or real render is placed directly, use `source_type: user-approved-rasterization`, provide an `approval_note`, and include `source-preserving raster` plus the specific reason in the provenance and visual inventory. This is a deliberate fidelity decision, not a crop or an approximation. Never use a full-slide source raster with editable text overlaid on top.

## Fast quality loop

1. Run the single batch OCR/text-hints step if `PADDLE_OCR_TOKEN` is configured; otherwise use the offline detector without asking again inside page work.
2. Build the inventory and source decisions before consuming text hints.
3. Build native geometry and import only the explicitly selected raster assets.
4. Render one preview and compare it to the source once. Make at most one focused correction pass for geometry, text, or z-order. A page still materially wrong after that pass must report the concrete issue instead of launching an open-ended loop.
5. Run deterministic validation and the final self-check. Quality gates still apply; this profile only removes unnecessary image-generation and repeated reading.

