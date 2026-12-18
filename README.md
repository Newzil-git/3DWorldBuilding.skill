# 3DWorldBuilding.skill

`3DWorldBuilding.skill` guides an AI agent to build, inspect, optimize, and render reusable photorealistic 3D worlds in Blender. It pairs progressive render validation (Workbench, EEVEE, and Cycles) with modular asset reuse and explicit human approval before heavy modeling or paid rendering.

![Progressive rendering stages from Workbench blockout to EEVEE lookdev and Cycles path tracing](assets/renderer-stages.png)

## Quick start

Copy and send the following prompt directly to your AI agent (Codex, Claude Code, Cursor, Gemini CLI, or similar) to explain what this skill does, download and install it, and run an initial environment check:

```text
Install and set up 3DWorldBuilding.skill from https://github.com/Newzil-git/3DWorldBuilding.skill.

What this skill does:
- Guides you to build, inspect, optimize, and render reusable photorealistic 3D worlds in Blender using Blender Python, headless CLI (`blender -b`), or optional Blender MCP.
- Enforces modular instanced assets, progressive render checks (Workbench layout -> EEVEE lookdev -> Cycles path tracing), automated scene-health reports, and explicit human approval before heavy modeling or paid cloud rendering.

How to download and install:
1. Locate your active skills directory (for example `~/.codex/skills`, `~/.claude/skills`, `~/.gemini/skills`, `~/.agents/skills`, or `.agents/skills` in this workspace).
2. Install the skill into `<skills-dir>/3DWorldBuilding.skill`:
   - Clone from GitHub:
     git clone https://github.com/Newzil-git/3DWorldBuilding.skill.git <skills-dir>/3DWorldBuilding.skill
   - Or extract a local or release `3DWorldBuilding.skill` archive:
     unzip -q 3DWorldBuilding.skill -d <skills-dir>
3. Keep `SKILL.md`, `references/`, `scripts/`, and `NOTICE.md` intact.

How to verify and use:
1. Read `<skills-dir>/3DWorldBuilding.skill/SKILL.md` first, and load specific guides in `references/` only when the current stage needs them.
2. Check local `blender` CLI availability, GPU acceleration, free storage, and `scripts/inspect_blender_scene.py` without starting heavy modeling or paid rendering.
3. Report the installed path, how to invoke this skill in future sessions (such as `$3DWorldBuilding.skill`), and the environment check summary, then ask me for my 3D world brief.
```

Once installed, invoke `$3DWorldBuilding.skill` on new Blender tasks or pick a stage-specific brief from [references/prompt-templates.md](references/prompt-templates.md). Blender 4.0+ is recommended (for AgX color management and headless `blender -b` runs; on macOS the binary often lives at `/Applications/Blender.app/Contents/MacOS/Blender`). If your agent supports MCP and you want live viewport control, see [references/blender-mcp.md](references/blender-mcp.md).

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
