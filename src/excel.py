"""Excel scorecard: change the weights and the ranking recalculates."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

from scoring import percentiles


def build_workbook(df, path):
    wb = Workbook()
    top = wb.active
    top.title = "Top 25"
    data = wb.create_sheet("Areas")
    bold = Font(name="Arial", bold=True)
    plain = Font(name="Arial")

    top["A1"] = "Store location screening: Greater Manchester"
    top["A1"].font = Font(name="Arial", bold=True, size=14)
    top["A2"] = "Change the yellow weights. Scores and the list below recalculate."
    for i, (label, value) in enumerate([("Weight: people within 1 km", 0.35),
                                        ("Weight: income deprivation", 0.25),
                                        ("Weight: grocery stores within 500 m", 0.25),
                                        ("Weight: fewer competitors within 500 m", 0.15)], start=4):
        top[f"A{i}"] = label
        top[f"B{i}"] = value
        top[f"B{i}"].fill = PatternFill("solid", fgColor="FFFF00")
        top[f"B{i}"].font = Font(name="Arial", color="0000FF")
        top[f"B{i}"].number_format = "0%"
    top["A8"] = "Weights are a judgement, not estimated from sales. Sources: see the repository README."

    heads = ["LSOA code", "LSOA name", "District", "People within 1 km", "Income deprivation rate",
             "Grocery stores within 500 m", "Competitors within 500 m", "Population percentile",
             "Deprivation percentile", "Stores percentile", "Low competition percentile", "Score", "Order key"]
    data.append(heads)
    df = df.sort_values("lsoa_code").reset_index(drop=True)
    last = len(df) + 1
    pct = percentiles(df)
    for i, r in enumerate(df.itertuples(), start=2):
        data.append([r.lsoa_code, r.lsoa_name, r.district, int(r.catchment_population),
                     float(r.income_deprivation), int(r.grocery_stores), int(r.competitors),
                     *[float(x) for x in pct[i - 2]],
                     f"=100*(H{i}*'Top 25'!$B$4+I{i}*'Top 25'!$B$5+J{i}*'Top 25'!$B$6+K{i}*'Top 25'!$B$7)"
                     f"/SUM('Top 25'!$B$4:$B$7)",
                     f"=L{i}-ROW()/1000000000"])
        data[f"E{i}"].number_format = "0.0%"
        for col in "HIJK":
            data[f"{col}{i}"].number_format = "0.00"
        data[f"L{i}"].number_format = "0.0"
    data.column_dimensions["M"].hidden = True

    cols = ["Rank", "LSOA name", "District", "People within 1 km", "Income deprivation rate",
            "Grocery stores within 500 m", "Competitors within 500 m", "Score"]
    for c, name in enumerate(cols, start=1):
        top.cell(9, c, name)
    for n in range(1, 26):
        row = 9 + n
        top.cell(row, 1, n)
        match = f"MATCH(LARGE(Areas!$M$2:$M${last},$A{row}),Areas!$M$2:$M${last},0)"
        for c, src in zip(range(2, 9), "BCDEFGL"):
            top.cell(row, c, f"=INDEX(Areas!${src}$2:${src}${last},{match})")
        top.cell(row, 5).number_format = "0.0%"
        top.cell(row, 8).number_format = "0.0"

    for ws in (top, data):
        for row in ws.iter_rows():
            for cell in row:
                if cell.font.name != "Arial":
                    cell.font = plain
    for cell in list(data[1]) + list(top[9]):
        cell.font = bold
    for ws, widths in ((top, [40, 22, 16, 20, 24, 28, 26, 8]), (data, [13, 22, 16, 20, 24, 28, 26, 22, 24, 18, 28, 8])):
        for letter, width in zip("ABCDEFGHIJKL", widths):
            ws.column_dimensions[letter].width = width
    data.freeze_panes = "A2"
    wb.save(path)
