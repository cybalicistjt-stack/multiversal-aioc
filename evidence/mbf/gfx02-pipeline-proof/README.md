# MBF-GFX-02 — Asset pipeline 1.0

Working direction: B illustrated artwork + A cosmic materials + selective C industry detailing. No final art produced; this lab is not a replacement game. The bundled 01D tester is the exact accepted baseline (42,678 bytes, SHA-256 c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c).

## Reproduce
Python 3.11+; exact local image encoder Pillow 12.3.0; browser tests require Playwright and a local Chrome/Chromium executable. No network resources inside lab/game. Installing development dependencies may require internet on a new machine.

```
python -m unittest -v test_pipeline
python build_lab.py
python test_browser.py
python pipeline.py fixture_manifest.json --fixture --baseline Multiversal_MBF_01D_Tester.html --out output
```

`MBF_FILE_ORIGIN=1 python test_browser.py` is the independent native local-file mode. Local execution used offline set_content; direct-file verification is separate. `build_lab.py` regenerates a procedural raster tile and restricted SVG, not final generated art. Two aliases share one WebP, a third points to an SVG. A real missing CSS variable and three rendering modes are tested. `pipeline.py` uses content-hash deduplication, relative paths confined to root, exact master hashes, verified crop/aspect, pinned encoder settings, constrained SVG subset, fixture/approved runtime isolation, provenance and approval fields, per-bucket and total budget checks. Compiler produces CSS and JSON receipts; final HTML byte validation must account for enclosing markup and integration code. The 1 MB goal is a project target rather than a guaranteed cap for all future content. No arbitrary SVG import: redraw unsupported features as restricted paths or use optimized raster. Human review is still needed to attest to rights and lore; manifest flags are not proof. Runtime integration waits until GFX-08. No actual art assets are authorized by these fixtures. GFX03_Briefs.json records proposed six material prompts, dimensions and targets.

## Pipeline contract
Asset IDs are stable `mbf.gfx.<family>.<subject>.vN`; aliases are generated from IDs, payloads are SHA-256-addressed. `fixture_manifest.json` is the executable example schema. Master files remain separate; derivative is constructed on build, included once in CSS data URI, with alias and opaque fallback. Approved runtime entries require status `approved_runtime`, rights `cleared` and nonempty `approval_ref`; record actual approval/source separately. Provenance must contain origin, rights, source, plus generator metadata/canon references when known; never invent seed/model/date. Required `semantic_role`, `surface`, `state`, `accessibility` describe placement; fallback is hex color. SVG restricted to simple geometric shapes, explicit viewBox, hex/none/currentColor paint and no URL, script, image, external refs or text. Raster crop is [left,top,right,bottom], exact aspect to runtime size; image dimensions <=40 MP, master <=32 MB, runtime dimensions <=2048. Reproducibility is scoped to pinned encoder/build environment; different versions may produce different hashes. 

Validation: red/green logs, browser_receipt.json, screenshots, build receipt and per-asset receipt. Test evidence is laboratory only; no game integration, real devices, human usability, AT or formal security audit yet.
