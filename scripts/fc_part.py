"""
FreeCAD 零件建模工具
在 FreeCAD 宏编辑器中运行，提供草图绘制和 PartDesign 特征创建函数

注意: FreeCAD 原生使用 mm 和度，无需单位转换
"""

import FreeCAD
import Sketcher
import PartDesign
import Part


# ============================================================
# 草图操作
# ============================================================

def create_sketch(doc, plane="XY", name="Sketch", offset=0):
    """
    在指定平面上创建草图

    参数:
        doc: App.Document
        plane: "XY" | "XZ" | "YZ"
        name: 草图名称
        offset: 平面偏移 (mm)

    返回:
        Sketcher.SketchObject
    """
    body = doc.ActiveObject
    if body is None or not body.isDerivedFrom("PartDesign::Body"):
        body = doc.addObject("PartDesign::Body", "Body")

    sketch = body.newObject("Sketcher::SketchObject", name)
    sketch.AttachmentSupport = (doc.getObject(plane + "_Plane"), "")
    sketch.MapMode = "FlatFace"
    if offset != 0:
        sketch.AttachmentOffset = FreeCAD.Placement(
            FreeCAD.Vector(0, 0, offset), FreeCAD.Rotation(0, 0, 0)
        )
    FreeCAD.ActiveDocument.recompute()
    return sketch


def end_sketch(doc):
    """退出当前草图编辑状态"""
    FreeCADGui.ActiveDocument.resetEdit()


def sketch_line(sketch, x1, y1, x2, y2):
    """
    画直线

    参数:
        sketch: Sketcher.SketchObject
        x1, y1, x2, y2: 起止坐标 (mm)
    """
    return sketch.addGeometry(Part.LineSegment(
        FreeCAD.Vector(x1, y1, 0),
        FreeCAD.Vector(x2, y2, 0)
    ), False)


def sketch_rectangle(sketch, x, y, w, h):
    """
    以左下角画矩形

    参数:
        x, y: 左下角坐标 (mm)
        w, h: 宽度和高度 (mm)
    """
    sketch.addGeometry(Part.LineSegment(
        FreeCAD.Vector(x, y, 0),
        FreeCAD.Vector(x + w, y, 0)), False)
    sketch.addGeometry(Part.LineSegment(
        FreeCAD.Vector(x + w, y, 0),
        FreeCAD.Vector(x + w, y + h, 0)), False)
    sketch.addGeometry(Part.LineSegment(
        FreeCAD.Vector(x + w, y + h, 0),
        FreeCAD.Vector(x, y + h, 0)), False)
    sketch.addGeometry(Part.LineSegment(
        FreeCAD.Vector(x, y + h, 0),
        FreeCAD.Vector(x, y, 0)), False)


def sketch_circle(sketch, cx, cy, radius):
    """
    画圆

    参数:
        cx, cy: 圆心坐标 (mm)
        radius: 半径 (mm)
    """
    return sketch.addGeometry(Part.Circle(
        FreeCAD.Vector(cx, cy, 0),
        FreeCAD.Vector(0, 0, 1), radius
    ), False)


def sketch_arc(sketch, cx, cy, radius, start_angle, end_angle):
    """
    画圆弧

    参数:
        cx, cy: 圆心 (mm)
        radius: 半径 (mm)
        start_angle, end_angle: 起止角度（度）
    """
    import math
    a1 = math.radians(start_angle)
    a2 = math.radians(end_angle)
    return sketch.addGeometry(Part.ArcOfCircle(
        Part.Circle(FreeCAD.Vector(cx, cy, 0), FreeCAD.Vector(0, 0, 1), radius),
        a1, a2
    ), False)


def sketch_polygon(sketch, cx, cy, radius, sides=6):
    """
    画正多边形（内切圆方式）

    参数:
        cx, cy: 中心 (mm)
        radius: 内切圆半径 (mm)
        sides: 边数
    """
    import math
    pts = []
    for i in range(sides):
        angle = 2 * math.pi * i / sides - math.pi / 2
        pts.append(FreeCAD.Vector(
            cx + radius * math.cos(angle),
            cy + radius * math.sin(angle),
            0
        ))
    # 闭合
    for i in range(sides):
        sketch.addGeometry(
            Part.LineSegment(pts[i], pts[(i + 1) % sides]), False
        )


