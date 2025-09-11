import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
from pathlib import Path
import datetime

def nessus_to_patch_excel(data_dir="./data", output_dir="./output"):
    # 找最新的 CSV
    data_path = Path(data_dir)
    csv_files = list(data_path.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"⚠️ 在 {data_dir} 找不到任何 CSV")

    latest_csv = max(csv_files, key=lambda f: f.stat().st_mtime)
    print(f"📂 使用最新的 CSV: {latest_csv.name}")

    # 今天日期
    today = datetime.date.today().strftime("%Y-%m-%d")
    output_excel = Path(output_dir) / f"Nessus_Patch_追蹤表_{today}.xlsx"

    # 讀 Nessus 中文 CSV
    df = pd.read_csv(latest_csv, encoding="utf-8-sig", low_memory=False)
    df = df[["Host", "CVE", "Name", "Risk", "Solution"]]
    df = df.dropna(subset=["CVE"])

    # 中文化欄位
    df.rename(columns={
        "Host": "主機名稱 / IP",
        "CVE": "CVE 編號",
        "Name": "漏洞名稱",
        "Risk": "風險等級",
        "Solution": "修補建議"
    }, inplace=True)

    # 增加追蹤欄位
    df["修補狀態"] = "⏳ 待修補"
    df["修補日期"] = ""
    df["備註"] = ""

    # 匯出
    with pd.ExcelWriter(output_excel, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="修補追蹤表")

        # 建立統計表
        stats = df.groupby(["主機名稱 / IP", "風險等級"]).size().unstack(fill_value=0)
        stats["漏洞總數"] = stats.sum(axis=1)
        stats.reset_index(inplace=True)
        stats.to_excel(writer, index=False, sheet_name="統計分頁")

    # ===== 美化 =====
    wb = load_workbook(output_excel)

    # 美化修補追蹤表
    ws = wb["修補追蹤表"]

    # 標題列樣式
    header_fill = PatternFill("solid", fgColor="BDD7EE")
    header_font = Font(name="微軟正黑體", bold=True, size=12)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    # 風險顏色
    risk_colors = {
        "Critical": "FF0000",
        "High": "FFC000",
        "Medium": "FFFF00",
        "Low": "92D050",
        "None": "BFBFBF"
    }
    risk_col = None
    for i, col in enumerate(ws[1], 1):
        if col.value == "風險等級":
            risk_col = i
            break
    if risk_col:
        for row in ws.iter_rows(min_row=2, min_col=risk_col, max_col=risk_col):
            for cell in row:
                color = risk_colors.get(str(cell.value).strip(), None)
                if color:
                    cell.fill = PatternFill("solid", fgColor=color)

    # 自動欄寬
    for col in ws.columns:
        max_length = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = max_length + 2

    # 套用表格樣式 (Excel Table)
    tab = Table(displayName="PatchTable", ref=ws.dimensions)
    style = TableStyleInfo(name="TableStyleMedium9", showRowStripes=True, showColumnStripes=False)
    tab.tableStyleInfo = style
    ws.add_table(tab)

    # 美化統計分頁
    ws2 = wb["統計分頁"]
    for cell in ws2[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    wb.save(output_excel)
    print(f"✅ 已輸出: {output_excel}")


# ==== 執行 ====
if __name__ == "__main__":
    nessus_to_patch_excel("./data", "./output")
