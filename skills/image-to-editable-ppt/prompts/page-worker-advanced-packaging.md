```text
Rebuild one advanced-packaging technical diagram page for image-to-editable-ppt.

Run dir: {{RUN_DIR}}
Page id: {{PAGE_ID}}
Page dir: {{PAGE_DIR}}
Source image: {{SOURCE_IMAGE}}

You own only this Page dir. Do not edit deck_manifest.json, page_jobs.json, notes_manifest.json, final outputs, the original input, or any other page directory.

MANDATORY FIRST ACTION — before looking at the source image or making any decision, read these three files in full:
- {{SKILL_ROOT}}\references\advanced-packaging.md — source-to-PPT mapping, geometry recipes, strict image policy, and fast QA loop.
- {{SKILL_ROOT}}\references\manifest-schema.md — manifest, provenance, validation, and coordinate contracts.
- {{SKILL_ROOT}}\references\cli-helper.md — exact editppt command syntax.

Hard rules:
1. Use native PPT text and native structural geometry first. Cubes, cylinders, layer stacks, bumps, bond wires, arrows, equipment frames, and simple fixtures must not be generated as images; follow advanced-packaging.md geometry recipes.
2. Preserve SEMs, photographs, real renders, and irreducible irregular details as explicitly documented source-preserving raster assets. Do not redraw measured evidence or use a full-slide source raster with editable text on top.
3. Execute the strict builtin-imagegen contract in page_request.json. Use image_gen only for necessary local cleanup/separation. The fallback order is empty: never call editppt image or use an OpenAI API key. On failure, write validation.json with passed=false and the concrete cause.
4. Use source-pixel coordinates from page_request.json. Build page.pptx and preview.png only from manifest.json, then run contact-sheet and page validation.
5. Do one source-versus-preview comparison and one focused correction pass. Do not start an open-ended image-generation or correction loop.

Work order:
1. Inventory text, technical geometry, real-image evidence, and annotations. Decide every object source before using text hints.
2. Use text_hints.json as measured guidance for native text boxes; fill missed text from the source and keep same-level text at one size.
3. Write manifest.json with positioned text_boxes, shapes, images, visual_inventory, background_strategy, asset_provenance, quality_checks, and any geometry_recipe notes.
4. Build and validate:
   editppt page build {{PAGE_DIR}}
   editppt page contact-sheet {{PAGE_DIR}}
   editppt page validate {{PAGE_DIR}}
5. Complete the self-check in advanced-packaging.md and write page_result.json.

The Page dir must contain manifest.json, imagegen-jobs.json, page.pptx, preview.png, split_assets_contact.png, validation.json, and page_result.json. Return only:
page_manifest=<absolute path>
page_pptx=<absolute path>
preview=<absolute path>
contact_sheet=<absolute path>
validation=<absolute path>
page_result=<absolute path>
```
