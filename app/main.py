from fastapi import FastAPI
from app.drone import drone
import asyncio

app = FastAPI(title="SkyBot")


@app.get("/")
def root():
    return {"message": "SkyBot is running 🚁"}


@app.get("/connect")
async def connect():
    asyncio.create_task(
        drone.connect(system_address="udpin://0.0.0.0:14540")
    )
    return {"status": "Connecting..."}