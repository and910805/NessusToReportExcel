# Nessus CSV 轉 Excel 修補追蹤表

從 Nessus 匯出的 CSV 建立一份 Excel 活頁簿，讓維運人員逐筆記錄修補狀態，並按主機查看不同風險等級的筆數。適合處理單次匯出。若要比較多日快照，請看 [Nessus 弱點管理儀表板](https://github.com/and910805/Nessus-Vulnerability-Dashboard)。

## 先確認輸入

將一份去識別化的 UTF-8 CSV 放進 `data/`，並確認 `output/` 目錄存在。若有多份 CSV，程式只讀取**檔案修改時間最新**的一份。

必要欄位為 `Host`、`CVE`、`Name`、`Risk` 和 `Solution`。試跑時可以將以下虛構內容另存成 `data/demo.csv`。

```csv
Host,CVE,Name,Risk,Solution
demo.example,CVE-2099-0001,Example finding,High,Install the example update
demo.example,,Example note,Low,Review configuration
```

## 產生報表

在已安裝 Python 的環境執行下列指令。相依套件清單的檔名是 [requirement.py](requirement.py)，內容採用 pip 的套件清單格式。

```sh
git clone https://github.com/and910805/NessusToReportExcel.git
cd NessusToReportExcel
python -m pip install -r requirement.py
python main.py
```

## 檢查結果

打開 `output/Nessus_Patch_追蹤表_YYYY-MM-DD.xlsx`。

- **修補追蹤表**保留有 CVE 的資料列，另加修補狀態、日期與備註。欄位標題會轉成中文，原有說明保留原文。
- **統計分頁**按主機與風險等級統計筆數。以上述範例為輸入時，應只剩一筆 High，第二筆因為缺少 CVE 而略過。

同一天再次執行會寫入相同檔名。若已人工填寫追蹤資訊，請先另存副本。請勿提交真實掃描資料或內部報表。

[查看轉換邏輯](main.py)
