# 装配体 API 参考

FreeCAD 有多个装配 Workbench。常见方案：

| Workbench | 特点 | 适用场景 |
|-----------|------|---------|
| 内置 Assembly (1.1+) | 官方集成，约束驱动 | 标准机械装配 |
| A2Plus | 约束驱动，稳定成熟 | 通用装配 |
| Assembly3 | 约束+连接，功能最全 | 复杂装配/运动仿真 |
| Assembly4 | LCS 定位，自上而下 | 参数化装配 |

安装: `Tools → Addon Manager → 搜索对应 Workbench`

## 内置 Assembly (FreeCAD 1.1+)

### 创建装配体

```python
asm = doc.addObject("Assembly::AssemblyObject", "Assembly")
```

### 添加零件

```python
# 从文件插入
import Import
Import.insert("/path/to/part.step", doc.Name)
# 拖动到 Assembly 容器中
```

配合操作通过 GUI 的 Joint 工具完成，Python API 仍在完善中。

## A2Plus Workbench

### 导入零件

```python
import a2plib
a2plib.insertPart(doc, "/path/to/part.fcstd")
```

### 添加约束

```python
# 面贴合 (PlaneCoincident)
a2plib.planeConstraint(
    doc.Assembly, obj1.Name, "Face6",
    obj2.Name, "Face3"
)

# 轴同心 (AxialCoincident)
a2plib.axialConstraint(
    doc.Assembly, obj1.Name, "Edge1",
    obj2.Name, "Edge2"
)
```

## 通用操作（所有 WB）

### 列出装配体对象

```python
for obj in doc.Objects:
    if obj.isDerivedFrom("App::Part") or obj.isDerivedFrom("Assembly::AssemblyObject"):
        print(f"组件: {obj.Label}")
```

### 控制可见性

```python
obj.Visibility = False  # 隐藏
obj.Visibility = True   # 显示
```

### 干涉检查

```python
# 使用 Part WB 的布尔交集检查
a = doc.objA.Shape
b = doc.objB.Shape
interference = a.common(b)
if interference.Volume > 0:
    print(f"检测到干涉: {interference.Volume} mm³")
```

或使用 MCP 工具: `mcp_freecad_spatial_query operation="interference_check"`
