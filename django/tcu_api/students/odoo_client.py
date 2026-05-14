import requests
import json

ODOO_URL = "http://localhost:8069/jsonrpc"
DB = "odoo_tcu"
USERNAME = "admin"
PASSWORD = "admin"

def authenticate():
    payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "service": "common",
            "method": "authenticate",
            "args": [DB, USERNAME, PASSWORD, {}]
        },
        "id": 1
    }

    response = requests.post(ODOO_URL, json=payload)
    return response.json()["result"]
   
   
    
def get_student_by_identification(identification):
    uid = authenticate()

    payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "service": "object",
            "method": "execute_kw",
            "args": [
                DB,
                uid,
                PASSWORD,
                "tcu.solicitud",
                "search_read",
                [[["identificacion_estudiante", "=", identification]]],
                {
                    "fields": [
                        "id",
                        "nombre_estudiante",
                        "telefono_estudiante",
                        "carnet_estudiante",
                        "correo_estudiante",
                        "identificacion_estudiante"
                    ],
                    "limit": 1
                }
            ]
        },
        "id": 2
    }

    response = requests.post(ODOO_URL, json=payload)
    data = response.json()

    if "error" in data:
        raise Exception(data["error"])

    result = data.get("result", [])
    return result[0] if result else None
    
def get_periodos():
    uid = authenticate()

    payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "service": "object",
            "method": "execute_kw",
            "args": [
                DB,
                uid,
                PASSWORD,
                "tcu.periodo",
                "search_read",
                [[]],
                {
                    "fields": [
                        "id",
                        "name",
                        "year"
                    ]
                }
            ]
        },
        "id": 3
    }

    response = requests.post(ODOO_URL, json=payload)
    data = response.json()

    if "error" in data:
        raise Exception(data["error"])

    return data.get("result", [])
    
def update_solicitud_odoo(solicitud_id, values):
    uid = authenticate()

    payload = {
        "jsonrpc": "2.0",
        "method": "call",
        "params": {
            "service": "object",
            "method": "execute_kw",
            "args": [
                DB,
                uid,
                PASSWORD,
                "tcu.solicitud",
                "write",
                [[solicitud_id], values]
            ]
        },
        "id": 10
    }

    requests.post(ODOO_URL, json=payload)
    print("ODOO RESPONSE:")
    print(response.json())

    return response.json()