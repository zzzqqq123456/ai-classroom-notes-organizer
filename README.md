# AI课堂笔记整理官

> 从课堂PPT或录音转写文本中，AI自动提炼结构化笔记——区分重点/补充/段子，标记考试重点，关联新旧知识。

## 选题信息

| 项目 | 内容 |
|------|------|
| 选题编号 | 3 |
| 系统名称 | AI课堂笔记整理官 |
| 所属分类 | 学习学业 |
| 落地难度 | ★★轻依赖（需 pip install openai python-pptx） |

### 核心痛点

> 上课抄PPT没听讲，课后录音不想回听，笔记没重点，新旧知识连不起来。

### AI核心价值

| 能力 | 传统工具能否实现 | AI如何做到 |
|------|:---:|------|
| 语义分类（重点vs闲聊） | ❌ | 理解上下文语义，区分知识点和段子 |
| 考试重点预判 | ❌ | 基于学科理解判断考点 |
| 知识体系关联 | ❌ | 自动发现新旧知识联系 |
| 口语化文本提炼 | ❌ | 从转写文本中提炼学术表达 |

## 功能简介

1. **多种输入方式**——支持直接粘贴文本、从PPTX文件提取、从文本文件读取
2. **AI智能分类**——将内容分为重点知识(🔴)、补充说明(🟡)、课堂段子(⚪)
3. **考试重点标记**——用 ⭐/⭐⭐ 标记可能的考点
4. **知识关联**——自动标注新知识与已学知识的联系
5. **结构化输出**——生成层次分明的Markdown笔记

## 快速开始

```bash
# 1. 安装依赖
cd skill/scripts
pip install -r requirements.txt

# 2. 配置API密钥
cp ../references/config_example.json ../references/config.json
# 编辑 config.json，填入API密钥

# 3. 运行（从测试数据开始）
python notes_organizer.py --input-mode file --input-file ../../data/sample_ppt_text.txt --output notes.md

# 4. 测试模式（无需API密钥）
python notes_organizer.py --input-mode file --input-file ../../data/sample_transcript.txt --output test_output.md --test-mode
```

## 项目结构

```
ai-classroom-notes-organizer/
├── skill/                          # Skill技能文件
│   ├── SKILL.md                    # 技能定义文件（含yaml前端配置）
│   ├── scripts/                    # 脚本/工具代码
│   │   ├── notes_organizer.py      # 主程序：笔记整理入口
│   │   ├── ppt_extractor.py        # PPTX文本提取工具
│   │   └── requirements.txt        # Python依赖
│   └── references/                 # 参考文件/配置文件
│       ├── prompt_template.md      # AI提示词模板
│       ├── config_example.json     # 配置文件示例
│       └── usage_guide.md          # 详细使用指南
├── data/                           # 测试数据
│   ├── sample_ppt_text.txt         # 样例PPT文本（数据结构课程）
│   ├── sample_transcript.txt       # 样例录音转写（操作系统课程）
│   └── sample_output.md            # 预期输出示例
├── tests/                          # 测试记录
│   └── test_record.md              # 测试环境、步骤、结果
├── iteration/                      # 迭代升级说明
│   └── iteration_log.md            # 5个迭代方向
└── README.md                       # 本文件
```

## API推荐

| 平台 | 免费额度 | 推荐理由 |
|------|---------|---------|
| DeepSeek | 新用户赠送 | 价格便宜，效果好，OpenAI兼容 |
| 通义千问 | 学生免费 | 中文理解强，兼容OpenAI接口 |
| 豆包 | 新用户赠送 | 响应快，适合实时场景 |

详细配置见 [使用指南](skill/references/usage_guide.md)。
