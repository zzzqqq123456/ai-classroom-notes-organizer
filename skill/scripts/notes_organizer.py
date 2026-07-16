#!/usr/bin/env python3
"""
AI课堂笔记整理官 —— 主程序

将课堂PPT文本或录音转写内容，通过AI自动整理为结构化学习笔记。

用法:
    # 方式1: 直接粘贴文本
    python notes_organizer.py --input-mode text --output notes.md

    # 方式2: 从PPTX文件提取并整理
    python notes_organizer.py --input-mode pptx --input-file lecture.pptx --output notes.md

    # 方式3: 从文本文件读取
    python notes_organizer.py --input-mode file --input-file transcript.txt --output notes.md

    # 方式4: 使用测试模式（不需要API，使用模拟输出）
    python notes_organizer.py --input-mode file --input-file transcript.txt --output notes.md --test-mode
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# 将当前目录加入路径，以便导入ppt_extractor
sys.path.insert(0, str(Path(__file__).parent))

from ppt_extractor import extract_text_from_pptx

# ============================================================
# 配置加载
# ============================================================

CONFIG_PATHS = [
    Path(__file__).parent.parent / "references" / "config.json",
    Path(__file__).parent.parent / "config.json",
    Path.cwd() / "config.json",
]


def load_config() -> dict:
    """从候选路径加载配置文件"""
    for config_path in CONFIG_PATHS:
        if config_path.exists():
            with open(config_path, "r", encoding="utf-8") as f:
                return json.load(f)

    # 没有找到配置文件，使用环境变量
    api_key = os.environ.get("AI_API_KEY", "")
    base_url = os.environ.get("AI_BASE_URL", "https://api.deepseek.com/v1")
    model = os.environ.get("AI_MODEL", "deepseek-chat")

    if api_key:
        return {"api_key": api_key, "base_url": base_url, "model": model}

    return None


# ============================================================
# 输入获取
# ============================================================

def get_input_text(args) -> str:
    """根据输入模式获取原始文本"""
    if args.input_mode == "text":
        print("=" * 60)
        print("请粘贴课堂PPT文本或录音转写内容")
        print("输入完成后，在新的一行输入 EOF 结束输入")
        print("=" * 60)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "EOF":
                break
            lines.append(line)
        return "\n".join(lines)

    elif args.input_mode == "pptx":
        if not args.input_file:
            print("错误: pptx模式需要指定 --input-file", file=sys.stderr)
            sys.exit(1)
        print(f"正在从PPTX文件提取文本: {args.input_file}")
        return extract_text_from_pptx(args.input_file)

    elif args.input_mode == "file":
        if not args.input_file:
            print("错误: file模式需要指定 --input-file", file=sys.stderr)
            sys.exit(1)
        with open(args.input_file, "r", encoding="utf-8") as f:
            return f.read()

    else:
        print(f"错误: 未知输入模式 {args.input_mode}", file=sys.stderr)
        sys.exit(1)


# ============================================================
# AI提示词构建
# ============================================================

def build_system_prompt() -> str:
    """构建系统提示词，定义AI的角色和任务"""
    return """你是一位专业的课堂笔记整理官。你的任务是将课堂PPT文本或录音转写内容整理为结构化的学习笔记。

## 你的核心能力

1. **内容智能分类**——理解每段内容的语义，分为三类：
   - 🔴 重点知识：核心概念、定义、公式、定理、老师反复强调的内容
   - 🟡 补充说明：对重点的扩展解释、案例、背景知识、推导过程
   - ⚪ 课堂段子：闲聊、笑话、与课程无关的内容（在笔记中省略或简略提及）

2. **考试重点标记**——基于你对学科考试规律的理解：
   - 用 ⭐ 标记很可能出现在考试中的重点
   - 用 ⭐⭐ 标记必考内容
   - 判断依据：老师反复强调、定义性内容、公式推导、典型例题

3. **知识体系关联**——在笔记中：
   - 标注新知识与已学知识的联系
   - 用 > 💡 **知识关联**：... 格式输出关联说明
   - 帮助学生建立知识网络，而非孤立记忆

4. **信息提炼**——从口语化的转写文本中：
   - 提炼出精准的学术表达
   - 去除口语化的"嗯"、"那个"、"就是说"等
   - 保留老师讲解的逻辑脉络

## 输出格式要求

生成Markdown格式的笔记，结构如下：

```
# [课程主题]

> 📅 整理时间：[日期]
> 📝 来源：[PPT/录音转写]

---

## 一、[第一个主题] 🔴⭐

### 1.1 [子标题]
[结构化内容]

> 💡 **知识关联**：[与已学知识的联系]

---

## 二、[第二个主题] 🔴

...
```

