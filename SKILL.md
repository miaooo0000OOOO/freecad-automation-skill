---
name: freecad-automation
description: "FreeCAD CAD 自动化技能，通过 MCP Bridge 控制 FreeCAD，用于参数化零件建模、装配体、工程图(TechDraw)、网格导出；当用户提到 FreeCAD、3D 建模、CAD、零件、装配、工程图、导出 STEP/STL、BOM 等需求时使用。"
version: 1.0.0
metadata:
  hermes:
    tags: [cad, freecad, mcp, 3d-modeling, engineering]
    related_skills: [freecad-mcp]
---

# FreeCAD 自动化技能

## 快速开始

### 环境要求

- FreeCAD 1.1+ (Linux/macOS/Windows)
- Python 3.10+（FreeCAD 内置 Python 即可）
- 如需 MCP 集成: FreeCAD + FreeCADMCP addon + MCP Bridge（参考 `freecad-mcp` 技能）

### 使用方式

通过 MCP 工具直接建模：

| 方式 | 适用场景 | 入口 |
|------|---------|------|
| **MCP 工具** | 对话式建模、批量操作 | 直接使用 `mcp_freecad_*` 工具 |

## MCP 工具速查表

本技能的 MCP 工具由 `neka-nat/freecad-mcp` 的 FreeCADMCP addon 提供（RPC 端口 9875，XML-RPC 协议；需先按 `freecad-mcp` 技能完成安装）。

| 需求 | MCP 工具 | 参考文档 |
|------|---------|---------|
| 文档管理 | `mcp_freecad_create_document` / `list_documents` | - |
| 创建基础体 | `mcp_freecad_create_object` | `references/part-modeling.md` |
| 编辑/删除对象 | `mcp_freecad_edit_object` / `delete_object` | 同上 |
| 查看对象属性 | `mcp_freecad_get_object` / `get_objects` | - |
| 截图 | `mcp_freecad_get_view` | - |
| 零件库 | `mcp_freecad_get_parts_list` / `insert_part_from_library` | - |
| 复杂建模/装配/工程图/导出/测量 | `mcp_freecad_execute_code` | `references/part-modeling.md`, `assembly.md`, `drawing.md`, `export.md` |

## 关键注意事项

- **单位**: FreeCAD 原生使用 **mm** 和 **度**，无需单位转换
- **参数化优先**: 用 Spreadsheet 定义尺寸别名，PartDesign 特征通过表达式绑定
- **Part vs PartDesign**: 简单布尔运算用 Part WB，参数化特征序列用 PartDesign WB
- **TNP 问题**: 避免直接引用生成的边/面名称，优先用 Datum Plane 和 Sketch 定位
- **安装**: 不要使用 snap 安装 FreeCAD，优先 AppImage > PPA
- **装配 WB 待定**: FreeCAD 有多个装配方案 (内置 Assembly / A2Plus / Assembly3 / Assembly4)，根据实际需求选择
- **Spreadsheet 通过 execute_code 操作**: 用 `mcp_freecad_execute_code` 直接操作 spreadsheet（`sheet.set()` 写入单元格，`sheet.setAlias()` 设置别名）
- **execute_code 批量建模**: 复杂多体模型（5+ 次布尔运算）优先用一次 `execute_code` 批量完成，比逐个 MCP 工具调用更可靠高效
- **细长模型截图**: 对高长宽比模型（如卡尺、长轴），使用 `mcp_freecad_get_view` 并通过 `focus_object` 参数聚焦目标对象
- **截图唯一可靠方式**: `mcp_freecad_get_view`。`execute_code` 中的 `saveImage()` 和 `getImage()` 均产生空白文件——GUI 渲染管线未初始化
- **Part.makeLoft 静默失败**: `Part.makeLoft` 在某些 FreeCAD 版本中会静默失败（产生 0 面 shape，BBox 为垃圾值）。不要在 MCP 上下文中使用 Loft 创建渐变几何体。替代方案：用 `Part.makeBox` 创建基础体，再用 `Part.makePolygon → Part.Face → extrude → cut` 创建楔形切割面来模拟渐变/刀口效果
- **复杂形体建模策略**: 对方向/朝向有歧义的实物建模（如卡尺、工具），先与用户确认朝向再建模。模型复杂（5+ 布尔运算）时优先用一次 `execute_code` 批量构建，比多次 MCP 工具调用更可靠
- **FreeCAD.App 不存在于 MCP Bridge**: MCP Bridge 不暴露 `FreeCAD.App`，所有方法直接在 `FreeCAD` 模块上：`FreeCAD.newDocument()`、`FreeCAD.openDocument()`、`FreeCAD.closeDocument()`。验证：`hasattr(FreeCAD, 'App')` 返回 `False`
- **Sketch 附着用 AttachmentSupport + MapMode**: 使用 `sketch.AttachmentSupport = (plane_obj, "")` + `sketch.MapMode = "FlatFace"`，而非 `sketch.Support`。第二个元素是字符串 `""`，不是列表 `[""]`
- **TechDraw 模板名**: FreeCAD 1.1 模板名为 `Default_Template_A4_Landscape.svg`（非旧版 `A4_LandscapeTD.svg`），验证：`ls FreeCAD.getResourceDir()/Mod/TechDraw/Templates/`
- **TechDraw 导出 MCP 不可用**: `TechDrawGui.exportPageAsPdf()` / `exportPageAsSvg` / `exportPageAsDxf` 不报错但生成空白 PDF（即使 GUI 运行中）
- **MCP bridge 无法写入用户目录**: `execute_code` 和 `get_view` 运行在 FreeCAD 进程用户下，`saveAs()`/`saveImage()` 写入用户主目录会权限失败。解决：始终保存到 `/tmp/`，再用 terminal 工具移动
- **execute_code 截图永远是空白**: `mcp_freecad_execute_code` 在无 GUI 上下文中运行，`saveImage()` 和 `getImage()` 均产生空白文件——GUI 渲染管线未初始化。唯一可靠截图方式：`mcp_freecad_get_view`
