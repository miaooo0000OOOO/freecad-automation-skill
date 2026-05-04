"""
示例 4: 批量导出
读取目录中的所有 FCStd 文件，导出为 STEP 格式。
在 FreeCAD 宏编辑器中运行。
"""

import FreeCAD
import Import
import os
from pathlib import Path

# === 配置 ===
INPUT_DIR = "/tmp/fcstd_parts"     # 修改为你的路径
OUTPUT_DIR = "/tmp/step_output"    # 修改为你的路径
OUTPUT_EXT = ".step"

os.makedirs(OUTPUT_DIR, exist_ok=True)

results = {"success": 0, "failed": 0, "skipped": 0}

for filename in sorted(os.listdir(INPUT_DIR)):
    if not filename.endswith(".FCStd"):
        results["skipped"] += 1
        continue

    input_path = os.path.join(INPUT_DIR, filename)
    base_name = os.path.splitext(filename)[0]
    output_path = os.path.join(OUTPUT_DIR, base_name + OUTPUT_EXT)

    try:
        doc = FreeCAD.openDocument(input_path)
        Import.export(doc.Objects, output_path)
        FreeCAD.closeDocument(doc.Name)
        print(f"  OK: {filename} → {output_path}")
        results["success"] += 1
    except Exception as e:
        print(f"FAIL: {filename} — {e}")
        results["failed"] += 1

print(f"\n批量导出完成: {results['success']} 成功, {results['failed']} 失败, {results['skipped']} 跳过")