## 注意事项

- 如果输入是录音转写，文本可能包含口语化表达和错别字，你需要理解真实含义
- 如果输入是PPT文本，可能比较碎片化，你需要补充逻辑连接
- 保持笔记的层次结构清晰，便于复习
- 不要遗漏任何重点知识
- 段子和闲聊内容不需要出现在笔记中，除非其中包含知识点
- 如果内容太少或信息不足，在笔记末尾注明"⚠️ 内容信息不足，建议补充"
"""


def build_user_prompt(raw_text: str) -> str:
    """构建用户提示词"""
    return f"""请将以下课堂内容整理为结构化学习笔记：

<课堂内容>
{raw_text}
</课堂内容>

请按照系统提示中定义的格式输出整理后的笔记。"""


# ============================================================
# AI调用
# ============================================================

def call_ai_api(config: dict, system_prompt: str, user_prompt: str) -> str:
    """调用OpenAI兼容的API"""
    try:
        from openai import OpenAI
    except ImportError:
        print("错误: 需要安装 openai 库", file=sys.stderr)
        print("请运行: pip install openai", file=sys.stderr)
        sys.exit(1)

    client = OpenAI(
        api_key=config["api_key"],
        base_url=config.get("base_url", "https://api.deepseek.com/v1"),
    )

    print("正在调用AI整理笔记...", flush=True)

    response = client.chat.completions.create(
        model=config.get("model", "deepseek-chat"),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,  # 低温度保证输出稳定
        max_tokens=4096,
    )

    return response.choices[0].message.content


# ============================================================
# 测试模式（无需API密钥）
# ============================================================

def generate_test_output(raw_text: str) -> str:
    """测试模式下生成模拟输出，用于验证程序流程"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"""# 课堂笔记整理结果（测试模式）

> 📅 整理时间：{now}
> 📝 来源：测试输入
> ⚠️ 此为测试模式输出，未调用AI API。请配置config.json后使用真实模式。

---

## 输入内容摘要

- 输入字符数：{len(raw_text)}
- 输入行数：{len(raw_text.splitlines())}
- 前200字符预览：
  {raw_text[:200]}...

---

## 测试模式说明

测试模式用于验证：
1. 输入获取功能正常
2. 文件读写功能正常
3. 程序流程完整

要使用完整的AI整理功能，请：
1. 复制 references/config_example.json 为 config.json
2. 填入你的API密钥
3. 重新运行（不带 --test-mode 参数）
"""


# ============================================================
# 主函数
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description="AI课堂笔记整理官 - 将课堂内容整理为结构化笔记"
    )
    parser.add_argument(
        "--input-mode",
        choices=["text", "pptx", "file"],
        default="text",
        help="输入模式：text=粘贴文本, pptx=PPTX文件, file=文本文件",
    )
    parser.add_argument(
        "--input-file",
        type=str,
        default=None,
        help="输入文件路径（pptx和file模式需要）",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="notes.md",
        help="输出文件路径（默认: notes.md）",
    )
    parser.add_argument(
        "--test-mode",
        action="store_true",
        help="测试模式：不调用API，使用模拟输出",
    )
    args = parser.parse_args()

    # 1. 获取输入
    raw_text = get_input_text(args)

    if not raw_text.strip():
        print("错误: 输入内容为空", file=sys.stderr)
        sys.exit(1)

    print(f"输入内容长度: {len(raw_text)} 字符")

    # 2. 生成笔记
    if args.test_mode:
        print("运行在测试模式（不调用AI API）")
        notes = generate_test_output(raw_text)
    else:
        config = load_config()
        if config is None:
            print("\n错误: 未找到配置文件或API密钥", file=sys.stderr)
            print("请按以下步骤配置:", file=sys.stderr)
            print(
                "  1. 复制 references/config_example.json 为 config.json",
                file=sys.stderr,
            )
            print("  2. 填入你的API密钥", file=sys.stderr)
            print("  3. 或设置环境变量 AI_API_KEY", file=sys.stderr)
            print(
                "\n或使用测试模式验证程序流程: python notes_organizer.py --test-mode ...",
                file=sys.stderr,
            )
            sys.exit(1)

        system_prompt = build_system_prompt()
        user_prompt = build_user_prompt(raw_text)
        notes = call_ai_api(config, system_prompt, user_prompt)

    # 3. 写入输出文件
    output_path = Path(args.output)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(notes)

    print(f"\n✅ 笔记已生成: {output_path.absolute()}")
    print(f"   文件大小: {output_path.stat().st_size} 字节")


if __name__ == "__main__":
    main()
