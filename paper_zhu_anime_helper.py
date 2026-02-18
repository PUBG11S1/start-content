bl_info = {
    "name": "Paper Zhu Anime Helper",
    "author": "Codex",
    "version": (1, 0, 0),
    "blender": (3, 6, 0),
    "location": "View3D > Sidebar > Paper二分 / Shader Editor > Sidebar > Paper二分",
    "description": "一键添加描边与高光皮肤材质",
    "category": "Material",
}

import bpy
from bpy.props import EnumProperty

OUTLINE_MATERIAL_NAME = "Paper_Outline_Black"
HIGHLIGHT_SKIN_MATERIAL_NAME = "高光皮肤材质"
OUTLINE_MODIFIER_NAME = "Paper_Outline"


def ensure_outline_material():
    material = bpy.data.materials.get(OUTLINE_MATERIAL_NAME)
    if material is None:
        material = bpy.data.materials.new(name=OUTLINE_MATERIAL_NAME)
        material.use_nodes = True
        node_tree = material.node_tree
        nodes = node_tree.nodes
        links = node_tree.links
        nodes.clear()

        output_node = nodes.new(type="ShaderNodeOutputMaterial")
        output_node.location = (200, 0)

        emission_node = nodes.new(type="ShaderNodeEmission")
        emission_node.location = (0, 0)
        emission_node.inputs[0].default_value = (0.0, 0.0, 0.0, 1.0)
        emission_node.inputs[1].default_value = 1.0

        links.new(emission_node.outputs[0], output_node.inputs[0])

    return material


def ensure_highlight_skin_material():
    material = bpy.data.materials.get(HIGHLIGHT_SKIN_MATERIAL_NAME)
    if material is None:
        material = bpy.data.materials.new(name=HIGHLIGHT_SKIN_MATERIAL_NAME)

    material.use_nodes = True
    node_tree = material.node_tree
    nodes = node_tree.nodes
    links = node_tree.links
    nodes.clear()

    output_node = nodes.new(type="ShaderNodeOutputMaterial")
    output_node.location = (700, 100)

    bsdf_node = nodes.new(type="ShaderNodeBsdfPrincipled")
    bsdf_node.location = (-250, 100)
    bsdf_node.inputs[0].default_value = (1.0, 0.82, 0.75, 1.0)
    bsdf_node.inputs[2].default_value = 0.25

    shader_to_rgb_node = nodes.new(type="ShaderNodeShaderToRGB")
    shader_to_rgb_node.location = (0, 100)

    color_ramp_node = nodes.new(type="ShaderNodeValToRGB")
    color_ramp_node.location = (250, 100)
    color_ramp_node.color_ramp.interpolation = 'CONSTANT'
    color_ramp_node.color_ramp.elements[0].position = 0.45
    color_ramp_node.color_ramp.elements[0].color = (0.85, 0.66, 0.6, 1.0)
    color_ramp_node.color_ramp.elements[1].position = 0.7
    color_ramp_node.color_ramp.elements[1].color = (1.0, 0.83, 0.77, 1.0)

    emission_node = nodes.new(type="ShaderNodeEmission")
    emission_node.location = (500, 100)
    emission_node.inputs[1].default_value = 1.0

    links.new(bsdf_node.outputs[0], shader_to_rgb_node.inputs[0])
    links.new(shader_to_rgb_node.outputs[0], color_ramp_node.inputs[0])
    links.new(color_ramp_node.outputs[0], emission_node.inputs[0])
    links.new(emission_node.outputs[0], output_node.inputs[0])

    return material


def enum_material_slots(self, context):
    obj = context.active_object
    if obj is None or obj.type != 'MESH':
        return []

    items = []
    for index, slot in enumerate(obj.material_slots):
        material = slot.material
        if material and material.name == OUTLINE_MATERIAL_NAME:
            continue
        name = material.name if material else f"材质槽 {index + 1}"
        items.append((str(index), f"[{index}] {name}", ""))

    return items


class PAPER_OT_add_outline_modifier(bpy.types.Operator):
    bl_idname = "paper.add_outline_modifier"
    bl_label = "一键添加描边"
    bl_description = "添加实体化描边并自动勾选法向翻转"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'ERROR'}, "请先选择网格对象")
            return {'CANCELLED'}

        outline_material = ensure_outline_material()

        if OUTLINE_MATERIAL_NAME not in [mat.name for mat in obj.data.materials if mat]:
            obj.data.materials.append(outline_material)

        modifier = obj.modifiers.get(OUTLINE_MODIFIER_NAME)
        if modifier is None:
            modifier = obj.modifiers.new(name=OUTLINE_MODIFIER_NAME, type='SOLIDIFY')

        modifier.thickness = 0.001
        modifier.offset = 1
        modifier.use_rim = True
        modifier.use_flip_normals = True
        modifier.material_offset = max(0, len(obj.material_slots) - 1)

        self.report({'INFO'}, "已添加描边并启用法向翻转")
        return {'FINISHED'}


