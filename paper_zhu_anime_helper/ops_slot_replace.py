import bpy

from .materials import get_or_create_skin_material


class PAPERZHU_OT_replace_single_slot(bpy.types.Operator):
    bl_idname = "paperzhu.replace_single_slot"
    bl_label = "替换所选材质槽"
    bl_description = "仅替换下拉框中选择的单个材质槽"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj is not None and obj.type == "MESH"

    def execute(self, context):
        obj = context.active_object
        settings = context.scene.paperzhu_settings

        if not settings.target_material_slot:
            self.report({"WARNING"}, "没有可替换的材质槽")
            return {"CANCELLED"}

        slot_index = int(settings.target_material_slot)
        if slot_index < 0 or slot_index >= len(obj.data.materials):
            self.report({"WARNING"}, "材质槽索引无效")
            return {"CANCELLED"}

        skin_mat = get_or_create_skin_material()
        obj.data.materials[slot_index] = skin_mat

        self.report({"INFO"}, f"已替换材质槽 {slot_index}")
        return {"FINISHED"}


CLASSES = (PAPERZHU_OT_replace_single_slot,)
