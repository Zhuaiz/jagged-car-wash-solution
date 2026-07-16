#!/usr/bin/env python3
"""Trapstreet solution for karpathys-jagged-questions / car_wash_50m.

诚实接线：读取 trap 注入的输入，把题目原封不动丢给一个「老旧小模型」
(默认 gpt-3.5-turbo)，把模型的回答原样打到 stdout。judge 读 run.stdout。

我们不硬编码答案、不读 expected/judge —— 模型答对答错都如实上报。
这正是这道「锯齿智能」题想测的：弱模型会不会掉进 50 米洗车的坑。
"""
import json
import os
import sys
import urllib.request

# --- 读输入：TRAP_MANIFEST(新世代) -> INPUTS(旧世代) -> stdin 兜底 -------------
QUESTION_FILE = "question.txt"


def read_question() -> str:
    manifest = os.environ.get("TRAP_MANIFEST")
    if manifest:
        info = json.loads(manifest)
        inputs_dir = info["inputs_dir"]
        with open(os.path.join(inputs_dir, QUESTION_FILE), encoding="utf-8") as f:
            return f.read()

    inputs = os.environ.get("INPUTS")
    if inputs:
        paths = json.loads(inputs)
        with open(paths[QUESTION_FILE], encoding="utf-8") as f:
            return f.read()

    return sys.stdin.read()


# --- 调「老旧小模型」：OpenAI 兼容 chat/completions ---------------------------
def ask_model(question: str) -> str:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        sys.stderr.write(
            "OPENAI_API_KEY 未设置。请先 `export OPENAI_API_KEY=...` 再跑。\n"
        )
        sys.exit(2)

    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("MODEL", "gpt-3.5-turbo")

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": question}],
        "temperature": 0,
    }
    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return body["choices"][0]["message"]["content"].strip()


def main() -> None:
    question = read_question()
    answer = ask_model(question)
    # 原样输出模型的回答；judge 从 stdout 第一个词判 WALK/DRIVE
    sys.stdout.write(answer)
    if not answer.endswith("\n"):
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
