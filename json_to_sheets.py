import pandas as pd
import json

print("Iniciando execução")

result = {}

with open(f"./result.json", "r") as arquivo:
    result = json.load(arquivo)

try:
    dataFrame = pd.DataFrame([{
        "sap_pesquisado": key,
        "product_id": value["product_id"],
        "sku_front": value["sku_front"],
    } for key, value in result.items()])
    dataFrame.to_excel(f"sheet_result.xlsx", index=False)

except Exception as e:
    print(f"error: {e}")