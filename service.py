"""應用邏輯：檢查輸入、計算字數、整理 AI 的回覆、決定要顯示的訊息。

AI 由外面用 ask_fn 傳進來，所以這裡不知道用的是真的還是假的 AI。
"""
from config import LONG_RATIO, MAX_CHARS, MAX_SUGGESTIONS, MIN_CHARS, TONES

REWRITE_MARK = "改寫："
SUGGESTION_MARK = "建議："


def _result(ok, message, rewritten="", suggestions=None):
    return {"ok": ok, "message": message,
            "rewritten": rewritten, "suggestions": suggestions or []}


def count_chars(text):
    """計算字數，不算空白和換行。"""
    return len("".join(text.split()))


def parse_reply(reply):
    """把 AI 的回覆拆成（改寫結果, 建議清單）；格式不對時回傳 None。"""
    if REWRITE_MARK not in reply:
        return None
    body = reply.split(REWRITE_MARK, 1)[1]
    rewritten_lines, suggestions = [], []
    for line in body.splitlines():
        line = line.strip()
        if line.startswith(SUGGESTION_MARK):
            content = line[len(SUGGESTION_MARK):].strip()
            if content:
                suggestions.append(content)
        elif not suggestions:           # 第一條建議出現之前，都是改寫的全文
            rewritten_lines.append(line)
    rewritten = "\n".join(rewritten_lines).strip()
    if not rewritten:                   # 有「改寫：」但後面沒有內容，也算格式不正確
        return None
    return rewritten, suggestions[:MAX_SUGGESTIONS]


def polish(text, tone, ask_fn):
    """改寫自傳。"""
    original_count = count_chars(text or "")
    if original_count == 0:
        return _result(False, "請先貼上自傳內容。")
    if original_count < MIN_CHARS:
        return _result(False, f"內容太短，請至少寫 {MIN_CHARS} 字。")
    if original_count > MAX_CHARS:
        return _result(False, f"內容太長，請在 {MAX_CHARS} 字以內。")
    if tone not in TONES:
        return _result(False, "請選擇語氣。")

    reply = ask_fn(text, tone)
    if not reply:
        return _result(False, "AI 暫時無法回應，請稍後再試。")
    parsed = parse_reply(reply)
    if parsed is None:
        return _result(False, "AI 回覆格式不正確，請再試一次。")

    rewritten, suggestions = parsed
    new_count = count_chars(rewritten)
    message = f"改寫完成，共 {new_count} 字。"
    if new_count > original_count * LONG_RATIO:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"
    return _result(True, message, rewritten, suggestions)s
