# Render farms

Verify current Blender version support, pricing, and regional transfer speeds in each provider's official docs before recommending a farm:

| Provider | Profile | Best fit |
| --- | --- | --- |
| [SheepIt](https://www.sheepit-renderfarm.com/) | Free community distributed farm supporting Cycles, EEVEE, and Workbench | Non-confidential tests and low-budget sequences |
| [RebusFarm](https://rebusfarm.net/3d-software/blender-render-farm) | Commercial farm with Cycles CPU/GPU, EEVEE, add-on support, and cost estimator | Predictable commercial batch jobs |
| [Fox Renderfarm](https://www.foxrenderfarm.com/blender-render-farm.html) | Commercial cloud farm with broad plugin support and dedicated storage | Large environment scenes and heavy animation bursts |
| [GarageFarm.NET](https://garagefarm.net/blender-render-farm) | Commercial Blender farm with flexible node tiers and automated asset packing | Complex multi-pass or custom-dependency projects |

## Pre-submission workflow

1. Check target compatibility: confirm exact Blender version, custom add-ons, GPU/CPU availability, OpenEXR output support, data privacy policy, and egress/storage fees.
2. Package dependencies: pack or remap external textures, linked `.blend` libraries, fonts, VDBs, and baked simulation caches using relative paths so the project opens cleanly on remote nodes.
3. Run a benchmark sample: render one simple frame, one dense hero frame, and a 5-to-10-frame continuous strip to verify color consistency, temporal stability, and real per-frame cost.
4. Request user sign-off: present the tested frames, projected total cost, upload size, and commands (if automating via CLI/API, keeping credentials outside the repository) and wait for explicit confirmation before submitting the full job.
