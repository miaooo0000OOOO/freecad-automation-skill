"""
示例 5: 工程图 (TechDraw)
从零件创建工程图，添加视图并导出 PDF。
在 FreeCAD 宏编辑器中运行。
"""

import FreeCAD
import Part

doc = FreeCAD.newDocument("DrawingDemo")

# === 1. 创建一个测试零件 ===
box = doc.addObject("Part::Box", "Box")
box.Length = 80
box.Width = 50
box.Height = 30
box.Label = "Block"

# 添加一个通孔
cyl = doc.addObject("Part::Cylinder", "Hole")
cyl.Radius = 10
cyl.Height = 50
cyl.Placement = FreeCAD.Placement(
    FreeCAD.Vector(40, 25, -10),
    FreeCAD.Rotation(0, 0, 0)
)

cut = doc.addObject("Part::Cut", "Part")
cut.Base = box
cut.Tool = cyl
doc.recompute()

# === 2. 创建工程图页面 ===
page = doc.addObject("TechDraw::DrawPage", "Page")

template_path = (FreeCAD.getResourceDir()
                 + "Mod/TechDraw/Templates/Default_Template_A4_Landscape.svg")
template = doc.addObject("TechDraw::DrawSVGTemplate", "Template")
template.Template = template_path
page.Template = template

# === 3. 添加前视图 ===
front = doc.addObject("TechDraw::DrawViewPart", "FrontView")
front.Source = [cut]
front.Direction = FreeCAD.Vector(0, -1, 0)  # Front
front.X = 100
front.Y = 120
front.Scale = 1.0
page.addView(front)

# === 4. 添加俯视图 ===
top = doc.addObject("TechDraw::DrawViewPart", "TopView")
top.Source = [cut]
top.Direction = FreeCAD.Vector(0, 0, 1)   # Top
top.X = 100
top.Y = 20
top.Scale = 1.0
page.addView(top)

# === 5. 添加等轴测视图 ===
iso = doc.addObject("TechDraw::DrawViewPart", "IsoView")
iso.Source = [cut]
iso.Direction = FreeCAD.Vector(1, -1, 1)  # Isometric
iso.X = 250
iso.Y = 180
iso.Scale = 0.8
page.addView(iso)

doc.recompute()

print("工程图创建完成!")
print(f"页面包含 {len(page.Views)} 个视图")

# === 6. 导出 PDF ===
output = "/tmp/drawing_demo.pdf"
import TechDrawGui
TechDrawGui.exportPageAsPdf(page, output)
print(f"PDF 已导出: {output}")
