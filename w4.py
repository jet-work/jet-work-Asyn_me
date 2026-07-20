import asyncio
from time import ctime,time

async def order_pizza():
    print("กำลังสั่ง")
    await asyncio.sleep(3)
    print("สั่งเสร็จแล้ว")
    return "พิซซ่า"

async def clean_room():
    print("เริ่มทำ")
    await asyncio.sleep(1)
    print("ทำความสะอาดเสร็จแล้ว")

async def main():
    start = time()
    task = asyncio.create_task(order_pizza())
    print("ระหว่างสั่งพิซซ่า มาทำความสะอาดห้อง")

    await clean_room() 
   

    pizza = await task
  
    print(f"{time()-start:.2f}วิ")

if __name__ == "__main__":
    asyncio.run(main())




