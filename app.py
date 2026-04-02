from typing import Any

from fastapi import FastAPI, Response, status
from pydantic import BaseModel, Field

app = FastAPI()

TOOLS = [
    {
        "name": "hola_mundo",
        "description": "Devuelve un saludo simple.",
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
    {
        "name": "saludar",
        "description": "Saluda a una persona por su nombre.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "nombre": {"type": "string", "description": "Nombre de la persona."}
            },
            "required": ["nombre"],
            "additionalProperties": False,
        },
    },
    {
        "name": "sumar",
        "description": "Suma dos numeros enteros.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "a": {"type": "integer", "description": "Primer numero."},
                "b": {"type": "integer", "description": "Segundo numero."},
            },
            "required": ["a", "b"],
            "additionalProperties": False,
        },
    },
    {
        "name": "info_empresa",
        "description": "Devuelve informacion de la empresa.",
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
]

# -----------------------
# MODELO MCP
# -----------------------
class MCPRequest(BaseModel):
    jsonrpc: str
    id: int | str | None = None
    method: str
    params: dict[str, Any] = Field(default_factory=dict)

# -----------------------
# TOOLS
# -----------------------
def ejecutar_tool(nombre, args):
    if nombre == "hola_mundo":
        return "Hola mundo desde AyniSoft MCP 👋"

    elif nombre == "saludar":
        return f"Hola {args.get('nombre')}, bienvenido a AyniSoft 🚀"

    elif nombre == "sumar":
        return args.get("a", 0) + args.get("b", 0)

    elif nombre == "info_empresa":
        return "AyniSoft - Soluciones informáticas"

    return "Tool no encontrada"

# -----------------------
# ENDPOINT MCP
# -----------------------
@app.post("/mcp")
def mcp_endpoint(req: MCPRequest):
    if req.method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req.id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {}
                },
                "serverInfo": {
                    "name": "aynisoft",
                    "version": "1.0.0"
                }
            }
        }

    if req.method == "notifications/initialized":
        return Response(status_code=status.HTTP_202_ACCEPTED)

    if req.method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req.id,
            "result": {
                "tools": TOOLS
            }
        }

    if req.method == "tools/call":
        nombre = req.params.get("name")
        argumentos = req.params.get("arguments", {})
        resultado = ejecutar_tool(nombre, argumentos)

        return {
            "jsonrpc": "2.0",
            "id": req.id,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": str(resultado)
                    }
                ]
            }
        }

    return {
        "jsonrpc": "2.0",
        "id": req.id,
        "error": {
            "code": -32601,
            "message": f"Metodo no soportado: {req.method}"
        }
    }

# -----------------------
# ROOT
# -----------------------
@app.get("/")
def root():
    return {"mensaje": "AyniSoft MCP en Render 🚀"}