import asyncio
from time import ctime,time

async def call_api(response_time):
    print(f"กำลังเรียกAPI จะตอบใน{response_time}วิ")
    await asyncio.sleep(response_time)
    print(f"API ตอบแล้ว")
    return "ข้อมูล API"


    