class PAPER_OT_add_highlight_skin_all(bpy.types.Operator):
    bl_idname = "paper.add_highlight_skin_all"
    bl_label = "一键添加高光皮肤材质"
    bl_description = "给对象所有非描边材质槽设置高光皮肤材质"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'ERROR'}, "请先选择网格对象")
            return {'CANCELLED'}

        skin_material = ensure_highlight_skin_material()

        if not obj.material_slots:
            obj.data.materials.append(skin_material)
            self.report({'INFO'}, "已创建并添加高光皮肤材质")
            return {'FINISHED'}

        changed_count = 0
        for slot in obj.material_slots:
            if slot.material and slot.material.name == OUTLINE_MATERIAL_NAME:
                continue
            slot.material = skin_material
            changed_count += 1

        self.report({'INFO'}, f"已替换 {changed_count} 个材质槽（自动忽略 {OUTLINE_MATERIAL_NAME}）")
        return {'FINISHED'}


class PAPER_OT_add_highlight_skin_single(bpy.types.Operator):
    bl_idname = "paper.add_highlight_skin_single"
    bl_label = "仅替换所选材质槽"
    bl_description = "在着色器编辑器中为单个材质槽添加高光皮肤材质"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        if obj is None or obj.type != 'MESH':
            self.report({'ERROR'}, "请先选择网格对象")
            return {'CANCELLED'}

        items = enum_material_slots(self, context)
        if not items:
            self.report({'ERROR'}, "没有可替换的材质槽")
            return {'CANCELLED'}

        index_str = context.scene.paper_material_slot
        if index_str == "":
            index_str = items[0][0]

        target_index = int(index_str)
        if target_index >= len(obj.material_slots):
            self.report({'ERROR'}, "材质槽索引无效")
            return {'CANCELLED'}

        if obj.material_slots[target_index].material and obj.material_slots[target_index].material.name == OUTLINE_MATERIAL_NAME:
            self.report({'ERROR'}, f"不允许替换描边材质：{OUTLINE_MATERIAL_NAME}")
            return {'CANCELLED'}

        skin_material = ensure_highlight_skin_material()
        obj.material_slots[target_index].material = skin_material
        self.report({'INFO'}, f"材质槽 {target_index} 已设置为{HIGHLIGHT_SKIN_MATERIAL_NAME}")
        return {'FINISHED'}


class PAPER_PT_main_panel_3dview(bpy.types.Panel):
    bl_label = "Paper二分助手"
    bl_idname = "PAPER_PT_main_panel_3dview"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Paper二分'

    def draw(self, context):
        layout = self.layout
        layout.operator(PAPER_OT_add_outline_modifier.bl_idname, icon='MOD_SOLIDIFY')
        layout.operator(PAPER_OT_add_highlight_skin_all.bl_idname, icon='MATERIAL')


class PAPER_PT_main_panel_shader(bpy.types.Panel):
    bl_label = "Paper二分助手"
    bl_idname = "PAPER_PT_main_panel_shader"
    bl_space_type = 'NODE_EDITOR'
    bl_region_type = 'UI'
    bl_category = 'Paper二分'

    @classmethod
    def poll(cls, context):
        return context.space_data and context.space_data.tree_type == 'ShaderNodeTree'

    def draw(self, context):
        layout = self.layout
        layout.operator(PAPER_OT_add_highlight_skin_all.bl_idname, icon='MATERIAL')


class PAPER_PT_material_slot_subpanel(bpy.types.Panel):
    bl_label = "单材质槽替换"
    bl_idname = "PAPER_PT_material_slot_subpanel"
    bl_parent_id = "PAPER_PT_main_panel_shader"
    bl_space_type = 'NODE_EDITOR'
    bl_region_type = 'UI'
    bl_category = 'Paper二分'

    @classmethod
    def poll(cls, context):
        return context.active_object and context.active_object.type == 'MESH'

    def draw(self, context):
        layout = self.layout
        obj = context.active_object

        if not obj.material_slots:
            layout.label(text="当前网格没有材质槽", icon='INFO')
            return

        layout.prop(context.scene, "paper_material_slot", text="目标材质槽")
        layout.operator(PAPER_OT_add_highlight_skin_single.bl_idname, icon='SHADING_TEXTURE')


classes = (
    PAPER_OT_add_outline_modifier,
    PAPER_OT_add_highlight_skin_all,
    PAPER_OT_add_highlight_skin_single,
    PAPER_PT_main_panel_3dview,
    PAPER_PT_main_panel_shader,
    PAPER_PT_material_slot_subpanel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.paper_material_slot = EnumProperty(
        name="材质槽",
        description="选择要替换为高光皮肤材质的材质槽",
        items=enum_material_slots,
    )


def unregister():
    del bpy.types.Scene.paper_material_slot

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
