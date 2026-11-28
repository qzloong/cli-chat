# 01-cli-chat · 阶段一验收件：多轮对话 CLI 工具

> 目标：跑通 v0 → 完成 5 个作业 → 推上 GitHub（带 README + 录屏/截图）。
> 这就是简历上第一个项目的雏形。

## 环境（只需装这一次）

```bash
# 1. 确认 Python（你已有 3.13，无需重装）
python --version

# 2. 进入项目目录，创建虚拟环境（相当于 Java 的 Maven 隔离依赖）
cd 01-cli-chat
python -m venv .venv

# 3. 激活虚拟环境（Git Bash）
source .venv/Scripts/activate

# 4. 装依赖
pip install -r requirements.txt

# 5. 配置 key
cp .env.example .env   # 然后编辑 .env 填入你的 DEEPSEEK_API_KEY
```

编辑器：**VS Code 或 Cursor 任选其一**，装 Python 扩展即可。不建议这一阶段碰 Conda/Docker/数据库——阶段二、四才用得上。

## 运行

```bash
python main.py
```

## 作业清单（按顺序做，每完成一个 git commit 一次）

| # | 作业 | 学到什么 |
|---|---|---|
| 1 | 跑通 v0，和 AI 连续对话 3 轮验证「记忆」生效 | messages 数据结构、多轮对话原理 |
| 2 | 把回答改成**流式输出**（`stream=True`，逐段打印） | 流式响应的迭代协议，聊天气泡体验的来源 |
| 3 | 对话历史保存/加载到本地 JSON 文件（重启可续聊） | 持久化、序列化——阶段二向量库的前置直觉 |
| 4 | `chat_once` 加异常处理：超时/429 限流重试 3 次 | 生产级 API 调用的健壮性，面试常问 |
| 5 | 用 DeepSeek 的 JSON Mode 实现结构化输出（如让模型输出 `{"意图": ..., "关键词": [...]}` 并解析打印） | 结构化输出 = Function Calling 的地基 |

## 交付标准（对齐真实 JD 的验收口径）

- [ ] GitHub 仓库：源码 + README（写清是什么/怎么跑/架构一句话）
- [ ] 至少 5 个 commit，信息清楚（如 `feat: 支持流式输出`）
- [ ] .gitignore 排除 `.env` 和 `.venv`
- [ ] 演示截图或录屏放进 README

## 卡住了怎么办

直接在工作区对话里问我，贴报错原文。卡超过 30 分钟就问，别自己耗。
