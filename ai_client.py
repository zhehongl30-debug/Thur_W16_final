"""AI 呼叫：讀取 API key、組出指令、呼叫 Groq；另外提供假的 AI。

真的 AI 和假的 AI 都是 ask(text, tone) 函式，成功回傳一段文字，失敗回傳 None，
所以可以互換。這裡不檢查輸入、不解析回覆、不處理畫面。
"""
import os

from config import MAX_SUGGESTIONS, MODEL

DEMO_REPLY = """改寫：我從小喜歡動手解決問題，高中時加入資訊社，和同學一起完成了社團的報名網站。
這段經驗讓我學會分工與溝通，也確定了自己想學習軟體開發的方向。
建議：補充報名網站實際有多少人使用。
建議：說明你在團隊中負責哪一部分。
建議：最後加上對這個科系的具體期待。"""


def build_prompt(tone):
    """組出給 AI 的指令。"""
    rules = [
        f"你是自傳修飾助手。請把使用者的自傳改寫得更通順，語氣要{tone}。",
        "使用繁體中文，不要使用 Markdown 符號。",
        "不要捏造原文沒有的經歷。",
        "先寫「改寫：」，後面接改寫後的全文，可以分段。",
        f"全文寫完後，寫 {MAX_SUGGESTIONS} 條修改建議，每條自成一行，並以「建議：」開頭。",
    ]
    return "\n".join(rules)


def make_groq_ask():
    """真的 AI。key 從 .env 或環境變數讀取，不可以寫在程式裡。"""
    def ask(text, tone):
        try:
            # 寫在函式裡：跑測試時就不需要安裝 groq
            from dotenv import load_dotenv
            from groq import Groq

            load_dotenv()
            client = Groq(api_key=os.environ["GROQ_API_KEY"])
            response = client.chat.completions.create(
                model=MODEL,
                reasoning_effort="low",
                messages=[
                    {"role": "system", "content": build_prompt(tone)},
                    {"role": "user", "content": text},
                ],
            )
            return response.choices[0].message.content
        except Exception as error:
            print("AI 呼叫失敗：", type(error).__name__)
            return None
    return ask


def make_fake_ask(reply=DEMO_REPLY):
    """假的 AI：永遠回傳固定的 reply；傳入 None 可以模擬呼叫失敗。"""
    def ask(text, tone):
        return reply
    return ask


# 任務三：禁止捏造經歷