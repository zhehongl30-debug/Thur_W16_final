"""設定：只放固定的清單與數字，不放任何邏輯。"""

TONES = ["正式", "親切", "簡潔", "熱情", "謙虛", "自信"]

MIN_CHARS = 50          # 原文最少字數
MAX_CHARS = 800         # 原文最多字數
MAX_SUGGESTIONS = 3     # 建議最多幾條
LONG_RATIO = 1.5        # 改寫後超過原文幾倍要提醒

MODEL = "openai/gpt-oss-20b"
