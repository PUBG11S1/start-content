import bpy

from .constants import OUTLINE_MATERIAL_NAME


def enum_non_outline_slots(self, context):
    obj = context.active_object
    if obj is None or obj.type != "MESH":
        return []

    items = []
    for idx, mat in enumerate(obj.data.materials):
        if mat is not None and mat.name == OUTLINE_MATERIAL_NAME:
            continue

        mat_name = mat.name if mat else "(空材质)"
        label = f"槽位 {idx}: {mat_name}"
        items.append((str(idx), label, f"替换材质槽 {idx}"))

    return items


class PAPERZHU_PG_settings(bpy.types.PropertyGroup):
    target_material_slot: bpy.props.EnumProperty(
        name="目标材质槽",
        description="选择要替换的非描边材质槽",
        items=enum_non_outline_slots,
    )


CLASSES = (PAPERZHU_PG_settings,)
