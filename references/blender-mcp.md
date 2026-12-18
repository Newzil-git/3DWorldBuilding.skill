# Blender MCP

Blender MCP connects an MCP-capable agent directly to a running Blender GUI session for live scene inspection, Python execution, and viewport renders. Keep headless Blender (`blender -b`) available alongside MCP for reproducible builds, automated checks, and queued renders.

## Implementations

| Project | Repository / URL | Notes |
| --- | --- | --- |
| Blender Projects MCP | https://projects.blender.org/blender-38/blender_mcp | Community Blender project server and add-on |
| bpy-dev Blender MCP | https://github.com/bpy-dev/blender-mcp | Lightweight `bpy` bridge for live scene queries and execution |
| DCC MCP for Blender | https://github.com/dcc-mcp/dcc-mcp-blender | Multi-DCC MCP adapter targeting Blender tools |

Add-on packaging, transport protocols, and port configurations differ across implementations; run only one Blender MCP server per session to avoid port or context conflicts.

## Setup and smoke test

1. Pick one implementation compatible with your local Blender version and MCP client.
2. Install and enable its add-on or extension inside Blender.
3. Start the MCP server and register it in your agent configuration.
4. Verify the bridge end-to-end: query scene objects, spawn a temporary test cube, render a quick preview, and delete the test cube.
5. Record the chosen implementation, Blender version, and transport settings in project notes.

Because MCP bridges typically expose arbitrary `bpy` Python execution inside an open session, save a checkpoint `.blend` file and confirm with the user before running destructive cleanup or large structural edits.
