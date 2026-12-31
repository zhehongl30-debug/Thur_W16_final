"""產生靜態示範網站：用假的 AI 真的執行一次 service，把結果寫成網頁。"""
import html
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import ai_client  # noqa: E402
import service  # noqa: E402
from config import TONES  # noqa: E402

SAMPLE = ("我從小就喜歡動手解決問題，高中的時候參加資訊社，然後跟同學一起做了社團的報名網站，"
          "做完之後我覺得很有成就感，所以我想要讀資訊相關的科系，學更多軟體開發的東西。")


def main():
    e = html.escape
    rows = []
    for title, text in [("成功", SAMPLE), ("空白", ""), ("太短", "我喜歡寫程式。")]:
        result = service.polish(text, TONES[0], ai_client.make_fake_ask())
        items = "".join(f"<li>{e(s)}</li>" for s in result["suggestions"])
        rows.append(
            f"<h2>示範：{e(title)}</h2><p><b>原文：</b>{e(text) or '（空白）'}</p>"
            f"<p><b>系統訊息：</b>{e(result['message'])}</p>"
            f"<p style='white-space:pre-line'>{e(result['rewritten'])}</p><ol>{items}</ol>")
    version = e(os.environ.get("GITHUB_SHA", "local")[:7])
    page = (
        "<!doctype html><html lang='zh-Hant'><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width'>"
        "<title>AI 自傳修飾小幫手</title>"
        "<body style='max-width:720px;margin:2rem auto;padding:0 1rem;"
        "font-family:sans-serif;line-height:1.7'>"
        "<h1>AI 自傳修飾小幫手</h1>"
        "<p>這是靜態示範頁，改寫內容來自假的 AI。</p>"
        f"<p>可選語氣：{e('、'.join(TONES))}</p>{''.join(rows)}"
        f"<hr><p>目前版本：{version}</p></body></html>")
    out = ROOT / "_site"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    print("已產生 _site/index.html")


if __name__ == "__main__":
    main()