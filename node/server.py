from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import uvicorn
import sys

app = FastAPI()
store: Dict[str, str] = {}

class Item(BaseModel):
    key: str
    value: str

@app.put("/put")
def put_item(item: Item):
    store[item.key] = item.value

    return {
        "status": "OK",
        "key": item.key
    }

@app.get("/get")
def get_item(key: str):
    if key not in store:
        raise HTTPException(status_code=404, detail="Key not found")

    return {
        "key": key,
        "value": store[key]
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "keys_stored": len(store)
    }

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    uvicorn.run(app, port=port)