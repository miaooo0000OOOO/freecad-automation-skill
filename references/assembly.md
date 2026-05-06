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

✅ MCP 实测验证通过。`a.common(b)` 返回正确的干涉体积。

```python
a = doc.objA.Shape
b = doc.objB.Shape
interference = a.common(b)
if interference.Volume > 0:
    print(f"检测到干涉: {interference.Volume} mm³")
```

或通过 `mcp_freecad_execute_code` 运行 `a.common(b)` 代码。
