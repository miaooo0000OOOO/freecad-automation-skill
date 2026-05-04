# 示例代码

本目录包含 FreeCAD 宏脚本示例，直接在 FreeCAD 宏编辑器中运行。

## 示例列表

| 文件 | 内容 | 学习点 |
|------|------|--------|
| `01_basic_part.py` | 圆柱体 | Part WB 基本体 |
| `02_complex_part.py` | 带孔底板 | PartDesign 特征序列、Pocket |
| `03_assembly.py` | 两零件装配 | Placement 定位、干涉检查 |
| `04_batch_export.py` | 批量导出 | 文件遍历、STEP 导出 |
| `05_drawing.py` | TechDraw 工程图 | 视图、投影、PDF 导出 |

## 运行方式

1. 打开 FreeCAD
2. 菜单: Macro → Macros... → 选择或创建宏
3. 粘贴示例代码并运行
4. 或直接在 Python 控制台: `exec(open("/path/to/example.py").read())`

## 注意事项

- FreeCAD 使用 mm 为单位，无需单位转换
- 所有示例在 FreeCAD 1.1+ 上测试
- 05_drawing.py 需要 TechDraw Workbench
