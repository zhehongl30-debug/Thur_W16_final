from ai_client import DEMO_REPLY, build_prompt, make_fake_ask
from service import parse_reply


def test_build_prompt_disallow_fabricating():
    """測試任務三：Prompt 必須包含禁止捏造經歷的規則。"""
    prompt = build_prompt("謙虛")
    assert "不要捏造原文沒有的經歷" in prompt
    assert "謙虛" in prompt


def test_fake_ai_and_parse_reply():
    """測試任務六：使用假的 AI，並確認回覆能正確解析。"""
    fake_ask = make_fake_ask(DEMO_REPLY)
    reply = fake_ask("這是一段自傳測試文字", "謙虛")
    assert reply == DEMO_REPLY

    parsed = parse_reply(reply)
    assert parsed is not None
