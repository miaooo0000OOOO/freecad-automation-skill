# 工程图 API 参考 (TechDraw)

## 创建页面

```python
page = doc.addObject("TechDraw::DrawPage", "Page")

# 图框模板
template_path = (FreeCAD.getResourceDir()
                 + "Mod/TechDraw/Templates/Default_Template_A4_Landscape.svg")
template = doc.addObject("TechDraw::DrawSVGTemplate", "Template")
template.Template = template_path
page.Template = template
```

常用模板路径 (`FreeCAD.getResourceDir() + "Mod/TechDraw/Templates/"`):

| 文件 | 尺寸 |
|------|------|
| `A4_LandscapeTD.svg` | A4 横向 |
| `A4_PortraitTD.svg` | A4 纵向 |
| `A3_LandscapeTD.svg` | A3 横向 |
| `A2_LandscapeTD.svg` | A2 横向 |

## 添加视图

### 投影视图

```python
view = doc.addObject("TechDraw::DrawViewPart", "FrontView")
view.Source = [body_object]    # PartDesign Body 或 Part 对象
view.Direction = FreeCAD.Vector(0, -1, 0)  # 前视图
view.X = 100
view.Y = 100
view.Scale = 1.0
page.addView(view)
```

视图方向向量:

| 方向 | Vector |
|------|--------|
| Front | `(0, -1, 0)` |
| Top | `(0, 0, 1)` |
| Right | `(1, 0, 0)` |
| Left | `(-1, 0, 0)` |
| Rear | `(0, 1, 0)` |
| Bottom | `(0, 0, -1)` |

### 投影组（自动生成三视图）

```python
group = doc.addObject("TechDraw::DrawProjGroup", "ProjGroup")
group.Source = [body_object]
group.X = 200; group.Y = 100
group.Scale = 1.0
page.addView(group)
```

### 剖视图

```python
section = doc.addObject("TechDraw::DrawViewSection", "Section")
section.BaseView = front_view
section.SectionNormal = FreeCAD.Vector(0, 1, 0)
section.X = 300; section.Y = 100
page.addView(section)
```

## 尺寸标注

### 通用尺寸

```python
dim = doc.addObject("TechDraw::DrawViewDimension", "Dim")
dim.Type = "Distance"  # 或 "DistanceX" "DistanceY" "Radius" "Diameter" "Angle"
dim.References2D = [(view, "Edge1"), (view, "Edge2")]
dim.X = 150; dim.Y = 80
```

### 标注类型

| Type | 说明 |
|------|------|
| `Distance` | 两点/边距离 |
| `DistanceX` | X 方向距离 |
| `DistanceY` | Y 方向距离 |
| `Radius` | 半径 |
| `Diameter` | 直径 |
| `Angle` | 角度 |

## 注释

```python
annotation = doc.addObject("TechDraw::DrawViewAnnotation", "Note")
annotation.Text = ["技术要求:", "1. 未注圆角 R2", "2. 表面处理: 阳极氧化"]
annotation.X = 50; annotation.Y = 250
```

## 导出

### PDF

```python
import TechDrawGui
TechDrawGui.exportPageAsPdf(page, "/path/to/output.pdf")
```

### SVG

```python
TechDrawGui.exportPageAsSvg(page, "/path/to/output.svg")
```

### DXF

```python
TechDrawGui.exportPageAsDxf(page, "/path/to/output.dxf")
```

## BOM 表

TechDraw 内置 BOM 通过 `balloon` + `spreadsheet` 实现：

```python
# 在电子表格中创建 BOM
sheet = doc.addObject("Spreadsheet::Sheet", "BOM")
sheet.set("A1", "序号"); sheet.set("B1", "名称"); sheet.set("C1", "数量")
sheet.set("A2", "1");    sheet.set("B2", "底板"); sheet.set("C2", "1")

# 将 BOM 放到 TechDraw 页面
bom_view = doc.addObject("TechDraw::DrawViewSpreadsheet", "BOMView")
bom_view.Source = sheet
bom_view.X = 10; bom_view.Y = 10
page.addView(bom_view)
```
