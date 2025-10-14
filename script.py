import requests 
import json
import pandas as pd
from time import sleep
from os import getenv

HEADERS = {
    "Content-Type": "application/json",
    "X-VTEX-API-AppKey": getenv("VTEX_APP_KEY"),
    "X-VTEX-API-AppToken": getenv("VTEX_API_TOKEN")
}

# API_URL = "https://americanas.vtexcommercestable.com.br/api/catalog_system/pub/products/search?fq=alternateIds_RefId:sap_"
API_URL_GET_SKU = "https://americanas.vtexcommercestable.com.br/api/catalog_system/pvt/sku/stockkeepingunitidbyrefid/sap_"
API_URL_GET_PRODUCT = "https://americanas.vtexcommercestable.com.br/api/catalog_system/pvt/sku/stockkeepingunitbyid/"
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
    print(e)

try: 
    contador = 0
    sap_list = planilha.to_dict(orient="records")

    for sap in sap_list:
        result = {}
        response = requests.get(f"{API_URL_GET_SKU}{sap['ID SAP']}", headers=HEADERS).json()
        if (response == "SKU not found"):
            result = {
                "product_id": "Not found",
                "sku_front": "Not found"
            }
        else:
            responseProduct = requests.get(f"{API_URL_GET_PRODUCT}{response}", headers=HEADERS).json()
            result = {
                "product_id": responseProduct["ProductId"],
                "sku_front": responseProduct["Id"]
            }
        sleep(1);
        EXPORT[sap["ID SAP"]] = result
        with open("./result.json", "w") as arquivo:
            json.dump(EXPORT, arquivo, indent=4)
        
        contador += 1
        print(contador, sap["ID SAP"], result)

except Exception as e:
    print(f"error: {e}")    
