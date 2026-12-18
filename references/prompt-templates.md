# Prompt templates

Copy-ready stage briefs for driving a Blender project with `$3DWorldBuilding.skill`. Replace `[bracketed]` fields before sending. You retain final control over creative direction, quality tiers, renderer selection, and paid or long-running jobs. For workflow attribution, see [NOTICE.md](../NOTICE.md).

## 1. Project bootstrap

```text
Use $3DWorldBuilding.skill to initialize a reusable Blender project. Do not start large-scale modeling yet.

Project type: [photorealistic scene / historical reconstruction / animation / game environment]
Creative goal: [describe the world you want to build]
Target output: [stills or animation, resolution, frame rate]
Visual direction: [realism level, lighting mood, camera style, reference works]

Complete this initialization checklist first:
1. Inspect local Blender version, hardware (CPU, RAM, GPU/VRAM), GPU acceleration backend, free disk space, installed add-ons, and any existing project AGENTS.md.
2. Create, save, reopen, and test-render a minimal scene to confirm the end-to-end pipeline works.
3. Propose practical budgets for polygon density, max texture resolution, task concurrency, cache disk usage, RAM/VRAM ceilings, and per-frame render time based on measured hardware.
4. Set up a modular folder and collection layout separating scenes, reusable models, materials, lighting, cameras, animation, caches, renders, and reports.
5. Enforce instancing, shared meshes/materials, and baked simulation caches by default.
6. Set up automated scene-health checks (object/polygon counts, instancing ratio, orphan datablocks, max texture sizes, active modifiers, uncached simulations, file size, load time, and render time).
7. Configure file versioning, resumable frame output, missing-frame detection, and selective rerendering of modified frame ranges.
8. Merge durable project conventions and guardrails into AGENTS.md without overwriting existing user rules.

Report the environment measurements, proposed budgets, and directory structure, then wait for my world brief before modeling.
```

## 2. World brief

```text
Build a modular, camera-independent Blender world that can be explored from multiple angles, filmed across shots, and extended over time.

World theme: [theme]
Setting: [time period, location, season, time of day, weather]
Primary zones: [districts, key structures, terrain, water, vegetation]
Camera plan: [hero stills, walkthrough, multi-shot sequence, or interactive scene]
Visual target: [photorealistic, cinematic, architectural, or documentary]
References: [photos, maps, drawings, videos, papers, or links]

Track evidence for every major district and hero asset across three tiers:
- Directly supported by primary sources or references
- Reasonably inferred from spatial context or structural rules
- Artistically estimated for continuity and framing

Do not present inferred or artistic details as verified facts. Propose the district breakdown, reusable asset list, and evidence register first, then build one small representative sample slice for review.
```

### Historical reconstruction variant

```text
Reconstruct [site or complex] around [year or period] in Blender as a continuous, multi-angle 3D environment suitable for modern cinematography.

Organize available architectural drawings, period maps, paintings, archaeological reports, and scholarly surveys before modeling. Prioritize structures, gardens, waterways, and terrain backed by direct evidence, and explicitly tag elements completed through structural inference or artistic estimation.

Deliver a source register, district map, reusable asset plan, and evidence-tier breakdown first. Build and render one representative sample zone from multiple viewpoints, documenting its historical basis and open uncertainties before expanding the site.
```

## 3. Bounded autonomous iteration

```text
Run a bounded iterative build-and-review stage under $3DWorldBuilding.skill.

Current objective: [specific zone, asset set, or lighting pass]
Acceptance criteria: [observable visual and performance checks required to pass]
Maximum runtime: [for example 45 minutes]
Maximum disk growth: [for example 10 GB]

In each iteration:
1. Implement the planned scene or asset changes.
2. Render multi-angle previews (or a short motion strip if testing camera/animation).
3. Inspect proportions, materials, lighting, spatial continuity, and scene-health metrics against the previous accepted baseline.
4. Log concrete defects, root causes, and the next highest-impact fix, then rerender to verify improvement with before/after comparisons.
5. Expand scope only after current acceptance criteria pass.

Use focused review perspectives (architecture, materials, lighting, framing, or historical accuracy) when helpful, recording concrete evidence rather than repeating generic praise. Pause immediately if a budget limit is hit or if a decision affects creative direction, historical interpretation, renderer tier, or paid cloud usage.
```

## 4. Resource queue and concurrency

```text
Set up or update a local resource queue for this Blender project.

Track CPU load, RAM, swap, GPU VRAM (when available), free disk space, active Blender processes, cache growth, and queued render jobs. Estimate peak resource demand before launching any task.

Run lightweight inspections concurrently when safe, but serialize heavy modeling scripts, simulation bakes, and renders whenever combined demand risks memory exhaustion, heavy swap usage, or low disk space. Persist queue state and stop reasons so interrupted work can resume cleanly, and never auto-delete source assets or approved .blend versions.
```

