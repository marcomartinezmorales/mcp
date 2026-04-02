from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# -----------------------
# MODELO MCP
# -----------------------
class MCPRequest(BaseModel):
    jsonrpc: str
    id: int
    method: str
    params: dict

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

# -----------------------
# ROOT
# -----------------------
@app.get("/")
def root():
    return {"mensaje": "AyniSoft MCP en Render 🚀"}