# Agent control

## Execution modes

Drive Blender through reproducible Python scripts and headless background calls (`blender -b`) for builds, batch checks, and renders. Use live UI or Blender MCP only when interactive viewport inspection speeds up iteration, then save changes back into versioned scripts or `.blend` files. Report missing add-ons or assets immediately instead of marking checks as passed.

## Resource queuing

Estimate peak RAM, VRAM, swap, and disk growth before launching a task. Run lightweight scene inspections concurrently when safe, but serialize heavy geometry generation, simulation bakes, and renders whenever combined memory or disk demand risks swap thrashing or crashes.

Persist task state (queued, running, paused, completed, or failed with reason) so interrupted sessions can resume cleanly. Never delete source assets or approved `.blend` versions automatically during cleanup.

## Bounded autonomous stages (Persistent mode)

Long-running autonomous loops consume significant quota, compute time, and disk space. Before starting an unattended stage, record:

1. Stage objective and measurable visual/performance acceptance criteria.
2. Maximum wall-clock runtime, storage growth limit, and quota ceiling.
3. Allowed actions (whether rendering is local-only and which directories may be modified).

Stop immediately when acceptance checks pass, any budget limit is reached, a creative or historical ambiguity requires user input, a required dependency fails, or the next step would incur paid cloud costs.

## Focused and side reviews

For complex scenes, evaluate renders through distinct lenses (architecture/proportions, materials, lighting, camera composition, spatial depth, or historical evidence) and record specific observations rather than repeating generic visual impressions.

When the user gives feedback in a side conversation while a main build is running, distill that feedback into one high-impact target change and one observable acceptance check before updating the main task.

## Crop-render iteration

Use region/crop renders to iterate on fine details such as carvings, faces, foliage, water shaders, or material wear without rerendering full frames. Lock the approved camera, lighting, color management, and full-frame resolution while testing crops. Once approved, rerender only the affected frame range in the main sequence.
