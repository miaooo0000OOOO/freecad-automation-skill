"""
示例 3: 简单装配体
将两个零件放入同一文档并定位。
在 FreeCAD 宏编辑器中运行。

注意: 具体装配约束 API 取决于使用的 Assembly Workbench。
本例使用 Part WB 的 Placement 手动定位。
"""

import FreeCAD
import Part
import math

doc = FreeCAD.newDocument("AssemblyDemo")

# === 零件 1: 底板 ===
base = doc.addObject("Part::Box", "BasePlate")
base.Length = 100
base.Width = 60
base.Height = 10
base.Label = "底板"

# === 零件 2: 圆柱销 ===
pin = doc.addObject("Part::Cylinder", "Pin")
pin.Radius = 8
pin.Height = 30
pin.Label = "销钉"

# 移动到装配位置 (底板中心上方)
pin.Placement = FreeCAD.Placement(
    FreeCAD.Vector(50, 30, 10),  # 底板中心
    FreeCAD.Rotation(0, 0, 0)
)

doc.recompute()

# 检查干涉
interference = base.Shape.common(pin.Shape)
if interference.Volume > 0:
    print(f"检测到干涉! 体积: {interference.Volume:.1f} mm³")
else:
    print("无干涉")

print(f"装配包含: {[o.Label for o in doc.Objects]}")

# 可选: 导出装配体
# import Import
# Import.export(doc.Objects, "/tmp/assembly.step")
