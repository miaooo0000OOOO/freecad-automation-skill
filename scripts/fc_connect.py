"""
FreeCAD 文档操作工具
在 FreeCAD 宏编辑器中运行，提供新建、打开、保存文档的函数
"""

import FreeCAD
import os


def new_document(name="Unnamed"):
    """
    创建新文档

    参数:
        name: 文档名称

    返回:
        App.Document 对象
    """
    doc = FreeCAD.newDocument(name)
    print(f"已创建新文档: {doc.Name}")
    return doc


def open_document(file_path):
    """
    打开已有文档

    参数:
        file_path: 文件路径（.FCStd / .step / .stp / .igs / .iges）

    返回:
        App.Document 对象
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")

    doc = FreeCAD.openDocument(file_path)
    print(f"已打开: {file_path}")
    return doc


def save_document(doc=None, file_path=None):
    """
    保存文档

    参数:
        doc: App.Document，None 则保存活动文档
        file_path: 另存为路径，None 则保存到原位置

    返回:
        bool 成功/失败
    """
    if doc is None:
        doc = FreeCAD.ActiveDocument
    if doc is None:
        raise RuntimeError("没有活动文档")

    if file_path:
        doc.saveAs(file_path)
        print(f"已另存为: {file_path}")
    else:
        doc.save()
        print(f"已保存: {doc.FileName}")
    return True


def close_document(doc=None):
    """关闭文档"""
    if doc is None:
        doc = FreeCAD.ActiveDocument
    if doc:
        name = doc.Name
        FreeCAD.closeDocument(name)
        print(f"已关闭文档: {name}")


def get_active_document():
    """获取当前活动文档"""
    doc = FreeCAD.ActiveDocument
    if doc is None:
        raise RuntimeError("没有活动文档，请先创建或打开一个文档")
    return doc


# 运行示例
if __name__ == "__main__":
    doc = new_document("MyPart")
    print(f"文档对象: {doc}")
