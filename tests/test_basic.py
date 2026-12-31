import ai_client
import service


def test_blank_text_is_rejected():
    result = service.polish("   ", "正式", ai_client.make_fake_ask())
    assert result["ok"] is False
    assert result["message"] == "請先貼上自傳內容。"
