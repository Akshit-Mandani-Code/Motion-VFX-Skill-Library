"""Create a simple animated orbital scene and render one preview frame.

Run:
  blender --background --python examples/blender/procedural_scene.py

Output:
  //output/blender_orbit_preview.png (relative to the current working directory)
"""
import bpy
import math
import os
from mathutils import Vector

# Start from an empty scene.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT"
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 90

def material(name, color, metallic=0.0, roughness=0.35):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat

# Central object.
bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1.0)
core = bpy.context.object
core.name = "Orbit_Core"
core.data.materials.append(material("Core_Material", (0.025, 0.35, 0.8), 0.65))

# Orbiting satellite.
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.24, location=(2.0, 0.0, 0.0))
satellite = bpy.context.object
satellite.name = "Orbit_Satellite"
satellite.data.materials.append(material("Satellite_Material", (1.0, 0.22, 0.055), 0.25))

for frame, angle in ((1, 0.0), (90, math.tau)):
    satellite.location = (2.0 * math.cos(angle), 2.0 * math.sin(angle), 0.0)
    satellite.keyframe_insert(data_path="location", frame=frame)
    core.rotation_euler.z = angle * 0.15
    core.keyframe_insert(data_path="rotation_euler", frame=frame)

# Ground plane.
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -1.35))
floor = bpy.context.object
floor.name = "Ground"
floor.data.materials.append(material("Ground_Material", (0.012, 0.018, 0.035), 0.1, 0.8))

# Camera and lighting.
bpy.ops.object.camera_add(location=(5.2, -7.2, 4.2))
camera = bpy.context.object
camera.name = "Camera"
camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
camera.data.lens = 52
scene.camera = camera

bpy.ops.object.light_add(type="AREA", location=(1.5, -3.5, 5.0))
key = bpy.context.object
key.data.energy = 900
key.data.shape = "DISK"
key.data.size = 5.0

scene.world.color = (0.025, 0.025, 0.025)
scene.frame_set(1)

output_dir = os.path.abspath("output")
os.makedirs(output_dir, exist_ok=True)
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(output_dir, "blender_orbit_preview.png")
bpy.ops.render.render(write_still=True)
print("Rendered:", scene.render.filepath)
