"""
FreeCAD 工程图操作工具 (TechDraw Workbench)
在 FreeCAD 宏编辑器中运行。

注意: FreeCAD 使用第一角投影法 (中国/欧洲标准)。
"""

import FreeCAD
import TechDraw
import TechDrawGui


def create_page(doc, template_path=None, name="Page"):
    """
    创建工程图页面

    参数:
        doc: App.Document
        template_path: 图框模板路径 (.svg)，None 使用默认 A4 横向
        name: 页面名称

    返回:
        TechDraw.DrawPage 对象
    """
    page = doc.addObject("TechDraw::DrawPage", name)

    if template_path is None:
        # FreeCAD 自带 A4 模板
        template_path = (FreeCAD.getResourceDir()
                 + "Mod/TechDraw/Templates/Default_Template_A4_Landscape.svg")

    template = doc.addObject("TechDraw::DrawSVGTemplate", "Template")
    template.Template = template_path
    page.Template = template
    doc.recompute()
    print(f"已创建工程图页面: {name}")
    return page


def add_view(page, source_obj, direction="Front", x=100, y=100, scale=1.0):
    """
    添加视图

    参数:
        page: TechDraw.DrawPage
        source_obj: 源对象（Part/PartDesign Body）
        direction: 视图方向 "Front" | "Top" | "Right" | "Left" | "Rear" | "Bottom"
        x, y: 视图位置 (mm)
        scale: 比例

    返回:
        TechDraw.DrawViewPart 对象
    """
    doc = FreeCAD.ActiveDocument
    view = doc.addObject("TechDraw::DrawViewPart", "View" + direction)
    view.Source = [source_obj]
    view.Direction = getattr(TechDraw, direction) if hasattr(TechDraw, direction) else FreeCAD.Vector(0, -1, 0)
    view.X = x
    view.Y = y
    view.Scale = scale
    page.addView(view)
    doc.recompute()
    return view


def add_projection_group(page, source_obj, x=100, y=100, scale=1.0):
    """
    添加投影组（主视图 + 三视图）

    返回:
        TechDraw.DrawProjGroup 对象
    """
    doc = FreeCAD.ActiveDocument
    group = doc.addObject("TechDraw::DrawProjGroup", "ProjGroup")
    group.Source = [source_obj]
    group.X = x
    group.Y = y
    group.ScaleType = "Custom"
    group.Scale = scale
    page.addView(group)
    doc.recompute()
    return group


def add_section_view(page, base_view, direction, x, y, scale=1.0):
    """
    添加剖视图

    参数:
        base_view: 基础视图
        direction: 剖切方向向量
        x, y: 放置位置
        scale: 比例

    返回:
        TechDraw.DrawViewSection 对象
    """
    doc = FreeCAD.ActiveDocument
    section = doc.addObject("TechDraw::DrawViewSection", "Section")
    section.BaseView = base_view
    section.SectionNormal = direction
    section.X = x
    section.Y = y
    section.Scale = scale
    page.addView(section)
    doc.recompute()
    return section


def add_dimension(page, view, edge1, edge2, x, y, dim_type="Distance"):
    """
    添加尺寸标注

    参数:
        page: TechDraw.DrawPage
        view: 视图对象
        edge1, edge2: 边名称（如 "Edge1"）
        x, y: 标注位置
        dim_type: "Distance" | "DistanceX" | "DistanceY" | "Radius" | "Diameter" | "Angle"
    """
    doc = FreeCAD.ActiveDocument

    dim_map = {
        "Distance": "TechDraw::DrawViewDimension",
        "DistanceX": "TechDraw::DrawViewDimension",
        "DistanceY": "TechDraw::DrawViewDimension",
        "Radius": "TechDraw::DrawViewDimension",
        "Diameter": "TechDraw::DrawViewDimension",
        "Angle": "TechDraw::DrawViewDimension",
    }

    dim = doc.addObject(dim_map.get(dim_type, "TechDraw::DrawViewDimension"), "Dim")
    dim.Type = dim_type
    dim.References2D = [(view, edge1), (view, edge2)]
    dim.X = x
    dim.Y = y
    doc.recompute()
    return dim


def add_annotation(page, text, x, y):
    """
    添加文字注释

    参数:
        page: TechDraw.DrawPage
        text: 注释文本
        x, y: 位置
    """
    doc = FreeCAD.ActiveDocument
    anno = doc.addObject("TechDraw::DrawViewAnnotation", "Annotation")
    anno.Text = [text]
    anno.X = x
    anno.Y = y
    doc.recompute()
    return anno


def export_page_to_pdf(page, output_path):
    """
    导出工程图为 PDF

    参数:
        page: TechDraw.DrawPage
        output_path: PDF 文件路径
    """
    TechDrawGui.exportPageAsPdf(page, output_path)
print(f"PDF 导出成功: {output_path}")


def export_page_to_svg(page, output_path):
    """
    导出工程图为 SVG

    参数:
        page: TechDraw.DrawPage
        output_path: SVG 文件路径
    """
    TechDrawGui.exportPageAsSvg(page, output_path)
    print(f"SVG 导出成功: {output_path}")


# 运行示例
if __name__ == "__main__":
    doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("DrawingDemo")

    # 需要一个已有的 Part 作为源
    if not doc.Objects:
        print("请先创建零件，再运行工程图示例")
        print("提示: 运行 fc_part.py 示例创建零件")
    else:
        page = create_page(doc)
        body = doc.Objects[0]
        add_view(page, body, "Front", 100, 100, 1.0)
        export_page_to_pdf(page, "/tmp/drawing_demo.pdf")
