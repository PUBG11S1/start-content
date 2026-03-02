import bpy


def ensure_glare_compositor(scene: bpy.types.Scene) -> None:
    """Enable compositor and ensure Render Layers -> Glare -> Composite/Viewer links."""
    scene.use_nodes = True
    node_tree = scene.node_tree
    nodes = node_tree.nodes
    links = node_tree.links

    render_layers = next((n for n in nodes if n.bl_idname == "CompositorNodeRLayers"), None)
    if render_layers is None:
        render_layers = nodes.new(type="CompositorNodeRLayers")
        render_layers.location = (-520, 220)

    glare = next((n for n in nodes if n.bl_idname == "CompositorNodeGlare"), None)
    if glare is None:
        glare = nodes.new(type="CompositorNodeGlare")
        glare.location = (-150, 200)
    glare.glare_type = "FOG_GLOW"

    composite = next((n for n in nodes if n.bl_idname == "CompositorNodeComposite"), None)
    if composite is None:
        composite = nodes.new(type="CompositorNodeComposite")
        composite.location = (220, 230)

    viewer = next((n for n in nodes if n.bl_idname == "CompositorNodeViewer"), None)
    if viewer is None:
        viewer = nodes.new(type="CompositorNodeViewer")
        viewer.location = (220, 30)

    def relink_to(target_socket, from_socket):
        if target_socket is None or from_socket is None:
            return
        for link in list(links):
            if link.to_socket == target_socket:
                links.remove(link)
        links.new(from_socket, target_socket)

    relink_to(glare.inputs.get("Image"), render_layers.outputs.get("Image"))
    relink_to(composite.inputs.get("Image"), glare.outputs.get("Image"))
    relink_to(viewer.inputs.get("Image"), glare.outputs.get("Image"))


def set_viewport_compositor_always(context: bpy.types.Context) -> int:
    """Set shading.use_compositor to ALWAYS for all VIEW_3D spaces when available."""
    changed_spaces = 0
    for window in context.window_manager.windows:
        screen = window.screen
        if screen is None:
            continue
        for area in screen.areas:
            if area.type != "VIEW_3D":
                continue
            for space in area.spaces:
                if space.type != "VIEW_3D":
                    continue
                shading = space.shading
                if hasattr(shading, "use_compositor"):
                    try:
                        shading.use_compositor = "ALWAYS"
                        changed_spaces += 1
                    except Exception:
                        pass
    return changed_spaces
