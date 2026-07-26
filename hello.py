import pandas as pd
from openpyxl import Workbook

print("Hello Mac!")
print(f"pandas: {pd.__version__}")

wb = Workbook()
wb.save("test.xlsx")

print("Excel作成成功")
