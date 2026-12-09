"""读取根目录 .env，通过一次请求检查 DeepSeek API 连接。

用法（在项目根目录，用 venv 的 python）：
    .venv\\Scripts\\python.exe scripts\\maintenance\\test_deepseek.py
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path


def load_env(path: Path) -> dict:
    """读取 .env 的 KEY=VALUE 行，忽略注释和空行。"""
    env = {}
    if not path.exists():
        return env
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip()
    return env


def main():
    env = load_env(Path(__file__).resolve().parents[2] / ".env")
    api_key = env.get("DEEPSEEK_API_KEY", "").strip()

    if not api_key or api_key.startswith("sk-xxx"):
        print("❌ 未检测到有效 key，请先编辑 .env 填入真实 DEEPSEEK_API_KEY")
        sys.exit(1)

    url = "https://api.deepseek.com/chat/completions"
    payload = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": "用一句话回答：1+1 等于几？"}],
        "max_tokens": 20,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        reply = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})
        print("✅ API 调用成功！")
        print("模型回复：", reply)
        print("token 用量：", usage)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"❌ HTTP {e.code} 错误：{body}")
    except Exception as e:
        print(f"❌ 请求失败：{e}")


if __name__ == "__main__":
    main()
