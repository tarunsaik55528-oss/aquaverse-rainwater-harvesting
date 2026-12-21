# AQUAVERSE — Complete 9-Chapter + Hero Prompt Pack (All adjusted)

## 🎯 Hero Still (Anchor for ALL Clips)
**Generate 1-3 candidates. Select most consistent/symmetric. Patch text artifacts with Pillow.**

```
Prompt:
A modern residential rooftop in gentle rain, viewed at a slight angle showing the full collection system: dark slate tiles glistening with water, copper gutters and downspouts, a visible first-flush diverter (vertical pipe with floating ball valve), filtration canisters (mesh + carbon + UV) mounted on wall, and an underground storage tank access hatch in the foreground. Dramatic teal rim lighting traces the edges of pipes and tank hatch. Soft key light from overcast sky. Photorealistic 8k commercial product photography. Deep black studio background beyond the roof perimeter. Centered composition with generous empty space around the system for future chapter elements (falling rain, rising water level, UI overlays). Materials: slate, copper, stainless steel, polyethylene tank, glass filter housings. No text, no logos, no people.

Must-have elements:
✓ Slate tile roof with water droplets
✓ Copper gutters with rain flow
✓ First-flush diverter (vertical pipe + floating ball)
✓ Filtration canisters (3: mesh, carbon, UV)
✓ Underground tank access hatch
✓ Teal rim lighting on pipes/hatch
✓ Generous empty space around system (centered)
✓ No text, no logos, no people

Aspect: 16:9 → generate at 1920×1080 (pro) or 1280×720 (standard)
Patch any fake logos/text with Pillow before uploading
```

---

## 🎬 Chapter 1 — Rain (5s, cfg 0.5)
```
Shot type: Extreme close-up of dark slate roof tiles during heavy rain.
Droplets impact and merge into thin rivulets flowing down the slope.
Copper gutters catching the rain flow. Water beads forming then sliding.
Lighting: Dramatic teal rim lighting tracing pipe edges, soft key light from overcast sky.
Materials: Slate tile, copper gutter, stainless steel fixtures.
Action: Rain falling continuously, droplets hitting surface, rivulets merging and flowing.
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects appearing, hands, people, text, watermark, logo, blur, flicker, background change, sunlight.
Style: Photorealistic, 8k, commercial quality. Duration: 5s. Aspect: 16:9.
```

---

## 🎬 Chapter 2 — Rooftop (5s, cfg 0.5)
```
Shot type: Pull-back camera reveal of full rooftop collection system.
Show entire rooftop: slate tiles, copper gutters, downspouts, first-flush diverter, filtration canisters, underground tank access hatch.
Rain continuing to fall across the full roof surface. Water streaming into gutters, downspouts channeling flow.
Lighting: Teal rim lighting on all elements, soft key light from above.
Motion: Slow smooth pull-back and up (locked static otherwise).
Background: Dark studio backdrop beyond roof perimeter.
Negative: camera pan, camera zoom, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, sudden cuts.
Style: Photorealistic, 8k, continuous motion. Duration: 5s. Aspect: 16:9.
```

---

## 🎬 Chapter 3 — Collection (5s, cfg 0.5)
```
Shot type: Downspout and first-flush diverter close-up.
Water racing down copper downspout into vertical first-flush diverter pipe.
Water swirling as diverter fills, floating ball valve rising with water level.
Water then bypassing into clean-water line.
Lighting: Teal rim light on water line, soft key light.
Materials: Copper pipe, PVC downspout, clear diverter body, floating ball.
Action: Water flowing down pipe, filling diverter, valve rising, clean water diverting.
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change.
Style: Photorealistic, 8k, slow motion. Duration: 5s. Aspect: 16:9.
```

---

## 🎬 Chapter 4 — First Flush (5s, cfg 0.6)
```
Shot type: Mechanical diverter actuation close-up.
Diverter reaches capacity, floating ball valve seats and blocks dirty water path.
Clean-water bypass opens, clear water diverts into filtration line.
Slow motion mechanical action of valve seating.
Lighting: Teal rim on valve body, subtle key light.
Materials: Machined metal valve, clear bypass tubing, water flow visualization.
Action: Valve seating, water rerouting, clean path opening.
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, water turning dirty again.
Style: Photorealistic, 8k, slow motion mechanical. Duration: 5s. Aspect: 16:9.
```

---

