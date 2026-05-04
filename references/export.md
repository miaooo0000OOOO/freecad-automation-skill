# 文件导出参考

## 支持的导出格式

| 格式 | 扩展名 | FreeCAD API | 说明 |
|------|--------|------------|------|
| STEP | `.step` `.stp` | `Import.export(objs, path)` | 通用 3D CAD 交换格式 |
| IGES | `.igs` `.iges` | `Import.export(objs, path)` | 传统交换格式 |
| STL | `.stl` | `Mesh.export(objs, path)` | 3D 打印/网格格式 |
| OBJ | `.obj` | `Mesh.export(objs, path)` | 3D 带材质网格 |
| BREP | `.brep` | `Part.Shape.exportBrep(path)` | OCCT 原生格式 |
| PDF | `.pdf` | `page.exportPageAsPdf(path)` | TechDraw 工程图 |
| SVG | `.svg` | `page.exportPageAsSvg(path)` | TechDraw 矢量图 |
| DXF | `.dxf` | `page.exportPageAsDxf(path)` | TechDraw/2D |

## STEP 导出

```python
import Import
Import.export(doc.Objects, "/path/to/output.step")
```

## STL 导出

```python
import Mesh

# 方式 1: 简单导出
Mesh.export(doc.Objects, "/path/to/output.stl")

# 方式 2: 控制网格精度（先 tessellate 再导出）
shape = doc.MyPart.Shape
mesh = Mesh.Mesh(shape.tessellate(0.1))  # 0.1 = 最大偏差 mm
mesh.write("/path/to/output.stl")
```

**STL 精度参数**: `tessellate(deviation)` 中 deviation 越小越精细，文件越大:
- 精细: `0.01` - `0.05`
- 中等: `0.1`
- 粗糙: `0.5` - `1.0`

## IGES 导出

```python
import Import
Import.export(doc.Objects, "/path/to/output.igs")
```

## 批量导出

```python
import os
from pathlib import Path

input_dir = Path("/path/to/fcstd/files")
output_dir = Path("/path/to/output")
output_dir.mkdir(parents=True, exist_ok=True)

for fcstd_file in input_dir.glob("*.FCStd"):
    doc = FreeCAD.openDocument(str(fcstd_file))

    step_path = output_dir / (fcstd_file.stem + ".step")
    Import.export(doc.Objects, str(step_path))

    FreeCAD.closeDocument(doc.Name)
    print(f"已导出: {step_path}")
```

## MCP 工具导出

使用 MCP 工具可以避免手工写 Python：

- `mcp_freecad_mesh_operations operation="export_mesh"` → STL/OBJ
- `mcp_freecad_mesh_operations operation="export_file"` → STEP/IGES/BREP
- `mcp_freecad_cam_operations operation="post_process"` → G-code
