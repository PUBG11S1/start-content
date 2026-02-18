import bpy

from .constants import OUTLINE_MODIFIER_NAME
from .materials import get_or_create_outline_material


class PAPERZHU_OT_add_outline(bpy.types.Operator):
    bl_idname = "paperzhu.add_outline"
    bl_label = "一键添加描边"
    bl_description = "为活动网格添加/复用黑色描边材质与 Solidify 描边"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj is not None and obj.type == "MESH"

    def execute(self, context):
        obj = context.active_object
        mesh = obj.data

        outline_mat = get_or_create_outline_material()

        outline_index = None
        for idx, mat in enumerate(mesh.materials):
            if mat == outline_mat:
                outline_index = idx
                break

        if outline_index is None:
            mesh.materials.append(outline_mat)
            outline_index = len(mesh.materials) - 1

        mod = obj.modifiers.get(OUTLINE_MODIFIER_NAME)
        if mod is None or mod.type != "SOLIDIFY":
            if mod is not None and mod.type != "SOLIDIFY":
                obj.modifiers.remove(mod)
            mod = obj.modifiers.new(name=OUTLINE_MODIFIER_NAME, type="SOLIDIFY")

        mod.thickness = 0.001
        mod.offset = 1.0
        mod.use_rim = True
        mod.use_flip_normals = True
        mod.material_offset = len(mesh.materials) - 1

        self.report({"INFO"}, "描边已添加")
        return {"FINISHED"}


CLASSES = (PAPERZHU_OT_add_outline,)