## 🎬 Chapter 5 — Filtration (5s, cfg 0.5) — *ADJUSTED: Full 3-Stage Sequence*
```
Shot type: Three-stage filtration sequence — sand/graded gravel → activated carbon/coal → UV chamber.
Water entering fine mesh screen (catching particles/pebbles), then flowing through graded sand/gravel layer (physical straining), then activated carbon/coal granules (chlorine, VOCs, taste/odor adsorption), then UV chamber glowing faint violet (microbiological inactivation), then crystal clear water exiting.
Lighting: Soft key light, UV glow from third housing (subtle violet color).
Materials: Mesh screen, graded sand/gravel layers, activated carbon/coal granules, UV quartz sleeve, water flow.
Action: Water cascading through 3 stages progressively cleaner, emerging crystal clear.
Key adjustment: Emphasizes the complete natural filtration sequence (sand → coal → UV) rather than just carbon alone. This shows the full purification journey.
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, dirty water.
Style: Photorealistic, 8k, process flow. Duration: 5s. Aspect: 16:9.
```

---

## 🎬 Chapter 6 — Storage (5s, cfg 0.5)
```
Shot type: Water cascading into underground polyethylene tank.
Water flowing from pipe into tank through access hatch. Water level rising visibly inside tank.
Gentle ripples on water surface. Teal rim light tracing the water line inside tank.
Lighting: Subtle teal rim, soft key light from above.
Materials: Polyethylene tank, inlet pipe, water surface.
Action: Water cascading in, level rising, surface ripples.
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change, overflow.
Style: Photorealistic, 8k, slow motion. Duration: 5s. Aspect: 16:9.
```

---

## 🎬 Chapter 7 — Calculation (6s, PURE CSS/JS — NO VIDEO)
**DO NOT GENERATE A VIDEO FOR THIS CHAPTER.**

Instead use a keyframe still from Chapter 6's final frame (water in tank) with overlayed animated counter UI.

**Visual mockup description for Frame Generation (not a video clip):**
Still frame from Ch6 end: tank with water level, teal rim light. Overlaid semi-transparent UI panel with:
- "Your roof captures" label
- Large animated number (e.g., 0 → 2,345) with counter animation
- "liters annually" label
- Three small icons below: 🚿 shower, 🚽 toilet, 🌿 garden (indicating water saved sections)
- Slider controls concept (roof area, rainfall, efficiency)

This chapter is handled entirely by the JavaScript calculator in index.html, not by Kling video.

---

## 🎬 Chapter 8 — Water Saved (6s, cfg 0.5)
```
Shot type: Split-screen visualization — left side tank with water level, right side three household use scenarios.
Left: Underground tank with water level, teal rim light.
Right (sequence): Shower head running (water drawn from tank level proportionally) → Toilet flushing (water drawn) → Garden hose spraying (water drawn).
Teal accent lines connect tank to each use point, activating one by one.
Slow motion, proportional level decrease across the three uses.
Lighting: Teal rim on tank and lines, soft key light.
Materials: Tank, pipes, shower head, toilet, garden hose, water droplets.
Action: Water level dropping across three uses, teal lines activating one by one.
Negative: camera movement, camera zoom, camera pan, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo, blur, flicker, background change.
Style: Photorealistic, 8k, split-screen animation. Duration: 6s. Aspect: 16:9.
```

---

## 🎬 Chapter 9 — Awareness (6s, cfg 0.5)
```
Shot type: Slow pull-back and up from single house to neighborhood to city.
Starting: Single house with AQUAVERSE tank on roof.
Middle: Neighborhood of houses each with tanks, teal data lines pulsing between homes forming a network.
Final: City blocks with distributed tank system, teal network visible.
Final frame: AQUAVERSE logo formed from water droplets, settling in center.
Camera movement: Very slow smooth push-in (allowed gently). Otherwise locked static.
Lighting: Teal data lines glowing, subtle key light darkening toward edges.
Materials: Rooftops, water droplets, network lines, formed logo.
Action: Single house → neighborhood multiplication → city view → logo formation.
Negative: camera pan (only slow push-in allowed), camera zoom, morphing, duplicate objects, extra objects, hands, people, text, watermark, logo (except final formed logo), blur, flicker, background change.
Style: Photorealistic, 8k, gradual reveal. Duration: 6s. Aspect: 16:9.
```

---

# 📋 Complete Generation Workflow

