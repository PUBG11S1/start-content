import bpy

from .constants import PANEL_CATEGORY


class PAPERZHU_PT_shader_main(bpy.types.Panel):
    bl_label = "Paper 二分助手"
    bl_idname = "PAPERZHU_PT_shader_main"
    bl_space_type = "NODE_EDITOR"
    bl_region_type = "UI"
    bl_category = PANEL_CATEGORY

    @classmethod
    def poll(cls, context):
        return context.space_data and context.space_data.tree_type == "ShaderNodeTree"

    def draw(self, context):
        layout = self.layout
        col = layout.column(align=True)
        col.operator("paperzhu.add_outline", icon="MOD_SOLIDIFY")
        col.operator("paperzhu.apply_skin_material", icon="MATERIAL")


class PAPERZHU_PT_shader_slot_replace(bpy.types.Panel):
    bl_label = "单材质槽替换"
    bl_idname = "PAPERZHU_PT_shader_slot_replace"
    bl_parent_id = "PAPERZHU_PT_shader_main"
    bl_space_type = "NODE_EDITOR"
    bl_region_type = "UI"
    bl_category = PANEL_CATEGORY

    @classmethod
    def poll(cls, context):
        return context.space_data and context.space_data.tree_type == "ShaderNodeTree"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.paperzhu_settings

        col = layout.column(align=True)
        col.prop(settings, "target_material_slot", text="材质槽")
        col.operator("paperzhu.replace_single_slot", icon="CHECKMARK")


CLASSES = (PAPERZHU_PT_shader_main, PAPERZHU_PT_shader_slot_replace)
