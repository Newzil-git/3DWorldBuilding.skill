# Quality gates

Maintain a fixed camera and benchmark set so every major scene revision is compared against the last accepted baseline rather than evaluated in isolation.

Capture automated scene metrics before and after major edits (omit `--json` for plain `key=value` text):

```bash
blender -b project.blend --python <skill-dir>/scripts/inspect_blender_scene.py -- --json --output reports/scene-report.json
```

## Gate criteria

| Gate area | What to verify |
| --- | --- |
| Scene health | Polygon growth, mesh instancing (`shared_mesh_datablocks`), orphan datablocks, max texture resolution, missing external images, heavy or uncached simulation modifiers, `.blend` file size, load time, peak RAM/VRAM, and frame render time |
| Visual fidelity | Proportions, UV seams, surface roughness/scale, contact shadows, reflections, atmospheric depth, temporal stability (no flicker), and spatial continuity outside the primary camera frustum |
| Large-world scaling | District/collection partitioning, view-layer or linked-library loading, seamless transitions between zones, and memory ceilings on dense shots |
| Asset reuse | Linked collections/datablocks, relative dependency paths, camera-independent modeling (no single-angle facades unless approved), and clean propagation when updating source assets |
| Evidence tracking | Source citations, evidence tier (verified, inferred, or artistic), and documented uncertainties for historical or reference-based reconstructions |

## Revision record format

Log each milestone in `reports/` (for example `reports/baseline-v01.md`) using a compact structure:

```markdown
- Revision: v0.2 (baseline: v0.1)
- Scene metrics: polygons 412k (+18k), shared meshes 64, max texture 4096px, missing images 0
- Benchmark render: Cycles 1920x1080 @ 64 samples, 14.2s/frame, peak RAM 6.8 GB
- Preview renders: renders/v0.2/cam_hero.png, renders/v0.2/cam_overview.png
- Exceptions / notes: courtyard foliage still placeholder (planned for v0.3)
- Approval: user approved advancing to courtyard lookdev
```
