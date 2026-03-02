import bpy

from .compositor import ensure_glare_compositor, set_viewport_compositor_always


class ANIMEHELPER_OT_setup_glare_compositor(bpy.types.Operator):
    bl_idname = "anime_helper.setup_glare_compositor"
    bl_label = "一键添加辉光合成"
    bl_description = "启用合成器并自动连接渲染层-眩光-合成/预览器，同时将视口合成器切换为总是"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        ensure_glare_compositor(context.scene)
        changed_spaces = set_viewport_compositor_always(context)
        self.report({"INFO"}, f"已完成辉光节点连接，并更新 {changed_spaces} 个视口合成器为总是")
        return {"FINISHED"}
