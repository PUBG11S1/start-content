bl_info = {
    "name": "Paperzhu Anime Helper",
    "author": "PUBG11S1, Codex",
    "version": (1, 1, 1),
    "blender": (3, 6, 0),
    "location": "View3D > Sidebar > Anime Helper",
    "description": "One-click setup for compositor glare and viewport compositor mode.",
    "category": "3D View",
}

import bpy

from .operators import ANIMEHELPER_OT_setup_glare_compositor
from .panels import ANIMEHELPER_PT_panel


classes = (
    ANIMEHELPER_OT_setup_glare_compositor,
    ANIMEHELPER_PT_panel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
