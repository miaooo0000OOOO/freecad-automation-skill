# 常见问题排查

## 拓扑命名问题 (TNP)

FreeCAD 的经典问题：几何体修改后，边/面名称会变化，导致引用了这些名称的特征（如 Fillet、Chamfer）损坏。

### 解决方案

1. **避免直接引用生成面**: 使用 Datum Plane 定位草图，而非在生成的面上创建草图
2. **用 Sketch 定位**: 在标准平面上创建草图，通过表达式控制位置
3. **引用基准**: 对 Axis/Plane 的引用比对面/边的引用更稳定
4. **Spreadsheet 驱动**: 用表达式而非固定值

## `doc.recompute()` 失败

```
Exception: Recompute failed!
```

排查步骤：
1. 检查 Report View (View → Panels → Report View)
2. 逐个检查特征是否有红色感叹号标记
3. 尝试 `doc.recompute(True)` 强制重建

## AppImage 路径问题

FreeCAD AppImage 的资源路径与安装版不同：

```python
FreeCAD.getResourceDir()
# → /tmp/.mount_FreeCAxxxxx/usr/share/

# AppImage 1.1+ 版本化
FreeCAD.getUserAppDataDir()
# → ~/.local/share/FreeCAD/v1-1/

FreeCAD.getUserMacroDir()
# → ~/.local/share/FreeCAD/v1-1/Macro/
```

⚠️ AppImage 1.1+ 使用版本化目录 `v1-1/` 而非 `FreeCAD/`。安装 addon 到非版本化目录会静默失败。

## 零件导出后尺寸错误

STL 导出默认单位是 mm。如果导出后发现尺寸不对（如放大 10 倍），检查 STL 导出选项中的单位设置。

## PartDesign 特征无法创建

常见原因：
1. **没有激活的 Body**: 特征必须在 Body 内创建
2. **草图不在 Body 中**: 使用 `body.newObject()` 而非 `doc.addObject()` 创建草图
3. **上一个特征有错误**: 红色感叹号，先修复再继续

## Sketcher 过约束/欠约束

- **过约束**: 删除冲突约束，FreeCAD 会高亮显示冲突的约束
- **欠约束**: 草图仍可自由移动，添加必要的尺寸/几何约束
- 使用 `sketch.solve()` 检查约束状态

## 布尔运算失败

```
BRepAlgoAPI: intersection operation failed
```

常见原因：
- 两个对象无交集
- 共面/共线问题（偏移 0.001mm 解决）
- 非实体（检查 Shape 是否为 Solid: `obj.Shape.ShapeType == "Solid"`）

## Export 无反应

STEP/STL/IGES 导出正常。TechDraw 导出在 MCP 中不可用。

## MCP Bridge 文件权限问题

`mcp_freecad_execute_code` 和 `mcp_freecad_get_view` 在 FreeCAD 进程用户下运行，无法写入用户主目录。

**解决方法**: 始终保存到 `/tmp/`，再用 terminal 工具移动：
```python
# 在 execute_code 中
doc.saveAs("/tmp/PartName.FCStd")
```
```bash
# 然后在 terminal 中
mv /tmp/PartName.FCStd /target/dir/
```

## MCP execute_code 截图永远空白

`mcp_freecad_execute_code` 运行在无 GUI 上下文中，`Gui.ActiveDocument.ActiveView.saveImage()` 和 `view.getImage()` 均产生空白文件。**唯一可靠截图方式**: `mcp_freecad_get_view`。

## 安装问题

- **不要用 snap**: snap 版 FreeCAD 有问题且不受支持
- **PPA 版可能过旧**: 检查 `freecad --version`，MCP 需要 1.1+
- **AppImage**: 下载后需 `chmod +x`
