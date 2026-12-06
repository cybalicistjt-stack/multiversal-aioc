# MBF-GFX-05 — Icon production brief
Status: preparatory specification; no generated or approved assets yet. Existing GFX-04 acceptance publication must precede production.

Direction: illustrated-multiverse-cosmic-frame-v1. Use thin optical-metal details for reference artwork, but simplify actual glyphs to crisp 24×24 vector silhouettes with a 2px safe inset. Keep the established Rainbow in the Dark structure and protected semantic states. Use gold for the fictional arcade-only CR emblem; do not use real-world currency marks or tabletop currency. Colors are redundant with shapes and live text.

## Enterprise glyphs (16)
| ID suffix | Label | Recognizable silhouette |
|---|---|---|
| commerce | Commerce | Awning and trade counter |
| agriculture | Agriculture | Sprout over furrow |
| mining | Mining | Pick and crystal |
| manufacturing | Manufacturing | Assembly arm and gear |
| mercenary | Mercenary | Shield with crossed blades |
| criminal | Criminal | Mask and keyhole |
| magic | Magic | Rune-ring and wand |
| science | Science | Flask and orbit |
| transportation | Transportation | Cargo vehicle with directional path |
| exploration | Exploration | Compass and horizon |
| political | Political | Council lectern and star |
| settlement | Settlement | Three clustered buildings |
| entertainment | Entertainment | Stage curtain and spotlight |
| technology | Technology | Circuit chip |
| creature_husbandry | Creature husbandry | Paw and shelter |
| paranormal | Paranormal | Containment ring and anomaly |

## Navigation (10)
Empire (citadel), Enterprises (cluster of storefronts), Managers (person and badge), Saves/Guide (archive book), Research (branching nodes), Realities (nested dimensional portals), Legacy/Archive (sealed scroll), Settings (sliders), Contracts (signed page), Arcade (gamepad).

## Economy and actions (20)
Income rate, timer, buy unit, bulk buy, maximum affordable, automation, hire, pause, resume, save, import, export, reset, help, search, filter, upgrade, prestige, contract, reputation. Live text labels are authoritative. Use distinct arrow shapes for import and export, and keep reset visually separate from prestige.

## Status and feedback (12)
Locked, unlocked, warning, success, error, information, offline earnings, active, idle, insufficient credits, selected, completed. Do not rely on color alone; status labels and shapes required. No generated text or baked controls.

## Fictional credit emblem (1)
Original round or faceted token with a central split-prism motif and three short orbital facets. Gold highlight and obsidian core, minimal silhouette. The actual icon is an original vector, not a real currency sign. CR remains readable text beside it.

## Generation and normalization
Generate a 4×4 reference atlas of the 16 enterprise subjects in the listed order. Plain dark backing, isolated centered motifs, no lettering, no duplicate symbols, no decorative frame outside each silhouette. A credit emblem study may be generated separately. Treat generated artwork as reference only; redraw precisely with authored SVG for runtime. Distinct stable IDs mbf.gfx.icon.<family>.<suffix>.v1, 24×24 viewBox, shared currentColor stroke/fill rules and consistent 1.75–2px strokes. Use existing component backplate as optional decoration, not part of each glyph. Avoid filter, animation, remote resource, embedded fonts, scripts and text in SVG. Use one symbol per glyph, reused across rich, quiet and high-contrast modes. Retain reference crops and hashes separately. Record rights as pending until reviewed; no final art acceptance inferred.

## Acceptance targets
Exactly 16 enterprise, 10 navigation, 20 economy/action, 12 status/feedback glyphs plus 1 CR emblem (59 total, provisional inventory). Validate unique stable IDs, semantic distinction, visual inspection at 16/24/32px, keyboard/focus and labels on 44px controls, 3:1 essential non-text contrast, 4.5:1 normal text, 200% scaling and no overflow at 320/390/768/1440. Measure actual embedded SVG and CSS against 60,000-byte icon budget; no mandatory raster duplicates. Deliver standalone offline icon lab, source and manifest, generated reference masters, verification receipt and screenshots. No 01D mechanics or save changes. Final integrated approval GFX-08.
