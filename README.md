# paperzhu-anime-helper (local package)

这个仓库包含 Blender 插件源码（已模块化）。

## 目录结构（已模块化）
- `paperzhu_anime_helper/__init__.py`：插件入口与注册。
- `paperzhu_anime_helper/operators.py`：操作器（按钮功能）。
- `paperzhu_anime_helper/compositor.py`：合成器节点与视口合成器切换逻辑。
- `paperzhu_anime_helper/panels.py`：3D 视图侧边栏面板。

## 功能
- 一键启用合成器（`scene.use_nodes = True`）。
- 自动创建/复用并连接节点：`渲染层 -> 眩光(Glare) -> 合成(Composite)`，并同时连接到 `预览器(Viewer)`。
- 自动将所有 3D 视口的 `合成器` 选项切换到 `总是`（`ALWAYS`，若版本支持）。

## 安装
当前仓库不再保留预打包 zip，请按以下方式安装：

1. 将 `paperzhu_anime_helper` 文件夹压缩为 zip（zip 根目录内直接是该文件夹）。
2. 在 Blender 中打开 `编辑 > 偏好设置 > 插件 > 安装`。
3. 选择你刚打包的 zip 安装。

安装后在 3D 视图侧边栏 `Anime Helper` 分类中点击：

- `一键添加辉光合成`
