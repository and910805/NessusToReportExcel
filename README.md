

# NessusToReportExcel：自動化弱點報告生成工具

## 📖 簡介

**NessusToReport** 是一款面向資安工程師的自動化工具，用於將 **Nessus 弱點掃描結果（CSV 檔）轉換為 Excel 報告**。
它能協助快速整理、分析掃描結果，輸出可追蹤的修補清單，提升日常弱點管理與稽核效率。

---

## ✨ 功能特色

* **自動化報告生成**
  將 Nessus 匯出的 CSV 報告轉換為更直觀的 Excel 格式。

* **雙視角輸出**

  * **依漏洞排序**：以 CVE / Plugin 為單位，列出受影響主機及修補建議。
  * **依主機排序**：以 IP / Hostname 為單位，整理該設備的所有弱點。

* **中文化支援**
  自動將 Nessus 報告的技術細節翻譯成中文，便於內部報告、稽核使用。

* **修補追蹤友善**
  Excel 報表內建「修補狀態、日期、備註」等欄位，方便 IT / 資安團隊追蹤處理進度。

---

## ⚙ 安裝方法

建議環境：**Windows + Python 3.8+**

1. 下載專案：

   ```bash
   git clone https://github.com/your-repo/NessusToReportExcel.git
   cd NessusToReportExcel
   ```

2. 安裝依賴：

   ```bash
   pip install -r requirements.txt
   ```

---

## ▶ 使用方法

1. 將 Nessus 匯出的 **CSV 報告** 放到 `./data` 資料夾。
2. 執行程式：

   ```bash
   python main.py
   ```
3. 自動生成的 Excel 報告將輸出至 `./output` 目錄。

---

## ⚠ 注意事項

* 僅支援 Nessus 匯出的 **CSV 格式**。
* 執行前可依需求修改 `config.py` 內的參數。
* 若出現 `ModuleNotFoundError`，請確認已安裝必要套件（如 `openpyxl`、`pandas`）。

---

## 🙏 致謝

感謝 **Nessus** 提供強大的弱點掃描能力，也感謝每位使用此工具的安全工程師，
讓漏洞修補更高效。祝各位稽核順利，漏洞修補 0 遺漏 

---

