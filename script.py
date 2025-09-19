import requests 
import json
import pandas as pd

HEADERS = {
    "Content-Type": "application/json",
    "X-VTEX-API-AppKey": "Insira a app key",
    "X-VTEX-API-AppToken": "Insira o token"
}

API_URL = "https://americanas.vtexcommercestable.com.br/api/catalog_system/pub/products/search?fq=alternateIds_RefId:sap_"
PATH_EXCEL = "./production.xlsx"
EXPORT = {}

print("starting script")

try:
    planilha = pd.read_excel(PATH_EXCEL)
    with open(f"./result.json", "r") as arquivo:
        result_export = json.load(arquivo)
    EXPORT = result_export

except Exception as e:
    print("error in read sheets proccess")

try: 
    contador = 0
    sap_list = planilha.to_dict(orient="records")

    for sap in sap_list:
        result = {}
        response = requests.get(f"{API_URL}{sap['ID SAP']}", headers=HEADERS).json()
        result = {
            "product_id": response[0]["productId"] if len(response) > 0 else "Not found",
            "sku_front": response[0]["items"][0]["itemId"] if len(response) > 0 else "Not found"
        }
        EXPORT[sap["ID SAP"]] = result
        with open("./result.json", "w") as arquivo:
            json.dump(EXPORT, arquivo, indent=4)
        
        contador += 1
        print(contador, sap["ID SAP"], result)

except Exception as e:
    print(f"error: {e}")    
