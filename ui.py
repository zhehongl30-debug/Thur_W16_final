"""介面：只負責 Gradio 畫面，檢查規則都交給 service。"""
import gradio as gr

import service
from config import TONES


def build_app(ask_fn):
    def on_click(text, tone):
        result = service.polish(text, tone, ask_fn)
        suggestions = "\n".join(
            f"{i}. {s}" for i, s in enumerate(result["suggestions"], start=1))
        return result["message"], result["rewritten"], suggestions

    with gr.Blocks(title="AI 自傳修飾小幫手") as app:
        gr.Markdown("使用說明：貼上 50–800 字的自傳，選擇語氣，再按「開始改寫」。")
        gr.Markdown("# AI 自傳修飾小幫手")
        text = gr.Textbox(label="原文", lines=8)
        tone = gr.Dropdown(choices=TONES, value=TONES[0], label="語氣")
        button = gr.Button("開始改寫")
        message = gr.Textbox(label="訊息")
        rewritten = gr.Textbox(label="改寫結果", lines=8)
        suggestions = gr.Textbox(label="建議", lines=3)
        button.click(on_click, inputs=[text, tone],
                     outputs=[message, rewritten, suggestions])
    return app
