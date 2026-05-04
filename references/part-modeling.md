# 零件建模 API 参考

## Sketcher 草图

### 创建草图

```python
# 在 Body 中创建草图
body = doc.addObject("PartDesign::Body", "Body")
sketch = body.newObject("Sketcher::SketchObject", "Sketch")
sketch.AttachmentSupport = (doc.getObject("XY_Plane"), "")
sketch.MapMode = "FlatFace"
```

基准面对象名: `XY_Plane`, `XZ_Plane`, `YZ_Plane`

### 草图几何体

所有单位为 mm，坐标在草图局部坐标系中。

| 方法 | FreeCAD Python API |
|------|-------------------|
| 直线 | `sketch.addGeometry(Part.LineSegment(v1, v2), False)` |
| 圆 | `sketch.addGeometry(Part.Circle(center, normal, radius), False)` |
| 圆弧 | `sketch.addGeometry(Part.ArcOfCircle(circle, a1, a2), False)` |
| 矩形 | 4x LineSegment 手动闭合 |
| 正多边形 | Nx LineSegment 循环 |
| 点 | `sketch.addGeometry(Part.Point(v), False)` |

### 草图约束

```python
# 两点重合
sketch.addConstraint(Sketcher.Constraint("Coincident", geo1, pos1, geo2, pos2))

# 水平/垂直
sketch.addConstraint(Sketcher.Constraint("Horizontal", geo_id))
sketch.addConstraint(Sketcher.Constraint("Vertical", geo_id))

# 距离约束
sketch.addConstraint(Sketcher.Constraint("Distance", geo_id, value))

# 半径约束
sketch.addConstraint(Sketcher.Constraint("Radius", geo_id, value))

# 点在线上
sketch.addConstraint(Sketcher.Constraint("PointOnObject", geo_id, pos_id, target_geo_id))
```

几何索引从 0 开始。点索引: 1=起点, 2=终点, 3=圆心。

固定约束: 对完全固定的几何体添加 `Sketcher.Constraint("Block", geo_id)`。

### 约束类型速查

| 类型 | 参数量 | 说明 |
|------|--------|------|
| `Coincident` | 2 | 两点重合 |
| `PointOnObject` | 2 | 点在线上 |
| `Horizontal` | 1 | 水平 |
| `Vertical` | 1 | 垂直 |
| `Parallel` | 2 | 平行 |
| `Perpendicular` | 2 | 垂直 |
| `Tangent` | 2 | 相切 |
| `Equal` | 2 | 等长/等径 |
| `Symmetric` | 3 | 对称 |
| `Distance` | 1 + value | 距离 |
| `DistanceX` | 1 + value | X 方向距离 |
| `DistanceY` | 1 + value | Y 方向距离 |
| `Radius` | 1 + value | 半径 |
| `Diameter` | 1 + value | 直径 |
| `Angle` | 2 + value | 角度 |

## PartDesign 特征

### Pad（凸台拉伸）

```python
pad = body.newObject("PartDesign::Pad", "Pad")
pad.Profile = sketch
pad.Length = 50          # mm
pad.Midplane = False     # True=两侧对称
pad.Reversed = False     # True=反向拉伸
doc.recompute()
```

### Pocket（切除拉伸）

```python
pocket = body.newObject("PartDesign::Pocket", "Pocket")
pocket.Profile = sketch
pocket.Length = 20       # mm，设极大值表示贯穿
pocket.Midplane = False
pocket.Reversed = False
doc.recompute()
```

贯穿: 设置 `pocket.Type = 1` (ThroughAll)

### Revolution（旋转）

```python
rev = body.newObject("PartDesign::Revolution", "Revolution")
rev.Profile = sketch
rev.Angle = 360          # 度
rev.ReferenceAxis = (doc.getObject("Y_Axis"), ["N_Axis"])
doc.recompute()
```

### Fillet（倒圆角）

