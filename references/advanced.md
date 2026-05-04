# 高级功能参考

## FEM（有限元分析）

FreeCAD 内置 FEM Workbench，使用 CalculiX 求解器。

```python
import Fem

# 创建分析容器
analysis = Fem.makeAnalysis(doc, "Analysis")

# 添加材料
mat = doc.addObject("App::MaterialObjectPython", "Material")
mat.Material = {"CardName": "CalculiX-Steel"}
analysis.addObject(mat)

# 添加固定约束
fixed = doc.addObject("Fem::ConstraintFixed", "Fixed")
fixed.References = [(doc.Body, "Face1")]
analysis.addObject(fixed)

# 添加力
force = doc.addObject("Fem::ConstraintForce", "Force")
force.References = [(doc.Body, "Face6")]
force.Force = 1000.0  # N
force.Direction = (doc.Body, ["Face6"])
analysis.addObject(force)

# 网格划分
mesh = doc.addObject("Fem::FemMeshGmsh", "Mesh")
mesh.Part = doc.Body
mesh.CharacteristicLengthMax = 5.0
analysis.addObject(mesh)

# 运行求解
import FemGui
FemGui.getActiveAnalysis()
```

## SheetMetal（钣金）

通过 Addon Manager 安装 `SheetMetal` Workbench。

### 基本用法

```python
# 1. 创建基体壁 (Base Wall)
# 先创建一个 PartDesign Pad 作为基体

# 2. 添加折弯
import SheetMetalTools
bend = SheetMetalTools.makeBend(doc, base_face, bend_line, angle=90, radius=2)
```

### SheetMetal 特征

| 特征 | 说明 |
|------|------|
| Base Wall | 基体壁 |
| Bend | 折弯 |
| Extend | 延伸 |
| Fold | 折叠 |
| Unfold | 展开 |

## Spreadsheet 参数驱动

用户偏好参数化建模的核心工具：

```python
# 创建参数表
sheet = doc.addObject("Spreadsheet::Sheet", "Params")

# 设置值
sheet.set("A1", "100")    # 长度
sheet.set("B1", "50")     # 宽度
sheet.set("C1", "3")      # 厚度
sheet.set("D1", "15")     # 孔径

# 设置别名（关键步骤）
sheet.setAlias("A1", "length")
sheet.setAlias("B1", "width")
sheet.setAlias("C1", "thickness")
sheet.setAlias("D1", "hole_dia")

# 绑定到对象
box.setExpression("Length", "Params.length")
box.setExpression("Width", "Params.width")
box.setExpression("Height", "Params.thickness")

doc.recompute()
```

## Draft（2D 绘图）

```python
import Draft

# 直线
Draft.makeLine(p1, p2)

# 矩形
Draft.makeRectangle(length=100, height=50)

# 圆
Draft.makeCircle(radius=25)

# 阵列
Draft.makeArray(obj, FreeCAD.Vector(50, 0, 0), 360, 6)
```

## CAM/CNC（Path Workbench）

使用 `mcp_freecad_cam_operations` 工具或 Path WB Python API。

需要 FreeCAD 1.2-dev 以获取完整 CAM 支持。
