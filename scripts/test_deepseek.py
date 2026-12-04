"""验证 DeepSeek API key 是否可用 —— 最小调用测试

用法（在项目根目录，用 venv 的 python）：
    .venv\\Scripts\\python.exe scripts\\test_deepseek.py

零依赖，只用标准库，不引入 requests。
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path


def load_env(path: Path) -> dict:
    """极简 .env 解析：读 KEY=VALUE 行，跳过注释和空行。"""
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


env = load_env(Path(__file__).resolve().parent.parent / ".env")
api_key = env.get("DEEPSEEK_API_KEY", "").strip()

if not api_key or api_key.startswith("sk-xxx"):
    print("❌ 未检测到有效 key，请先编辑 .env 填入真实 DEEPSEEK_API_KEY")
    sys.exit(1)

# 最小请求：只问一句，max_tokens=20，成本近乎 0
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
