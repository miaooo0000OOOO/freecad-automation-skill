"""
示例 2: 创建复杂零件 — 带孔的底板
使用 PartDesign 参数化特征序列。
在 FreeCAD 宏编辑器中运行。
"""

import FreeCAD
import Part
import Sketcher
import PartDesign

doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("ComplexPart")

# === 1. 创建 Body ===
body = doc.addObject("PartDesign::Body", "Body")

# === 2. 基体草图: 80x60 矩形 ===
sketch = body.newObject("Sketcher::SketchObject", "BaseSketch")
sketch.AttachmentSupport = (doc.getObject("XY_Plane"), "")
sketch.MapMode = "FlatFace"

# 画矩形 (左下角坐标 0,0)
sketch.addGeometry(Part.LineSegment(
    FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(80, 0, 0)), False)
sketch.addGeometry(Part.LineSegment(
    FreeCAD.Vector(80, 0, 0), FreeCAD.Vector(80, 60, 0)), False)
sketch.addGeometry(Part.LineSegment(
    FreeCAD.Vector(80, 60, 0), FreeCAD.Vector(0, 60, 0)), False)
sketch.addGeometry(Part.LineSegment(
    FreeCAD.Vector(0, 60, 0), FreeCAD.Vector(0, 0, 0)), False)

doc.recompute()

# === 3. 拉伸 20mm ===
pad = body.newObject("PartDesign::Pad", "Pad")
pad.Profile = sketch
pad.Length = 20
doc.recompute()

# === 4. 孔草图: 4 个 M6 孔 ===
hole_sketch = body.newObject("Sketcher::SketchObject", "HoleSketch")
# 在顶面上创建 (Z=20)
hole_sketch.AttachmentSupport = (doc.getObject("XY_Plane"), "")
hole_sketch.MapMode = "FlatFace"
hole_sketch.AttachmentOffset = FreeCAD.Placement(
    FreeCAD.Vector(0, 0, 20), FreeCAD.Rotation(0, 0, 0))

positions = [(20, 15), (60, 15), (20, 45), (60, 45)]
for x, y in positions:
    hole_sketch.addGeometry(
        Part.Circle(FreeCAD.Vector(x, y, 0), FreeCAD.Vector(0, 0, 1), 3),
        False
    )

doc.recompute()

# === 5. 切除 (贯穿) ===
pocket = body.newObject("PartDesign::Pocket", "Pocket")
pocket.Profile = hole_sketch
pocket.Length = 30  # 大于厚度即可贯穿
doc.recompute()

print("复杂零件创建完成!")
print(f"对象列表: {[o.Name for o in doc.Objects]}")

# 可选: 保存
# doc.saveAs("/tmp/mounting_plate.FCStd")
