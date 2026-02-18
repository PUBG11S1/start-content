import bpy

from .constants import OUTLINE_MATERIAL_NAME
from .materials import get_or_create_skin_material


class PAPERZHU_OT_apply_skin_material(bpy.types.Operator):
    bl_idname = "paperzhu.apply_skin_material"
    bl_label = "一键添加高光皮肤材质"
    bl_description = "将活动网格的非描边材质槽替换为高光皮肤材质"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj is not None and obj.type == "MESH"

    def execute(self, context):
        obj = context.active_object
        mesh = obj.data
        skin_mat = get_or_create_skin_material()

        replaced_count = 0
        for i, mat in enumerate(mesh.materials):
            if mat is not None and mat.name == OUTLINE_MATERIAL_NAME:
                continue
            mesh.materials[i] = skin_mat
            replaced_count += 1

        if len(mesh.materials) == 0:
            mesh.materials.append(skin_mat)
            replaced_count = 1

        self.report({"INFO"}, f"已替换 {replaced_count} 个材质槽")
        return {"FINISHED"}


CLASSES = (PAPERZHU_OT_apply_skin_material,)
