"""多轮对话 CLI 工具 v0 —— 阶段一验收件的起点骨架

这是老师搭的最小可运行版本，先跑通它，再做 README 里的 5 个作业。
核心概念只有一个：多轮对话 = 不断往 messages 列表里追加历史。

用法：
  1. 复制 .env.example 为 .env，填入你的 DEEPSEEK_API_KEY
  2. pip install -r requirements.txt
  3. python main.py
  4. 直接对话；/c 清空历史，/q 退出
"""
import json
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

# 这台机器的环境变量里残留了一个失效的本地代理，会把所有 HTTP 请求拦成 502。
# NO_PROXY="*" 让本进程的所有请求直连，绕开代理。
# 知识点：SDK 底层的 httpx 会读取环境变量里的代理设置——这就是「环境变量影响程序行为」的实例。
os.environ["NO_PROXY"] = "*"
os.environ["no_proxy"] = "*"

load_dotenv()

# DeepSeek 的 API 兼容 OpenAI SDK：只需要换 base_url，其余用法完全一样
# 这也是为什么 JD 里写「熟悉 OpenAI API」就约等于会调所有主流模型
client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

SYSTEM_PROMPT = "你是一个简洁、专业的编程学习助手，回答控制在 200 字以内。"
HISTORY_FILE = "chat_history.json"


def chat_once(messages: list) -> str:
    """调用一次模型，返回回答文本。

    作业 4：给这里加上异常处理 —— 网络超时、限流(429)时重试 3 次，
    其他错误打印友好提示而不是让程序崩溃。
    """
    stream = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=True,          # 唯一的新参数：要求服务器边生成边推送
    )
    # 1. 循环【开始前】定义一个空字符串
    answer = ""
    usage = None                          # 先声明，等最后一个 chunk 来填
    for chunk in stream:
        # 守卫：有 choices 且有内容，才处理正文碎片
        if chunk.choices and chunk.choices[0].delta.content:
            piece = chunk.choices[0].delta.content
            print(piece, end="", flush=True)
            answer = answer + piece
        # 最后一个 chunk 会在这一步把 usage 交出来
        if chunk.usage:
            usage = chunk.usage

    print()   # 换行
    print(f"  [tokens] 输入 {usage.prompt_tokens} / 输出 {usage.completion_tokens}")
    return answer


def save_history(messages: list) -> None:
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)


def new_messages() -> list:
    """造一个全新的对话状态（只有 system 人设）。"""
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def load_history() -> list:
    """启动时调用：文件存在且非空 → 读回来续聊；否则 → 全新开始。"""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)      # 只读一次！
        if data:
            return data
    return new_messages()


def main() -> None:
    # messages 是整个多轮对话的核心数据结构：
    # system 放最前面定人设，user/assistant 交替追加就是「记忆」
    messages = load_history()
    print("DeepSeek CLI v0（/c 清空历史，/q 退出）")
    while True:
        try:
            user_input = input("\n你> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n再见。")
            sys.exit(0)

        if user_input == "/q":
            print("再见。")
            break
        if user_input == "/c":
            messages = new_messages()
            save_history(messages)
            print("历史已清空。")
            continue
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        print("\nAI> ")
        answer = chat_once(messages)
        # 关键一步：把回答也放进 messages，下一轮模型才「记得」刚才说了什么
        messages.append({"role": "assistant", "content": answer})
        save_history(messages)


if __name__ == "__main__":
    main()
