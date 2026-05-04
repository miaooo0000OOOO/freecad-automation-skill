"""
示例 1: 创建基本零件 — 圆柱体
在 FreeCAD 宏编辑器中运行。
"""

import FreeCAD
import Part

doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("BasicPart")

# 方法 1: 用 Part WB 快速创建
cyl = doc.addObject("Part::Cylinder", "Cylinder")
cyl.Radius = 25  # mm
cyl.Height = 50  # mm
doc.recompute()

# 查看结果
print(f"已创建圆柱体: 半径={cyl.Radius}mm, 高度={cyl.Height}mm")
print(f"体积: {cyl.Shape.Volume:.1f} mm³")

# 可选: 保存
# doc.saveAs("/tmp/cylinder.FCStd")
