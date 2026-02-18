import bpy

from .constants import PANEL_CATEGORY


class PAPERZHU_PT_view3d_main(bpy.types.Panel):
    bl_label = "Paper 二分助手"
    bl_idname = "PAPERZHU_PT_view3d_main"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = PANEL_CATEGORY

    def draw(self, context):
        layout = self.layout
        col = layout.column(align=True)
        col.operator("paperzhu.add_outline", icon="MOD_SOLIDIFY")
        col.operator("paperzhu.apply_skin_material", icon="MATERIAL")


CLASSES = (PAPERZHU_PT_view3d_main,)
