# Rendering engines

Choose the engine that answers the question of the current stage at the lowest compute cost:

| Engine | Best used to verify | Cost and tradeoffs |
| --- | --- | --- |
| Workbench | Blockout proportions, composition, camera paths, and edit timing | Near-instant render; ignores real materials and light bounce |
| EEVEE | Shader reads, lighting mood, fog/atmosphere, and fast multi-angle previews | Fast rasterization; indirect light, reflections, and refraction differ from path tracing |
| Cycles | Final physical lighting, water, glass, complex reflections, and volumetrics | Highest render time, VRAM demand, and sampling/denoising sensitivity |

## Progressive quality stages

1. Layout: Verify spatial scale, camera motion, framing, and cut timing in Workbench at preview resolution (such as 960x540).
2. Look development: Tune materials, primary lighting, and atmospheric depth in EEVEE or low-sample Cycles crops.
3. Validation: Render representative simple, medium, and heaviest frames (plus a short continuous clip) in the target delivery engine at 1080p or crop-4K to measure noise, flicker, and render time.
4. Delivery: Lock parameters and render the full approved frame range to an archival intermediate format (such as 16-bit half-float OpenEXR with AgX color management).

## Pre-delivery lock checklist

Before starting a full sequence render, freeze and record:

1. Blender version, required add-ons, and GPU backend (OptiX, Metal, HIP, CUDA, or CPU).
2. Color management transform (for example AgX) and output bit depth/channels.
3. Adaptive sampling bounds (min/max samples, noise threshold), max light bounces, fixed or animated noise seeds, and denoiser pass behavior (inspecting fine textures and foliage for over-blurring).
4. Baked caches for all cloth, fluid, particle, and geometry-node simulations so parallel or resumed frames match identically.
