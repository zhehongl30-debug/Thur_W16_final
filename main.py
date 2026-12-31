"""啟動程式：決定用真的還是假的 AI，再交給介面。

python main.py          使用 Groq（需要 .env）
python main.py --fake   使用假的 AI（不需要 key）
"""
import sys

import ai_client
import ui

if __name__ == "__main__":
    if "--fake" in sys.argv:
        ask_fn = ai_client.make_fake_ask()
    else:
        ask_fn = ai_client.make_groq_ask()
    ui.build_app(ask_fn).launch()
