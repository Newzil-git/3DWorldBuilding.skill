#!/usr/bin/env python3
"""Run inside Blender to print or save a scene-health report.

Usage:
  blender -b project.blend --python scripts/inspect_blender_scene.py
  blender -b project.blend --python scripts/inspect_blender_scene.py -- --json --output reports/scene-report.json
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys

import bpy

SIMULATION_MODIFIER_TYPES = {
    "CLOTH",
    "DYNAMIC_PAINT",
    "FLUID",
    "PARTICLE_SYSTEM",
    "SOFT_BODY",
}


def parse_script_args() -> argparse.Namespace:
    raw = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--output", default=None)
    return parser.parse_args(raw)


def build_report() -> dict[str, object]:
    scene = bpy.context.scene or (bpy.data.scenes[0] if bpy.data.scenes else None)
    objects = list(bpy.data.objects)
    collections = list(bpy.data.collections)
    meshes = list(bpy.data.meshes)
    materials = list(bpy.data.materials)
    images = list(bpy.data.images)

    polygons = sum(len(mesh.polygons) for mesh in meshes)
    linked_meshes = sum(1 for mesh in meshes if mesh.users > 1)
    unused_meshes = sum(1 for mesh in meshes if mesh.users == 0)
    unused_materials = sum(1 for mat in materials if mat.users == 0)
    max_texture_px = max(
        (max(img.size[0], img.size[1]) for img in images if len(img.size) >= 2),
        default=0,
    )
    missing_external_images = sum(
        1
        for img in images
        if img.source == "FILE"
        and img.packed_file is None
        and img.filepath
        and not os.path.exists(bpy.path.abspath(img.filepath))
    )
    objects_with_modifiers = sum(
        1 for obj in objects if getattr(obj, "modifiers", None) and len(obj.modifiers) > 0
    )
    simulation_modifiers = sum(
        1
        for obj in objects
        for mod in getattr(obj, "modifiers", ())
        if mod.type in SIMULATION_MODIFIER_TYPES
    )

    filepath = bpy.data.filepath
    blend_file_mb = (
        round(os.path.getsize(filepath) / (1024 * 1024), 2)
        if filepath and os.path.exists(filepath)
        else 0.0
    )

    return {
        "blender_version": bpy.app.version_string,
        "blend_file_mb": blend_file_mb,
        "render_engine": scene.render.engine if scene else "UNKNOWN",
        "resolution": (
            f"{scene.render.resolution_x}x{scene.render.resolution_y}"
            if scene
            else "0x0"
        ),
        "collections": len(collections),
        "objects": len(objects),
        "meshes": len(meshes),
        "polygons": polygons,
        "materials": len(materials),
        "images": len(images),
        "max_texture_px": max_texture_px,
        "missing_external_images": missing_external_images,
        "objects_with_modifiers": objects_with_modifiers,
        "simulation_modifiers": simulation_modifiers,
        "shared_mesh_datablocks": linked_meshes,
        "unused_mesh_datablocks": unused_meshes,
        "unused_material_datablocks": unused_materials,
    }


def main() -> None:
    args = parse_script_args()
    report = build_report()
    if args.json:
        output_text = json.dumps(report, indent=2) + "\n"
    else:
        lines = ["3DWorldBuilding.skill scene report"]
        lines.extend(f"{key}={value}" for key, value in report.items())
        output_text = "\n".join(lines) + "\n"

    if args.output:
        out_path = pathlib.Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(output_text, encoding="utf-8")
        print(f"Wrote scene report to {out_path}")
    else:
        print(output_text, end="")


if __name__ == "__main__":
    main()
