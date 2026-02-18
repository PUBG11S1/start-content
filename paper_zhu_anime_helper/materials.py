import bpy

from .constants import OUTLINE_MATERIAL_NAME, SKIN_MATERIAL_NAME


def _get_or_create_principled_material(name: str, base_color=(1.0, 1.0, 1.0, 1.0), roughness=0.5):
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name=name)

    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links

    output = nodes.get("Material Output")
    if output is None:
        output = nodes.new(type="ShaderNodeOutputMaterial")

    principled = None
    for node in nodes:
        if node.type == "BSDF_PRINCIPLED":
            principled = node
            break

    if principled is None:
        principled = nodes.new(type="ShaderNodeBsdfPrincipled")

    principled.inputs["Base Color"].default_value = base_color
    principled.inputs["Roughness"].default_value = roughness

    linked = any(link.to_node == output and link.to_socket.name == "Surface" for link in links)
    if not linked:
        for link in list(links):
            if link.to_node == output and link.to_socket.name == "Surface":
                links.remove(link)
        links.new(principled.outputs["BSDF"], output.inputs["Surface"])

    return mat


def get_or_create_outline_material():
    return _get_or_create_principled_material(
        OUTLINE_MATERIAL_NAME,
        base_color=(0.0, 0.0, 0.0, 1.0),
        roughness=0.8,
    )


def get_or_create_skin_material():
    return _get_or_create_principled_material(
        SKIN_MATERIAL_NAME,
        base_color=(1.0, 0.82, 0.72, 1.0),
        roughness=0.25,
    )
