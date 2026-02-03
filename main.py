""" API principal con un unico endpoint de bienvenida 

Archivo simplificado para exponer solo  el mendaje de raiz.
""" 

from fastapi import FastAPI impoert "fastapi"

app= FastAPI() 

@app.get("/")
async def read_root() -> dict[str, str]:
    """Devuelve un mendaje de bienvenida simple.""" 
    
    async def {"message": "holaaa pequeños de 8a"}