## 5. Side-review feedback

```text
Review current project progress without interrupting or restarting the active build thread.

Inspect the latest renders, baseline metrics, and open issues, then translate my feedback below into a single high-impact instruction and a clear acceptance check for the main agent.

My feedback: [what looks wrong or needs adjustment]
Target change: [optional focus area, or derive the single highest-impact fix]
Acceptance check: [what must be visibly or measurably different in the next render]
```

## 6. Fast camera and timing preview

```text
Render a fast full-sequence layout preview using Blender Workbench.

Preview resolution: [for example 960x540]
Frame rate: [for example 24 FPS]
Duration / frame range: [duration or frames]
Camera rig: [use current approved camera path]
Audio / temp track: [include path or omit]
Output directory: [dedicated preview folder]

Preserve exact camera motion, focal lengths, animation timing, and cut points, saving any preview overrides in a separate copy so the master .blend stays untouched. Evaluate framing, sense of scale, pacing, and motion continuity only, and wait for my sign-off before starting EEVEE or Cycles sequence renders.
```

## 7. Local detail or crop render

```text
Render an isolated crop region of the approved [full resolution, e.g. 3840x2160] frame to iterate on fine detail.

Target region: [object name or normalized crop bounds]
Detail focus: [carving, face, foliage, water shader, weathering, or material]
Renderer and tier: [EEVEE or Cycles; lookdev or validation]
Output directory: [dedicated crop-render folder]

Keep the approved camera, lighting, color management, and surrounding scene locked. Compare the crop directly against the baseline frame before committing changes. Once I approve the detail fix, rerender only the affected frame range in the master sequence.
```

## 8. Final render preparation

```text
Prepare the project for final rendering. Run representative single-frame and short-sequence tests first, then stop and report before launching the full render or any paid cloud job.

Selected renderer: [Workbench / EEVEE / Cycles]
Trial resolution: [for example 1920x1080]
Delivery resolution: [for example 3840x2160]
Frame rate: [for example 24 FPS]
Output format: [for example 16-bit half-float OpenEXR sequence]
Color management: [for example AgX]

If using Cycles, tune sampling, light bounces, denoising, and auxiliary passes (albedo/normal) against actual scene noise and detail retention. Use these values only as initial starting points to benchmark:

| Parameter         | 1080p trial                       | 4K delivery                       |
| ----------------- | --------------------------------- | --------------------------------- |
| Renderer          | Cycles                            | Cycles                            |
| Resolution        | 1920x1080                         | 3840x2160                         |
| Frame rate        | 24 FPS                            | 24 FPS                            |
| Max / min samples | 64 / 24                           | 128 / 24                          |
| Adaptive sampling | On (noise threshold 0.01)         | On (noise threshold 0.01)         |
| Max light bounces | 8                                 | 8                                 |
| Denoising         | On (check fine detail retention)  | On (check fine detail retention)  |
| Color management  | AgX                               | AgX                               |
| Output format     | 16-bit half-float OpenEXR         | 16-bit half-float OpenEXR         |

Complete this pre-flight checklist:
1. Verify all linked .blend libraries, textures, fonts, add-ons, and baked simulation caches.
2. Package or repath external dependencies so the project opens cleanly on the target render machine.
3. Lock color management, noise seeds, and baked caches so parallel or resumed frames match without flicker.
4. Benchmark one simple frame, one medium frame, one heaviest hero frame, and a short continuous clip.
5. Project total frame count, render hours, disk footprint, upload size, and estimated cost.
6. Verify test outputs for missing/corrupt frames, texture drops, denoiser blurring, or temporal flicker.

Present the test renders, timing measurements, and cost estimate, then wait for my confirmation.
```

## 9. Art-direction feedback

### Diagnose the main visual weakness

```text
The most noticeable visual issue right now is [describe issue]. Identify the specific geometry, material, lighting, or camera causes, rank fixes by visual impact, and test the top changes with before/after renders while keeping assets modular and reusable.
```

### Fix a "game-engine" look

```text
The scene currently reads too much like a real-time game level. Diagnose which geometric sharp edges, repetitive tiling, flat roughness maps, uniform lighting, or missing micro-details cause that impression, and verify targeted improvements with actual renders.
```

### Strengthen spatial scale and depth

```text
The shot lacks a convincing sense of scale. Improve foreground-midground-background layering, architectural landmarks, atmospheric perspective, and human-scale cues across the wider world rather than only detailing the nearest structure.
```

### Elevate composition and lighting

```text
The frame feels flat and visually unremarkable. Critique current camera placement, focal hierarchy, light direction/contrast, color harmony, and depth cues first, then test two or three high-impact adjustments and compare before/after renders.
```
