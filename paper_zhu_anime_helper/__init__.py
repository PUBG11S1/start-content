bl_info = {
    "name": "paper_zhu_anime_helper",
    "author": "Codex",
    "version": (1, 0, 0),
    "blender": (5, 0, 1),
    "location": "View3D/Shader Editor > N 面板 > Paper二分",
    "description": "提供描边与高光皮肤材质的一键流程",
    "category": "Material",
}

import bpy

from . import ops_outline, ops_skin, ops_slot_replace, props, ui_shader, ui_view3d

CLASSES = (
    *props.CLASSES,
    *ops_outline.CLASSES,
    *ops_skin.CLASSES,
    *ops_slot_replace.CLASSES,
    *ui_view3d.CLASSES,
    *ui_shader.CLASSES,
)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)
    bpy.types.Scene.paperzhu_settings = bpy.props.PointerProperty(type=props.PAPERZHU_PG_settings)


def unregister():
    del bpy.types.Scene.paperzhu_settings
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
