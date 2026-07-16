#!/usr/bin/env python3
"""
PPTX文本提取工具
从PowerPoint文件中提取所有幻灯片的文本内容，保留幻灯片分隔结构。

用法:
    python ppt_extractor.py <pptx文件路径>

输出: 打印提取的文本到stdout，每页幻灯片用 --- 分隔
"""

import sys
from pathlib import Path

try:
    from pptx import Presentation
except ImportError:
    print("错误: 需要安装 python-pptx 库", file=sys.stderr)
    print("请运行: pip install python-pptx", file=sys.stderr)
    sys.exit(1)


def extract_text_from_pptx(pptx_path: str) -> str:
    """
    从PPTX文件中提取所有文本内容。

    Args:
        pptx_path: PPTX文件路径

    Returns:
        提取的文本，每页幻灯片用 "--- 第N页 ---" 分隔
    """
    path = Path(pptx_path)
    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {pptx_path}")
    if path.suffix.lower() != ".pptx":
        raise ValueError(f"仅支持 .pptx 格式，收到: {path.suffix}")

    prs = Presentation(str(path))
    slides_text = []

    for idx, slide in enumerate(prs.slides, 1):
        slide_lines = [f"--- 第{idx}页幻灯片 ---"]

        for shape in slide.shapes:
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    text = paragraph.text.strip()
                    if text:
                        slide_lines.append(text)

            # 提取表格中的文本
            if shape.has_table:
                table = shape.table
                for row in table.rows:
                    row_texts = []
                    for cell in row.cells:
                        cell_text = cell.text.strip()
                        if cell_text:
                            row_texts.append(cell_text)
                    if row_texts:
                        slide_lines.append(" | ".join(row_texts))

        # 提取备注（老师讲课时的补充说明，非常重要）
        if slide.has_notes_slide:
            notes_text = slide.notes_slide.notes_text_frame.text.strip()
            if notes_text:
                slide_lines.append(f"[备注] {notes_text}")

        slides_text.append("\n".join(slide_lines))

    return "\n\n".join(slides_text)


def main():
    if len(sys.argv) < 2:
        print("用法: python ppt_extractor.py <pptx文件路径>", file=sys.stderr)
        sys.exit(1)

    pptx_path = sys.argv[1]
    try:
        text = extract_text_from_pptx(pptx_path)
        print(text)
    except Exception as e:
        print(f"提取失败: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
