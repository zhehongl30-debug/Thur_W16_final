"""成員 1：原文字數的邊界。"""
import pytest

import ai_client
import service


@pytest.mark.parametrize("length, expected_ok", [
    (49, False),
    (50, True),
    (800, True),
    (801, False),
])
def test_length_limits(length, expected_ok):
    result = service.polish("字" * length, "正式", ai_client.make_fake_ask())
    assert result["ok"] is expected_ok