from ai_client import make_fake_ask
from service import polish


def test_polish_success_message_includes_reminder():
    fake_reply = (
        "改寫：" + ("我" * 50) + "\n"
        "建議：補充具體成果。\n"
        "建議：分段更清楚。\n"
        "建議：呼應申請動機。"
    )
    text = "我" * 50
    result = polish(text, "熱情", make_fake_ask(fake_reply))

    assert result["ok"] is True
    assert "送出前請再自己讀一遍。" in result["message"]
    assert len(result["suggestions"]) == 3


def test_polish_ai_failure():
    text = "我" * 50
    result = polish(text, "正式", make_fake_ask(None))

    assert result["ok"] is False
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"