# AQUAVERSE — Gravity-Fed Natural Purification Scroll (5 Chapters)

**Brand:** AQUAVERSE
**Accent:** #00d4aa (teal/cyan - water)
**Background:** #04080a (deep near-black with blue undertone)
**Tagline:** Every drop returns — naturally purified.

---

## Architecture: Vanilla scroll-film (default)
One continuous AI-generated film sliced into ~400 WebP frames, scrubbed on canvas.
Zero build step, deploys anywhere.

---

## Chapter Breakdown (5 chapters = ~600vh track)

| Ch | Name | Visual Beat | Duration | Prompt Strategy |
|----|------|-------------|----------|-----------------|
| 1 | **Rain** | Heavy rain falls on residential rooftop, droplets merge, gutters fill | 5s | Hero still anchor (rain roof) |
| 2 | **Flow** | Water races through gutters, downspouts, into first-flush diverter | 5s | Ch1 last frame → Ch2 |
| 3 | **Collect** | First-flush diverter: clean water bypass, dirty water blocked | 5s | Ch2 last frame → Ch3 |
| 4 | **Purify** | Gravity-based natural purifier: ceramic → charcoal → sand, water clears | 6s | Ch3 last frame → Ch4 (NEW: gravity media) |
| 5 | **Store** | Clean water enters underground storage tank, level rises, teal rim light | 6s | Ch4 last frame → Ch5 |

---

## Hero Still Prompt (Anchor for ALL clips)

```
A modern residential rooftop in gentle rain, viewed at a slight angle showing the full collection system: dark slate tiles glistening with water, copper gutters and downspouts, a visible first-flush diverter (vertical pipe with floating ball valve). Dramatic teal rim lighting traces the edges of pipes. Soft key light from overcast sky. Photorealistic 8k commercial product photography. Deep black studio background beyond the roof perimeter. Centered composition with generous empty space around the system for future chapter elements (flowing water, purification media, rising tank level). Materials: slate, copper, stainless steel. No text, no logos, no people. 16:9 aspect. No text, no logos, no people.
```

Aspect: 16:9 (for 1920×1080 pro output)

---

## Chapter Clip Prompts (Kling v2.1 pro image-to-video)

### Ch1: Rain (5s, cfg 0.5)
```
Heavy rain falls on dark slate roof tiles, droplets impact and merge into rivulets flowing into copper gutters, water level rises in gutters, locked static camera (subtle slow zoom allowed if needed), dark studio background unchanged, studio lighting unchanged
```
Negative: camera movement (only slow zoom if essential), camera zoom (limited), camera pan, morphing, duplicate objects, extra objects appearing, hands, people, text, watermark, logo, blur, flicker, background change, sunlight

### Ch2: Flow (5s, cfg 0.5)
```
Water races from roof gutters into downspouts, flows down vertical pipes, into first-flush diverter chamber, clean water bypass opens, dirty path blocked, continuous motion from previous frame, locked static camera otherwise, dark studio background unchanged, studio lighting unchanged
```
Negative: camera pan, camera zoom, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, sudden cuts

### Ch3: Collect (5s, cfg 0.5)
```
First-flush diverter reaches capacity, floating ball valve seats, clean water bypass opens to filtration line, dirty water blocked into separate path, slow mechanical action, locked static camera, dark studio background unchanged, studio lighting unchanged
```
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, water turning dirty again

### Ch4: Purify — GRAVITY-BASED NATURAL PURIFIER (6s, cfg 0.5)
**UPDATED: Natural gravity-based media — no electricity, no wastewater**

```
Gravity-fed natural water purification system: 3-stage gravity media filter. 
Stage 1: Water flows from top into ceramic/terracotta filter cylinder — fine pores trap sediments, rust, particulates. Water emerges slightly clearer, trickling down into next stage. 
Stage 2: Water flows downward through activated charcoal bed — coconut-shell activated carbon adsorbs chlorine, VOCs, odors, improves taste. Water noticeably clearer, subtle color improvement. 
Stage 3: Water flows through sand bed (graded gravel) — final physical straining, fine particles captured, water emerges clear and crisp. 
Full system: Transparent vertical columns connected by gravity, water trickling stage→stage, no pumps, no electricity. 
Lighting: Soft key light from above, teal accent on water lines, subtle shadow play. 
Materials: Ceramic/terracotta cylinders (warm earth tone), activated charcoal (black granular), sand (natural tan), clear tubing, water progressing from sediment-laden to crystal clear. 
Action: Water entering top of ceramic stage, trickling through media, emerging clean at bottom. 
Negative: camera movement (locked static is fine), camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, wastewater discharge (this is closed-loop), dirty water exiting system entirely. 
Storybeat: Purify — gravity pulls water through natural media, water becomes clearer each stage. 
Duration: 6 seconds. Aspect: 16:9.
```

