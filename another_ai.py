from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import JSONResponse
import requests

app = FastAPI()

imkon_url = "https://api.imkonai.uz/v1/chat/completions"

@app.get("/chat")
def chat(savol: str = Query(..., min_length=1, description="Savol")):
    savol = savol.strip()
    if not savol:
        raise HTTPException(
            status_code=400,
            detail="❗️ Iltimos, ?savol= parametrini yuboring"
        )

    data = {
        "chat": savol,
        "model": "imkonai",
        "temperature": 0.7,
        "max_tokens": 500
    }

    try:
        r = requests.post(imkon_url, json=data, headers={
            "Content-Type": "application/json"
        }, timeout=10)

        if r.status_code != 200:
            raise HTTPException(status_code=r.status_code, detail="API bilan aloqa bo‘lmadi")

        return JSONResponse(content=r.json(), status_code=200)

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Xatolik: {str(e)}")