def add_constraint(sketch, constraint_type, geo1, pos1=0, geo2=None, pos2=0, value=None):
    """
    添加草图约束

    参数:
        sketch: Sketcher.SketchObject
        constraint_type: 约束类型字符串
        geo1, geo2: 几何索引
        pos1, pos2: 点索引 (0=edge, 1=start, 2=end, 3=center)
        value: 约束值（距离/半径/角度）

    常用约束类型:
        "Coincident", "PointOnObject", "Horizontal", "Vertical",
        "Parallel", "Perpendicular", "Tangent", "Equal", "Symmetric",
        "Distance", "DistanceX", "DistanceY", "Radius", "Diameter", "Angle"
    """
    constr_map = {
        "Coincident": "Coincident",
        "PointOnObject": "PointOnObject",
        "Horizontal": "Horizontal",
        "Vertical": "Vertical",
        "Parallel": "Parallel",
        "Perpendicular": "Perpendicular",
        "Tangent": "Tangent",
        "Equal": "Equal",
        "Symmetric": "Symmetric",
        "Distance": "Distance",
        "DistanceX": "DistanceX",
        "DistanceY": "DistanceY",
        "Radius": "Radius",
        "Diameter": "Diameter",
        "Angle": "Angle",
    }

    if constraint_type not in constr_map:
        raise ValueError(f"不支持的约束类型: {constraint_type}")

    if geo2 is not None:
        sketch.addConstraint(getattr(Sketcher.Constraint, constr_map[constraint_type])(
            geo1, pos1, geo2, pos2
        ))
    elif value is not None:
        sketch.addConstraint(getattr(Sketcher.Constraint, constr_map[constraint_type])(
            geo1, value
        ))
    else:
        sketch.addConstraint(getattr(Sketcher.Constraint, constr_map[constraint_type])(
            geo1
        ))


# ============================================================
# PartDesign 特征
# ============================================================

def pad(sketch, length):
    """
    凸台拉伸

    参数:
        sketch: 轮廓草图
        length: 拉伸长度 (mm)

    返回:
        PartDesign.Pad 对象
    """
    body = sketch.getParentGeoFeatureGroup()
    pad_feat = body.newObject("PartDesign::Pad", "Pad")
    pad_feat.Profile = sketch
    pad_feat.Length = length
    FreeCAD.ActiveDocument.recompute()
    return pad_feat


def pocket(sketch, length, midplane=False):
    """
    切除拉伸 (挖槽)

    参数:
        sketch: 轮廓草图
        length: 切除深度 (mm)，设为 0 或极大值表示贯穿
        midplane: True=两侧对称

    返回:
        PartDesign.Pocket 对象
    """
    body = sketch.getParentGeoFeatureGroup()
    pocket_feat = body.newObject("PartDesign::Pocket", "Pocket")
    pocket_feat.Profile = sketch
    pocket_feat.Length = length
    if midplane:
        pocket_feat.Midplane = True
    FreeCAD.ActiveDocument.recompute()
    return pocket_feat


def revolution(sketch, angle=360, axis=None):
    """
    旋转特征

    参数:
        sketch: 轮廓草图
        angle: 旋转角度（度）
        axis: 旋转轴 (None=Y轴)

    返回:
        PartDesign.Revolution 对象
    """
    body = sketch.getParentGeoFeatureGroup()
    rev = body.newObject("PartDesign::Revolution", "Revolution")
    rev.Profile = sketch
    rev.Angle = angle
    if axis:
        rev.ReferenceAxis = axis
    FreeCAD.ActiveDocument.recompute()
    return rev