## Step 1: Hero Still
```
python3 tools/hf.py image '{"name":"hero","prompt":"[HERO PROMPT ABOVE]","aspect_ratio":"16:9"}'
→ assets/hero.png → inspect → patch → upload → get CDN URL
```

## Step 2: 9 Clips (parallel)
Each: `python3 tools/hf.py video '{"name":"chX","image_url":"<url>","prompt":"[CHAPTER PROMPT]","duration":5,"cfg_scale":0.[5/6]}'`

- Ch1 Rain: cfg 0.5
- Ch2 Rooftop: cfg 0.5
- Ch3 Collection: cfg 0.5
- Ch4 First Flush: cfg 0.6
- Ch5 Filtration: cfg 0.5 *(full sand→coal→UV sequence)*
- Ch6 Storage: cfg 0.5
- Ch7 Calculation: **SKIP** (JS calculator only)
- Ch8 Water Saved: cfg 0.5
- Ch9 Awareness: cfg 0.5

→ `assets/clips/ch1-rain.mp4` through `ch9-awareness.mp4`
*(Note: Ch7 has no video — still + JS UI only)*

## Step 3: Build Master Film + Frames
```
python3 tools/build_master.py '{
  "clips_dir": "/abs/path/assets/clips",
  "frames_dir": "/abs/path/frames",
  "master": "/abs/path/assets/master.mp4",
  "fps": 12, "width": 1400, "xfade": 0.4,
  "chapters": [
    {"name":"rain","file":"ch1-rain.mp4"},
    {"name":"rooftop","file":"ch2-rooftop.mp4"},
    {"name":"collection","file":"ch3-collection.mp4"},
    {"name":"first-flush","file":"ch4-firstflush.mp4"},
    {"name":"filtration","file":"ch5-filtration.mp4"},
    {"name":"storage","file":"ch6-storage.mp4"},
    {"name":"calculation","file":"still-ch7.png"},     ← still image + JS counter
    {"name":"water-saved","file":"ch8-watersaved.mp4"},
    {"name":"awareness","file":"ch9-awareness.mp4"}
  ]
}'
```
→ Prints 9 chapter scroll fractions
→ Outputs: `frames/frames.json` manifest + 450 WebP frames + `assets/master.mp4`

## Step 4: Update index.html Captions
The `data-in/hold/out` values in index.html need to match the printed fractions. Currently set to storyboard targets — adjust after build_master.py runs.

**Printed fractions format** (example output):
```
  rain starts at 0.000
  rooftop starts at 0.112
  collection starts at 0.225
  first-flush starts at 0.338
  filtration starts at 0.451
  storage starts at 0.564
  calculation starts at 0.670
  water-saved starts at 0.782
  awareness starts at 0.895
```

Update each `.caption` element's `data-in/hold/out` to match these chapter start times (relative to total film duration).

## Step 5: Verify & Enjoy
- `python3 -m http.server 4190`
- Scrub through all 9 chapters — captions should peak at right moments
- Test calculator
- Browse brand page sections
- Deploy to GitHub Pages

---

# 📁 Final File Structure (after clip generation)

```
rainwater-scroll/
├── index.html                      ← captions data-in/hold/out updated
├── main.js                         ← canvas scrubber (auto-updates from frames/frames.json)
├── frames/                         ← 450 WebP frames (regenerated by build_master.py)
├── assets/
│   ├── hero.png                    ← Hero still (patched, no text/logos)
│   ├── clips/
│   │   ├── ch1-rain.mp4           ← Chapter 1
│   │   ├── ch2-rooftop.mp4        ← Chapter 2
│   │   ├── ch3-collection.mp4     ← Chapter 3
│   │   ├── ch4-firstflush.mp4     ← Chapter 4
│   │   ├── ch5-filtration.mp4     ← Chapter 5: sand→coal→UV full sequence
│   │   ├── ch6-storage.mp4        ← Chapter 6
│   │   ├── ch7-calc.png           ← Still + counter (no video; JS handles it)
│   │   ├── ch8-watersaved.mp4     ← Chapter 8
│   │   └── ch9-awareness.mp4      ← Chapter 9
│   └── master.mp4                  ← Xfade-concatenated film
├── frames.json                     ← Manifest: {count, pattern}
├── tools/
│   ├── hf.py                       ← HF API client
│   ├── build_master.py             ← Film + frame builder
│   └── create_placeholders.py      ← Placeholder generator
└── .env                            ← HF_KEY:your_key:secret
```

