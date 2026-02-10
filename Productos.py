import requests
import json

url = "http://localhost:8069/jsonrpc"
db = "Modelo-test"
username = "15234853@modelo.edu.mx"
password = "Richivalens#27"

headers = {"Content-Type": "application/json"}


def json_rpc(method, params):
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }
    response = requests.post(url, headers=headers, data=json.dumps(payload))
    response.raise_for_status()
    return response.json()["result"]


# 1️ AUTENTICACIÓN
uid = json_rpc("call", {
    "service": "common",
    "method": "login",
    "args": [db, username, password]
})

print("UID autenticado:", uid)

if not uid:
    raise Exception("Error de autenticación")


# 2️ CREAR 30 PRODUCTOS
product_ids = []

for i in range(1, 31):
    product_data = {
        "name": f"Producto Código {i:02d}",
        "default_code": f"PROD-{i:03d}",
        "list_price": 100 + i * 10,
        "standard_price": 70 + i * 5,
        "type": "consu",  # producto consumible
        "sale_ok": True,
        "purchase_ok": True
    }

    product_id = json_rpc("call", {
        "service": "object",
        "method": "execute_kw",
        "args": [
            db,
            uid,
            password,
            "product.product",
            "create",
            [product_data]
        ]
    })

    product_ids.append(product_id)
    print(f"Producto creado: ID {product_id}")


# 3️ VERIFICAR (leer los productos creados)
products = json_rpc("call", {
    "service": "object",
    "method": "execute_kw",
    "args": [
        db,
        uid,
        password,
        "product.product",
        "read",
        [product_ids],
        {"fields": ["name", "default_code", "list_price"]}
    ]
})

print("\n Productos creados correctamente:")
for p in products:
    print(p)
