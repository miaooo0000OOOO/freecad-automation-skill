"""
FreeCAD 文件导出工具
支持 STEP、STL、IGES、OBJ、PDF 等格式
在 FreeCAD 宏编辑器中运行。
"""

import FreeCAD
import Mesh
import os


def export_step(doc, output_path, objects=None):
    """
    导出为 STEP 格式

    参数:
        doc: App.Document
        output_path: 输出路径 (.step / .stp)
        objects: 要导出的对象列表，None=全部
    """
    import Import
    objs = objects if objects else doc.Objects
    Import.export(objs, output_path)
    print(f"STEP 导出成功: {output_path}")
    return True


def export_iges(doc, output_path, objects=None):
    """
    导出为 IGES 格式

    参数:
        doc: App.Document
        output_path: 输出路径 (.igs / .iges)
        objects: 要导出的对象列表，None=全部
    """
    import Import
    objs = objects if objects else doc.Objects
    Import.export(objs, output_path)
    print(f"IGES 导出成功: {output_path}")
    return True


def export_stl(doc, output_path, objects=None, deviation=0.1):
    """
    导出为 STL 格式（网格）

    参数:
        doc: App.Document
        output_path: 输出路径 (.stl)
        objects: 要导出的对象列表，None=全部
        deviation: 网格化偏差 (mm)，越小越精细
    """
    # 使用 Mesh workbench 导出以获得更好的质量控制
    objs = objects if objects else doc.Objects

    mesh_list = []
    for obj in objs:
        if obj.Shape:
            m = doc.addObject("Mesh::Feature", "TempMesh")
            m.Mesh = Mesh.Mesh(obj.Shape.tessellate(deviation))
            mesh_list.append(m)
        else:
            mesh_list.append(obj)

    Mesh.export(mesh_list, output_path)

    # 清理临时网格对象
    for m in mesh_list:
        if m.TypeId == "Mesh::Feature" and m.Name.startswith("TempMesh"):
            doc.removeObject(m.Name)

    print(f"STL 导出成功: {output_path} (偏差: {deviation}mm)")
    return True


def export_obj(doc, output_path, objects=None, deviation=0.1):
    """
    导出为 OBJ 格式

    参数同上
    """
    objs = objects if objects else doc.Objects
    mesh_list = []
    for obj in objs:
        if obj.Shape:
            m = doc.addObject("Mesh::Feature", "TempMesh")
            m.Mesh = Mesh.Mesh(obj.Shape.tessellate(deviation))
            mesh_list.append(m)
        else:
            mesh_list.append(obj)

    Mesh.export(mesh_list, output_path)
    for m in mesh_list:
        if m.TypeId == "Mesh::Feature" and m.Name.startswith("TempMesh"):
            doc.removeObject(m.Name)
    print(f"OBJ 导出成功: {output_path}")
    return True


def export_pdf(page, output_path):
    """
    导出 TechDraw 工程图为 PDF

    参数:
        page: TechDraw.DrawPage 对象
        output_path: PDF 文件路径
    """
    import TechDrawGui
    TechDrawGui.exportPageAsPdf(page, output_path)
    print(f"PDF 导出成功: {output_path}")
    return True


def export_dxf(page, output_path):
    """
    导出 TechDraw 工程图为 DXF

    参数:
        page: TechDraw.DrawPage 对象
        output_path: DXF 文件路径
    """
    import TechDrawGui
    TechDrawGui.exportPageAsDxf(page, output_path)
    print(f"DXF 导出成功: {output_path}")
    return True


def batch_export(input_dir, output_dir, input_ext=".FCStd", output_ext=".step"):
    """
    批量导出目录中的所有文件

    参数:
        input_dir: 输入目录
        output_dir: 输出目录
        input_ext: 输入文件扩展名
        output_ext: 输出格式扩展名

    返回:
        list[dict] 结果列表
    """
    import os
    os.makedirs(output_dir, exist_ok=True)
    results = []

    for filename in sorted(os.listdir(input_dir)):
        if not filename.endswith(input_ext):
            continue

        input_path = os.path.join(input_dir, filename)
        base_name = os.path.splitext(filename)[0]
        output_path = os.path.join(output_dir, base_name + output_ext)

        try:
            doc = FreeCAD.openDocument(input_path)
            export_step(doc, output_path)
            FreeCAD.closeDocument(doc.Name)
            results.append({"file": filename, "success": True, "output": output_path})
        except Exception as e:
            results.append({"file": filename, "success": False, "error": str(e)})

    success_count = sum(1 for r in results if r["success"])
    print(f"批量导出完成: {success_count}/{len(results)} 成功")
    return results


# 运行示例
if __name__ == "__main__":
    doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("ExportDemo")

    # 创建一个测试几何体
    import Part
    box = doc.addObject("Part::Box", "Box")
    box.Length = 50
    box.Width = 30
    box.Height = 20
    doc.recompute()

    export_step(doc, "/tmp/test_export.step")
    export_stl(doc, "/tmp/test_export.stl", deviation=0.05)
    print("导出完成！")
