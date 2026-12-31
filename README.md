# AI 自傳修飾小幫手

貼上自傳或申請動機，選擇語氣，AI 會改寫成更通順的版本並給 3 條修改建議。

## 執行方式

1. 安裝套件：`python -m pip install -r requirements.txt`
2. 在專案資料夾新增 `.env`，內容為 `GROQ_API_KEY=你的金鑰`（不可以 commit）
3. 啟動：`python main.py`；沒有金鑰時用 `python main.py --fake`
