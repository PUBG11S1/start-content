import bpy

from .operators import ANIMEHELPER_OT_setup_glare_compositor


class ANIMEHELPER_PT_panel(bpy.types.Panel):
    bl_label = "Paperzhu Anime Helper"
    bl_idname = "ANIMEHELPER_PT_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Anime Helper"

    def draw(self, context):
        layout = self.layout
        layout.operator(ANIMEHELPER_OT_setup_glare_compositor.bl_idname, icon="NODE_COMPOSITING")
