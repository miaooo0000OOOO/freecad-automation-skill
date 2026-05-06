# 高级功能参考

## Spreadsheet 参数驱动

尽可能使用参数化建模的核心工具：

```python
# 创建参数表
sheet = doc.addObject("Spreadsheet::Sheet", "Params")

# 设置值
sheet.set("A1", "100")    # 长度
sheet.set("B1", "50")     # 宽度
sheet.set("C1", "3")      # 厚度
sheet.set("D1", "15")     # 孔径

# 设置别名（关键步骤）
sheet.setAlias("A1", "length")
sheet.setAlias("B1", "width")
sheet.setAlias("C1", "thickness")
sheet.setAlias("D1", "hole_dia")

# 绑定到对象
box.setExpression("Length", "Params.length")
box.setExpression("Width", "Params.width")
box.setExpression("Height", "Params.thickness")

doc.recompute()
```

## Draft（2D 绘图）

```python
import Draft

# 直线
Draft.makeLine(p1, p2)

# 矩形
Draft.makeRectangle(length=100, height=50)

# 圆
Draft.makeCircle(radius=25)

# 阵列
Draft.makeArray(obj, FreeCAD.Vector(50, 0, 0), 360, 6)
```
