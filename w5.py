import asyncio
from time import ctime,time

async def call_api(response_time):
    print(f"กำลังเรียกAPI จะตอบใน{response_time}วิ")
    await asyncio.sleep(response_time)
    print(f"API ตอบแล้ว")
    return "ข้อมูล API"

async def main():
    print("ทดสอบการรันที่ผ่าน")
    try:    
        result = await asyncio.wait_for(call_api(1), timeout=2)
        print(f"ได้ผลลัพธ์{result}")
    except asyncio. TimeoutError:
        print("ใช้เวลานานเกินไป")
    
    print("-----------------------------------------------")

    print("ทดสอบการรันที่ไม่ผ่าน") 
    try:    
        result = await asyncio.wait_for(call_api(3), timeout=2)
        print(f"ได้ผลลัพธ์{result}")
    except asyncio. TimeoutError:
        print("ใช้เวลานานเกินไป")    

asyncio.run(main())        