```python
fillet = body.newObject("PartDesign::Fillet", "Fillet")
fillet.Base = (edge_ref_1, edge_ref_2)
fillet.Radius = 3        # mm
doc.recompute()
```

边引用格式: `(App.ActiveDocument.Body, "Edge1")`

### Chamfer（倒角）

```python
chamfer = body.newObject("PartDesign::Chamfer", "Chamfer")
chamfer.Base = (edge_ref_1, edge_ref_2)
chamfer.Size = 2         # mm
doc.recompute()
```

### LinearPattern（线性阵列）

```python
pattern = body.newObject("PartDesign::LinearPattern", "LinearPattern")
pattern.Originals = [pad_feature]
pattern.Direction = (doc.getObject("X_Axis"), ["N_Axis"])
pattern.Length = 100     # 总长
pattern.Occurrences = 5  # 含原始
doc.recompute()
```

### PolarPattern（圆形阵列）

```python
pattern = body.newObject("PartDesign::PolarPattern", "PolarPattern")
pattern.Originals = [feature]
pattern.Axis = (doc.getObject("Z_Axis"), ["N_Axis"])
pattern.Angle = 360      # 总角度
pattern.Occurrences = 6
doc.recompute()
```

### Thickness（抽壳）

```python
thick = body.newObject("PartDesign::Thickness", "Thickness")
thick.Base = (face_ref_1, face_ref_2)  # 要移除的面
thick.Value = 2          # 壁厚 mm
thick.Mode = 0           # 0=Skin, 1=Pipe
doc.recompute()
```

### Mirrored（镜像）

```python
mirror = body.newObject("PartDesign::Mirrored", "Mirrored")
mirror.Originals = [feature]
mirror.MirrorPlane = (doc.getObject("XZ_Plane"), [""])
doc.recompute()
```

## Part WB（非参数化快速建模）

适合简单布尔运算，不需要 PartDesign Body：

```python
box = doc.addObject("Part::Box", "Box")
box.Length = 100; box.Width = 50; box.Height = 30

cyl = doc.addObject("Part::Cylinder", "Cylinder")
cyl.Radius = 20; cyl.Height = 50

# 布尔切割
cut = doc.addObject("Part::Cut", "Cut")
cut.Base = box
cut.Tool = cyl
doc.recompute()
```

### Part 基本体

| 类型 | 对象 | 属性 |
|------|------|------|
| 立方体 | `Part::Box` | Length, Width, Height |
| 圆柱 | `Part::Cylinder` | Radius, Height |
| 球 | `Part::Sphere` | Radius |
| 圆锥 | `Part::Cone` | Radius1, Radius2, Height |
| 圆环 | `Part::Torus` | Radius1, Radius2 |

### Part 布尔运算

| 操作 | 对象 | 属性 |
|------|------|------|
| 并集 | `Part::Fuse` | Base + Tool |
| 差集 | `Part::Cut` | Base + Tool |
| 交集 | `Part::Common` | Base + Tool |

## Part vs PartDesign

- **PartDesign**: 参数化特征序列，每个特征基于前一个，适合工程零件设计
- **Part**: 独立几何体 + 布尔运算，适合概念设计、简单形状组合

## 参数化模式

用 Spreadsheet 驱动尺寸（用户偏好方式）：

```python
# 1. 创建参数表
sheet = doc.addObject("Spreadsheet::Sheet", "Params")
sheet.set("A1", "100"); sheet.setAlias("A1", "length")
sheet.set("B1", "60");  sheet.setAlias("B1", "width")
sheet.set("C1", "10");  sheet.setAlias("C1", "thickness")

# 2. 绑定到特征
box = doc.addObject("Part::Box", "Box")
box.setExpression("Length", "Params.length")
box.setExpression("Width", "Params.width")
box.setExpression("Height", "Params.thickness")
doc.recompute()

# 3. 修改参数自动更新模型
sheet.set("A1", "150")  # 宽度变为 150
doc.recompute()
```
