"""The logo as a plaque on a table, one main light from the left. Run by Blender:

  blender -b --factory-startup -P scene/scene.py -- --still A --out out/still_A.png
"""
import argparse
import json
import sys
from math import radians
from pathlib import Path

import bpy
from mathutils import Vector

FILM = Path(__file__).resolve().parents[1]
ASSETS = FILM / "assets"

# The one main light, in its final position. Meters, watts, kelvin.
# at: position. aim: point it looks at. size: width and height of the light surface. room: strength of the faint room light.
LOOKS = {
    "A": {"at": (-1.15, -0.95, 0.75), "aim": (0, 0, 0.18), "size": (0.8, 1.0), "watt": 58, "kelvin": 6500, "room": 0.11},
    "B": {"at": (-2.3, -1.25, 0.62), "aim": (0, 0, 0.18), "size": (0.06, 0.06), "watt": 150, "kelvin": 4500, "room": 0.09, "window": True},
    "C": {"at": (-0.62, -0.42, 0.36), "aim": (0, 0, 0.18), "size": (0.10, 0.9), "watt": 11, "kelvin": 5600, "room": 0.09},
}

PLAQUE = (0.46, 0.06, 0.36)  # meters
LOGO_WIDTH = 0.38


def pbr(name, folder, meters, rotate=0.0, tint=1.0, bump=1.0):
    """Material from scanned maps. meters: real size of one texture tile. UVs are in meters."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    uv, mp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / meters,) * 3
    mp.inputs["Rotation"].default_value[2] = rotate
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"])

    def image(file, data):
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = bpy.data.images.load(str(ASSETS / folder / file))
        if data:
            n.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        return n.outputs["Color"]

    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Value"].default_value = tint
    nt.links.new(image("diffuse.jpg", False), hsv.inputs["Color"])
    nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(image("rough.jpg", True), bsdf.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap")
    nm.inputs["Strength"].default_value = bump
    nt.links.new(image("nor_gl.jpg", True), nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def box(name, size, center, mat, bevel):
    sx, sy, sz = (s / 2 for s in size)
    verts = [(x, y, z) for x in (-sx, sx) for y in (-sy, sy) for z in (-sz, sz)]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    uv = me.uv_layers.new()
    for poly in me.polygons:
        axis = max(range(3), key=lambda i: abs(poly.normal[i]))
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            uv.data[li].uv = [co[i] for i in range(3) if i != axis]
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    ob.location = center
    bpy.context.collection.objects.link(ob)
    if bevel:
        m = ob.modifiers.new("bevel", "BEVEL")
        m.width, m.segments = bevel, 4
    return ob


def paint(name, rgb, roughness):
    """Smooth satin paint in the logo's own color (0-255, as in the file)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    linear = [(c / 255 / 12.92) if c / 255 <= 0.04045 else ((c / 255 + 0.055) / 1.055) ** 2.4 for c in rgb]
    bsdf.inputs["Base Color"].default_value = (*linear, 1)
    # fine unevenness from the scanned plaster, so the paint is not perfectly flat
    nt = mat.node_tree
    co, mp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (4, 4, 4)
    nt.links.new(co.outputs["Object"], mp.inputs["Vector"])
    scan = nt.nodes.new("ShaderNodeTexImage")
    scan.image = bpy.data.images.load(str(ASSETS / "wall" / "rough.jpg"))
    scan.image.colorspace_settings.name = "Non-Color"
    nt.links.new(mp.outputs["Vector"], scan.inputs["Vector"])
    rough = nt.nodes.new("ShaderNodeMapRange")
    rough.inputs["To Min"].default_value, rough.inputs["To Max"].default_value = roughness - 0.15, roughness + 0.12
    nt.links.new(scan.outputs["Color"], rough.inputs["Value"])
    nt.links.new(rough.outputs["Result"], bsdf.inputs["Roughness"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value, bump.inputs["Distance"].default_value = 0.25, 0.0004
    nt.links.new(scan.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def relief(name, outlines, logo, depth, mat, parent):
    """Logo outlines as a solid piece fixed to the front of the plaque. Outlines inside others become holes."""
    scale, edge = LOGO_WIDTH / logo["width"], 0.0009
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.fill_mode = "2D", "BOTH"
    cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.offset = depth / 2 - edge, edge, 3, -edge
    for line in outlines:
        sp = cu.splines.new("POLY")
        sp.points.add(len(line) - 1)
        for pt, (x, y) in zip(sp.points, line):
            pt.co = ((x - logo["width"] / 2) * scale, (logo["height"] / 2 - y) * scale, 0, 1)
        sp.use_cyclic_u, sp.use_smooth = True, False
    cu.materials.append(mat)
    ob = bpy.data.objects.new(name, cu)
    ob.rotation_euler = (radians(90), 0, 0)
    ob.location = (0, -PLAQUE[1] / 2 - depth / 2, 0)
    ob.parent = parent
    bpy.context.collection.objects.link(ob)


def look_at(ob, target):
    ob.rotation_euler = (Vector(target) - ob.location).to_track_quat("-Z", "Y").to_euler()


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    logo = json.loads((ASSETS / "logo" / "shapes.json").read_text())
    stone = pbr("white plaster", "wall", 0.9, tint=1.5, bump=0.5)
    plaque = box("plaque", PLAQUE, (0, 0, PLAQUE[2] / 2), stone, 0.005)
    plaque.rotation_euler[2] = radians(12)
    relief("sun", logo["sun"], logo, 0.006, paint("gold", logo["gold"], 0.38), plaque)
    letters = sorted(logo["sun"], key=len)[:-1]  # everything but the half circle: CHECKIN
    relief("checkin", letters, logo, 0.0072, paint("white", (240, 238, 233), 0.45), plaque)
    relief("word", logo["word"], logo, 0.0024, paint("charcoal", logo["dark"], 0.45), plaque)

    box("table", (2.2, 1.5, 0.04), (0.2, -0.15, -0.02), pbr("wood", "table", 1.5, rotate=radians(90)), 0.004)
    box("wall", (6, 0.1, 4), (0, 2.6, 0.5), pbr("plaster", "wall", 2.0, tint=0.55), 0)

    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    bpy.context.collection.objects.link(cam)
    cam.location = (0.07, -2.35, 0.50)
    look_at(cam, (0.07, 0, 0.17))
    cam.data.lens = 85
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector((0, -0.03, 0.18)) - cam.location).length
    cam.data.dof.aperture_fstop = 3.5

    lamp = bpy.data.objects.new("main light", bpy.data.lights.new("main light", "AREA"))
    lamp.data.shape = "RECTANGLE"
    lamp.data.use_temperature = True
    bpy.context.collection.objects.link(lamp)

    world = bpy.data.worlds.new("room")
    world.use_nodes = True
    env = world.node_tree.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(str(ASSETS / "room.hdr"))
    world.node_tree.links.new(env.outputs["Color"], world.node_tree.nodes["Background"].inputs["Color"])
    scene = bpy.context.scene
    scene.world, scene.camera = world, cam
    return lamp


def set_light(lamp, look):
    lamp.location = look["at"]
    look_at(lamp, look["aim"])
    lamp.data.size, lamp.data.size_y = look["size"]
    lamp.data.energy = look["watt"]
    lamp.data.temperature = look["kelvin"]
    bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = look["room"]


def window(look):
    """Window frame between the light and the plaque. Only its shadows are seen."""
    dark = bpy.data.materials.new("frame")
    holder = bpy.data.objects.new("window", None)
    holder.location = Vector(look["at"]).lerp(Vector(look["aim"]), 0.45)
    bpy.context.collection.objects.link(holder)
    look_at(holder, look["aim"])
    # left, right, bottom, top. The plaque stands in the light of the pane around (0, 0).
    for i, (x0, x1, y0, y1) in enumerate([(0.17, 1.6, -1, 1.2), (-0.2, -0.17, -1, 1.2), (-0.53, -0.5, -1, 1.2),
                                          (-0.86, -0.83, -1, 1.2), (-2.4, -1.16, -1, 1.2), (-2, 1, 0.17, 0.2), (-2, 1, 0.52, 1.6)]):
        bar = box(f"bar {i}", (x1 - x0, y1 - y0, 0.03), ((x0 + x1) / 2, (y0 + y1) / 2, 0), dark, 0)
        bar.parent = holder


def render_settings(width, height, samples):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = samples
    s.cycles.adaptive_threshold = 0.01
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = width, height, 100
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGB"
    s.view_settings.view_transform = "Khronos PBR Neutral"  # keeps the logo colors true


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", choices=LOOKS, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--samples", type=int, default=256)
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
    lamp = build()
    set_light(lamp, LOOKS[a.still])
    if LOOKS[a.still].get("window"):
        window(LOOKS[a.still])
    render_settings(a.width, a.height, a.samples)
    bpy.context.scene.render.filepath = str(Path(a.out).resolve())
    bpy.ops.render.render(write_still=True)


main()
