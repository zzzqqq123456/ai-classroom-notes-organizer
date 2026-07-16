# AI课堂笔记整理官 —— 使用指南

## 快速开始

### 1. 安装依赖

```bash
cd skill/scripts
pip install -r requirements.txt
```

### 2. 配置API密钥

复制配置示例文件并填入你的API密钥：

```bash
cp references/config_example.json references/config.json
```

编辑 `config.json`：

```json
{
  "api_key": "sk-xxxxxxxxxxxxxxxx",
  "base_url": "https://api.deepseek.com/v1",
  "model": "deepseek-chat"
}
```

#### 获取API密钥

| 平台 | 注册地址 | 免费额度 | base_url |
|------|---------|---------|----------|
| DeepSeek | https://platform.deepseek.com | 新用户赠送 | https://api.deepseek.com/v1 |
| 通义千问 | https://dashscope.aliyun.com | 学生免费 | https://dashscope.aliyuncs.com/compatible-mode/v1 |
| 豆包 | https://www.volcengine.com | 新用户赠送 | https://ark.cn-beijing.volces.com/api/v3 |

### 3. 运行

#### 方式一：粘贴文本（最简单）

```bash
python scripts/notes_organizer.py --input-mode text --output my_notes.md
```

程序会提示你粘贴内容，输入完成后在新行输入 `EOF` 结束。

#### 方式二：从PPTX文件提取

```bash
python scripts/notes_organizer.py --input-mode pptx --input-file 课件.pptx --output my_notes.md
```

程序会自动提取PPTX中的所有文本（包括备注），然后交给AI整理。

#### 方式三：从文本文件读取

```bash
python scripts/notes_organizer.py --input-mode file --input-file 录音转写.txt --output my_notes.md
```

#### 方式四：测试模式（无需API密钥）

```bash
python scripts/notes_organizer.py --input-mode file --input-file test.txt --output test_output.md --test-mode
```

测试模式不会调用AI API，仅验证程序流程是否正常。

## 也可以单独使用PPT提取工具

```bash
python scripts/ppt_extractor.py 课件.pptx > extracted_text.txt
```

提取的文本可以手动检查后再交给AI整理。

## 环境变量配置（可选）

如果不使用配置文件，也可以通过环境变量设置：

```bash
# Linux/Mac
export AI_API_KEY="sk-xxxxxxxx"
export AI_BASE_URL="https://api.deepseek.com/v1"
export AI_MODEL="deepseek-chat"

# Windows PowerShell
$env:AI_API_KEY="sk-xxxxxxxx"
$env:AI_BASE_URL="https://api.deepseek.com/v1"
$env:AI_MODEL="deepseek-chat"
```

## 常见问题

### Q: 报错 "No module named 'openai'"
A: 运行 `pip install openai`

### Q: 报错 "No module named 'pptx'"
A: 运行 `pip install python-pptx`

### Q: API调用报错 "AuthenticationError"
A: 检查 config.json 中的 api_key 是否正确

### Q: 输出内容被截断
A: 可能是 max_tokens 设置太小，编辑 notes_organizer.py 中的 max_tokens 参数

### Q: PPT提取的文本不完整
A: 部分PPT可能使用图片而非文本框，文本提取工具无法提取图片中的文字。建议手动补充。

## 最佳实践

1. **录音转写推荐工具**：飞书妙记、通义听悟、讯飞听见（均提供免费额度）
2. **整理后及时复习**：AI生成的笔记建议在24小时内阅读一遍，手动补充个人理解
3. **定期迭代提示词**：根据不同课程特点，调整 references/prompt_template.md 中的提示词
4. **结合知识管理工具**：将生成的笔记导入 Obsidian/Notion，利用双链功能建立知识网络
