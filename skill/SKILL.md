---
name: ai-classroom-notes-organizer
description: |
  AI课堂笔记整理官——将课堂PPT内容或录音转写文本自动整理为结构化笔记。
  AI智能区分重点知识/补充说明/课堂段子，标记考试重点，关联新旧知识，
  生成可直接复习的Markdown笔记。
triggers:
  - 整理课堂笔记
  - 笔记整理
  - 课堂笔记
  - 整理PPT
  - notes organize
  - classroom notes
  - 整理录音笔记
---

# AI课堂笔记整理官

## 功能概述

将课堂PPT文本或录音转写内容，通过AI自动整理为结构化学习笔记。

### 核心能力

1. **内容智能分类**——AI理解上下文语义，将课堂内容分为三类：
   - 🔴 **重点知识**：老师强调的核心概念、定义、公式、结论
   - 🟡 **补充说明**：对重点的扩展解释、案例、背景
   - ⚪ **课堂段子**：闲聊、笑话、与课程无关的内容（自动过滤或折叠）

2. **考试重点标记**——基于学科理解和内容强调程度，预判可能的考点，用 ⭐ 标记

3. **知识体系关联**——识别新知识与已学知识的联系，建立知识网络

4. **结构化输出**——生成层次分明的Markdown笔记，支持直接导入Notion/Obsidian

### AI核心价值

> 以下能力是传统工具（关键词匹配、模板填充）根本做不到的，必须依赖AI的语义理解：

- **语义分类**：理解"老师讲了个笑话但笑话里藏着知识点" vs "纯闲聊"的区别
- **考点预判**：基于对学科考试规律的深度理解，判断哪些内容更可能被考
- **知识关联**：自动发现"今天讲的卷积神经网络和上周讲的特征提取之间的关系"
- **信息提炼**：从口语化的录音转写中，提炼出精准的学术表达

## 使用方式

### 方式一：直接粘贴文本

```bash
python scripts/notes_organizer.py --input-mode text --output notes.md
```

运行后按提示粘贴PPT文本或录音转写内容，输入 `EOF` 结束。

### 方式二：从PPTX文件提取

```bash
python scripts/notes_organizer.py --input-mode pptx --input-file lecture.pptx --output notes.md
```

### 方式三：从文本文件读取

```bash
python scripts/notes_organizer.py --input-mode file --input-file transcript.txt --output notes.md
```

### 配置

首次使用前，复制 `references/config_example.json` 为 `config.json` 并填入API密钥：

```json
{
  "api_key": "your-api-key-here",
  "base_url": "https://api.deepseek.com/v1",
  "model": "deepseek-chat"
}
```

支持任何OpenAI兼容的API（DeepSeek/通义千问/豆包等）。

## 依赖安装

```bash
pip install -r scripts/requirements.txt
```

## 文件结构

```
skill/
├── SKILL.md                      # 本文件——技能定义
├── scripts/
│   ├── notes_organizer.py        # 主程序：笔记整理入口
│   ├── ppt_extractor.py          # PPTX文本提取工具
│   └── requirements.txt          # Python依赖
└── references/
    ├── prompt_template.md        # AI提示词模板（可自定义）
    ├── config_example.json       # 配置文件示例
    └── usage_guide.md            # 详细使用指南
```

## 输出示例

生成的笔记格式如下：

```markdown
# 数据结构——树与二叉树

> 📅 整理时间：2025-07-16
> 📝 来源：课堂PPT + 录音转写

---

## 一、树的基本概念 🔴⭐

### 1.1 定义
树是n(n≥0)个节点的有限集合...

### 1.2 关键术语
- **度**：节点拥有的子树数
- **深度**：树中节点的最大层次

---

## 二、二叉树 🔴⭐

### 2.1 定义与性质
（AI提炼的结构化内容）

> 💡 **知识关联**：二叉树可以看作上周讲的"链表"的扩展——
> 链表每个节点只有一个后继，二叉树每个节点最多两个。

---
```
