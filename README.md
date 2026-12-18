# 3DWorldBuilding.skill

`3DWorldBuilding.skill` guides an AI agent to build, inspect, optimize, and render reusable photorealistic 3D worlds in Blender. It pairs progressive render validation (Workbench, EEVEE, and Cycles) with modular asset reuse and explicit human approval before heavy modeling or paid rendering.

[![skills.sh installs](https://skills.sh/b/Newzil-git/3DWorldBuilding.skill)](https://skills.sh/Newzil-git/3DWorldBuilding.skill)

![Progressive rendering stages from Workbench blockout to EEVEE lookdev and Cycles path tracing](assets/renderer-stages.png)

## Quick start

### Fast install with skills CLI

```bash
npx skills add Newzil-git/3DWorldBuilding.skill --skill 3d-worldbuilding --agent <your-agent> --yes
```

Replace `<your-agent>` with the agent you use, such as `codex`, `claude-code`, `cursor`, or `gemini-cli`. The CLI installs the public skill package and registers it with that agent when the adapter is available.

The public package name is `3DWorldBuilding.skill`. The skills CLI uses the normalized machine ID `3d-worldbuilding` from `SKILL.md`.

### Start with this prompt

Copy and send this prompt to your agent:

```text
Use 3DWorldBuilding.skill for this Blender project. First inspect the project, Blender installation, hardware, storage, and existing AGENTS.md. Read only the relevant prompt and workflow references. Propose a bounded plan with renderer and quality options, run a small test scene, and wait for approval before heavy modeling or paid rendering. Keep the .blend project editable and report measured scene health after each accepted stage.
```

If the skills CLI is unavailable, clone or unzip this repository into the agent's skill directory and register its `SKILL.md` through that agent's normal skill mechanism. Keep `SKILL.md`, `references/`, `scripts/`, and `NOTICE.md` together.

Once installed, invoke `$3d-worldbuilding` on new Blender tasks or pick a stage-specific brief from [references/prompt-templates.md](references/prompt-templates.md). Blender 4.0+ is recommended (for AgX color management and headless `blender -b` runs; on macOS the binary often lives at `/Applications/Blender.app/Contents/MacOS/Blender`). If your agent supports MCP and you want live viewport control, see [references/blender-mcp.md](references/blender-mcp.md).

## Workflow

1. Define the world brief, target deliverables, visual style, resource budgets, and multi-shot reuse goals.
2. Check the local Blender installation, GPU acceleration, free storage, and project `AGENTS.md` with a minimal save-and-render smoke test.
3. Build a small representative sample first using modular collections, instancing, shared materials, and baked caches.
4. Validate sequentially in Workbench (layout and camera timing), EEVEE (materials and atmosphere), and Cycles (path-traced lighting), comparing renders and scene metrics against the accepted baseline.
5. Confirm renderer settings, frame time estimates, and local or cloud delivery with the user before scaling the scene or starting paid renders.
6. Preserve the editable `.blend` files, linked assets, caches, scene reports, and approved outputs so the world stays reusable.

![3DWorldBuilding.skill showcase](assets/worldbuilding-showcase.png)

## Included resources

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Core agent instructions, staged workflow, and approval guardrails |
| [references/prompt-templates.md](references/prompt-templates.md) | Copy-ready prompts from project bootstrap to final render and art direction |
| [references/agent-control.md](references/agent-control.md) | Resource queues, bounded autonomous runs, side reviews, and crop renders |
| [references/rendering-engines.md](references/rendering-engines.md) | Workbench, EEVEE, and Cycles selection across the four quality stages |
| [references/quality-gates.md](references/quality-gates.md) | Baseline metrics and acceptance checks for scene health, scale, and reuse |
| [references/blender-mcp.md](references/blender-mcp.md) | Optional live Blender MCP setup alongside headless Blender Python |
| [references/render-farms.md](references/render-farms.md) | Cloud render-farm comparison, packaging checks, and cost-estimation rules |
| [references/historical-reconstruction.md](references/historical-reconstruction.md) | Evidence tiers and source registers for historical or archival scenes |
| [scripts/inspect_blender_scene.py](scripts/inspect_blender_scene.py) | Headless Blender script reporting datablock counts, instancing, textures, and modifiers |

Run the included scene-health inspector in Blender background mode against any `.blend` file:

```bash
blender -b project.blend --python scripts/inspect_blender_scene.py -- --output reports/scene-report.txt
```

## Attribution and license

Adapted into a reusable AI agent Skill from 数字生命卡兹克's public article [《毫无保留地分享一下，我用GPT-6.3 Astra复原圆明园的完整工作流。》](https://mp.weixin.qq.com/s/S6P9gXTWy1r9B7qc46KfTQ) with the original author's permission. Newzil organized, engineered, and maintains this skill package under the [MIT License](LICENSE); see [NOTICE.md](NOTICE.md) for full attribution details.