---

### Ch5: Store (6s, cfg 0.5)
```
Clean water from purification cascades into underground polyethylene storage tank through inlet hatch. Water level rises visibly inside tank, gentle surface ripples from inflow, teal rim light traces water line at surface level. Subtle key light from above through tank hatch, internal water diffusion. Materials: Polyethylene tank (dark interior), inlet pipe, water, surface film. Action: Water cascading in, level rising, ripples forming then calming. Negative: camera movement (locked), camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, overflow. Storybeat: Store — water saved for later use, level indicates availability. Duration: 6 seconds. Aspect: 16:9.
```

---

## Caption Calibration Targets (from build_master fractions)

Approximate scroll fractions per chapter (12fps, ~300 frames total):
- Ch1 Rain: 0.00 – 0.20
- Ch2 Flow: 0.20 – 0.40
- Ch3 Collect: 0.40 – 0.60
- Ch4 Purify: 0.60 – 0.80
- Ch5 Store: 0.80 – 1.00

Caption peaks at ~65% through each chapter.

---

## Brand Page Below Film (per skill references/brand-sections.html)

Standard brand sections (manifesto, origin, craft, stats, specs, quotes, gallery, CTA, footer) but adapted for AQUAVERSE theme:

- **Manifesto:** "Time and nature, the only purification"
- **Origin:** Why gravity-based purification — no electricity, no waste
- **Craft:** Ceramic, charcoal, sand — each medium's role
- **Stats:** Avg annual capture, gallons saved, carbon offset
- **Specifications:** Filter media depth, flow rate, tank capacity
- **Quotes:** "Water remembered" style attributions
- **Gallery:** 2-4 stills (ceramic detail, charcoal close-up, sand texture, tank interior)
- **CTA:** "Calculate your capture" (link to calculator)
- **Footer:** Standard nav, fine print

---

## Key Differences from Earlier 9-Chapter Plan

| Aspect | 9-Chapter Plan | 5-Chapter Gravity Plan |
|--------|---------------|----------------------|
| Chapters | Rain → Rooftop → Collection → First Flush → Filtration → Storage → Calculation → Water Saved → Awareness | Rain → Flow → Collect → Purify → Store |
| Filtration | Mechanical 3-stage (mesh + carbon + UV) | Gravity-based (ceramic + charcoal + sand) — no electricity, no wastewater |
| Camera movement | Mostly locked static, some pull-backs | Smooth camera movement allowed by Kling |
| Chapters 7-9 | Calculation, Water Saved, Awareness | Combined/integrated or omitted — focus on the 5-core journey |
| Brand page | Full 9-section page | Same structure but fewer referenced chapters |
| Caption count | 9 chapters + calculator | 5 chapters + calculator (simplified) |

---

## Revised Workflow

1. **Hero still** → generate 1-3 candidates with `hf.py image`
2. **5 chapter clips** → Kling v2.1 pro, chained from hero/last-frames, parallel
3. **build_master.py** → xfade-concat, slice to ~300 WebP frames (5 chapters = ~150 frames at 12fps), print scroll fractions
4. **index.html** → vanilla scrubber with 5 captions, calibrate to printed fractions
5. **Brand page** → append below film per skill references
6. **Verify & deploy**

---

## Estimated Costs

- **5 clips** × ~1-2 min render each = ~5-10 min total
- **Hero still** = ~30 sec image generation
- **Total credits:** ~8-15 credits typical (well under the "1-4 stills + 5-8 clips" typical range)
- **If credits run out:** Ch4 (purifier) can be salvaged as still + CSS/GSAP filter animation mimicking water clearing — fully controllable

---

Save this storyboard, then generate the hero still + 5 clips, run build_master.py, and the vanilla scroll-site will show a continuous cinematic journey from rain to naturally purified storage — exactly as described.