def fillet(edges_or_radius, radius=None):
    """
    倒圆角

    参数:
        edges_or_radius: 边列表（先选边），或半径值（若已选中边）
        radius: 圆角半径 (mm)

    返回:
        PartDesign.Fillet 对象
    """
    doc = FreeCAD.ActiveDocument
    body = doc.ActiveObject
    if not body.isDerivedFrom("PartDesign::Body"):
        raise RuntimeError("需要先激活一个 PartDesign Body")

    fillet_feat = body.newObject("PartDesign::Fillet", "Fillet")

    if radius is not None and isinstance(edges_or_radius, list):
        fillet_feat.Base = (edges_or_radius, )
        for edge in edges_or_radius:
            fillet_feat.addObject(edge)
    elif isinstance(edges_or_radius, (int, float)):
        # 使用已选择的边
        sel = FreeCADGui.Selection.getSelectionEx()
        edges = []
        for s in sel:
            for sub in s.SubElementNames:
                if "Edge" in sub:
                    edges.append((s.Object, sub))
        if edges:
            fillet_feat.Base = tuple(edges)

    fillet_feat.Radius = radius if radius else edges_or_radius
    doc.recompute()
    return fillet_feat


def chamfer(edges, distance):
    """
    倒角

    参数:
        edges: 边引用列表
        distance: 倒角距离 (mm)

    返回:
        PartDesign.Chamfer 对象
    """
    doc = FreeCAD.ActiveDocument
    body = doc.ActiveObject

    chamfer_feat = body.newObject("PartDesign::Chamfer", "Chamfer")
    chamfer_feat.Base = tuple(edges)
    chamfer_feat.Size = distance
    doc.recompute()
    return chamfer_feat


def linear_pattern(feature, direction, count, length):
    """
    线性阵列

    参数:
        feature: 要阵列的特征
        direction: 方向向量 ("X", "Y", "Z" 或 FreeCAD.Vector)
        count: 实例数量
        length: 阵列总长 (mm)

    返回:
        PartDesign.LinearPattern 对象
    """
    doc = FreeCAD.ActiveDocument
    body = doc.ActiveObject

    pattern = body.newObject("PartDesign::LinearPattern", "LinearPattern")
    pattern.Originals = [feature]
    pattern.Direction = direction
    pattern.Length = length
    pattern.Occurrences = count
    doc.recompute()
    return pattern


def polar_pattern(feature, axis, count, angle=360):
    """
    圆形阵列

    参数:
        feature: 要阵列的特征
        axis: 旋转轴
        count: 实例数量
        angle: 总角度（度）

    返回:
        PartDesign.PolarPattern 对象
    """
    doc = FreeCAD.ActiveDocument
    body = doc.ActiveObject

    pattern = body.newObject("PartDesign::PolarPattern", "PolarPattern")
    pattern.Originals = [feature]
    pattern.Axis = axis
    pattern.Angle = angle
    pattern.Occurrences = count
    doc.recompute()
    return pattern


def thickness(faces, thickness_value, inward=True):
    """
    抽壳

    参数:
        faces: 要移除的面列表
        thickness_value: 壁厚 (mm)
        inward: True=向内偏移
    """
    doc = FreeCAD.ActiveDocument
    body = doc.ActiveObject

    thick = body.newObject("PartDesign::Thickness", "Thickness")
    thick.Base = tuple(faces)
    thick.Value = thickness_value
    thick.Mode = 0 if inward else 1  # 0=Skin, 1=Pipe, 2=RectoVerso
    doc.recompute()
    return thick


def mirror(feature, plane):
    """
    镜像特征

    参数:
        feature: 要镜像的特征
        plane: 镜像平面
    """
    doc = FreeCAD.ActiveDocument
    body = doc.ActiveObject

    mirror_feat = body.newObject("PartDesign::Mirrored", "Mirrored")
    mirror_feat.Originals = [feature]
    mirror_feat.MirrorPlane = plane
    doc.recompute()
    return mirror_feat


# 运行示例
if __name__ == "__main__":
    doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("PartDemo")

    # 创建草图
    sketch = create_sketch(doc, "XY", "MySketch")
    sketch_rectangle(sketch, -30, -20, 60, 40)
    sketch_circle(sketch, 0, 0, 12)
    FreeCAD.ActiveDocument.recompute()

    # 拉伸
    pad(sketch, 20)
    print("零件建模完成！")
