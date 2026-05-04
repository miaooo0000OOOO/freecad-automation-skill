"""
FreeCAD 装配体操作工具
注意: FreeCAD 有多个装配 Workbench（内置 Assembly / A2Plus / Assembly3 / Assembly4），
本模块提供通用框架，具体 API 根据实际使用的 WB 调整。

在 FreeCAD 宏编辑器中运行。
"""

import FreeCAD


def add_part_from_file(doc, file_path):
    """
    从文件导入零件到当前文档

    参数:
        doc: App.Document
        file_path: 零件文件路径 (.FCStd / .step / .stp)

    返回:
        App.DocumentObject 导入的零件
    """
    import os
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")

    ext = os.path.splitext(file_path)[1].lower()

    if ext in (".step", ".stp"):
        import Import
        Import.insert(file_path, doc.Name)
    else:
        # FCStd: 用 mergeProject
        doc.mergeProject(file_path)

    doc.recompute()
    print(f"已导入: {file_path}")
    return doc.Objects[-1] if doc.Objects else None


def get_objects(doc=None):
    """
    列出文档中所有对象

    返回:
        list[dict] 对象信息列表
    """
    if doc is None:
        doc = FreeCAD.ActiveDocument
    if doc is None:
        return []

    result = []
    for obj in doc.Objects:
        result.append({
            "name": obj.Name,
            "label": obj.Label,
            "type": obj.TypeId,
            "visible": obj.Visibility,
        })
    return result


def toggle_visibility(obj, visible=None):
    """
    切换对象可见性

    参数:
        obj: App.DocumentObject 或对象名称
        visible: True/False/None (None=切换)
    """
    if isinstance(obj, str):
        obj = FreeCAD.ActiveDocument.getObject(obj)
    if obj is None:
        raise ValueError("对象不存在")

    if visible is None:
        obj.Visibility = not obj.Visibility
    else:
        obj.Visibility = visible

    print(f"{obj.Label}: 可见性 = {obj.Visibility}")


# 以下为 Assembly WB 专用函数，根据实际使用的 WB 启用
# ============================================================

def create_assembly(doc, name="Assembly"):
    """
    创建装配体容器

    注意: 具体实现取决于使用的 Assembly WB。
    内置 Assembly (FreeCAD 1.1+): Assembly::AssemblyObject
    """
    # FreeCAD 1.1+ 内置 Assembly
    asm = doc.addObject("Assembly::AssemblyObject", name)
    print(f"已创建装配体: {asm.Name}")
    return asm


# 运行示例
if __name__ == "__main__":
    doc = FreeCAD.ActiveDocument or FreeCAD.newDocument("AssemblyDemo")
    objs = get_objects(doc)
    print(f"文档中有 {len(objs)} 个对象")
    for o in objs:
        print(f"  {o['label']} ({o['type']})")
