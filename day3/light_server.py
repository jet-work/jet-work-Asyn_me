"""
Mock Light Bulb API Server
วิธีรัน:
    pip install fastapi uvicorn --break-system-packages
    uvicorn light_server:app --reload --port 8000

ทดสอบ: เปิดเบราว์เซอร์ไปที่ http://127.0.0.1:8000/docs
"""

import asyncio
import random
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Mock Light Bulb API")

# สถานะหลอดไฟ 5 หลอด เก็บไว้ใน memory
bulbs = {
    i: {"id": i, "name": f"หลอดไฟห้อง {i}", "state": "off"}
    for i in range(1, 6)
}

@app.get("/bulbs")
async def list_bulbs():
    return list(bulbs.values())

@app.get("/bulbs/{bulb_id}")
async def get_bulb(bulb_id: int):
    if bulb_id not in bulbs:
        raise HTTPException(status_code=404, detail="ไม่พบหลอดไฟนี้")
    return bulbs[bulb_id]

@app.post("/bulbs/{bulb_id}/on")
async def turn_on(bulb_id: int):
    if bulb_id not in bulbs:
        raise HTTPException(status_code=404, detail="ไม่พบหลอดไฟนี้")
    await asyncio.sleep(random.uniform(0.5, 2))  # จำลองความหน่วงของอุปกรณ์จริง
    bulbs[bulb_id]["state"] = "on"
    return bulbs[bulb_id]

@app.post("/bulbs/{bulb_id}/off")
async def turn_off(bulb_id: int):
    if bulb_id not in bulbs:
        raise HTTPException(status_code=404, detail="ไม่พบหลอดไฟนี้")
    await asyncio.sleep(random.uniform(0.5, 2))
    bulbs[bulb_id]["state"] = "off"
    return bulbs[bulb_id]