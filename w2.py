import asyncio
from time import ctime, time

async def download(filename):
    print(f"{ctime()} เริ่มดาวน์โหลด {filename}...")
    await asyncio.sleep(2)   # เปลี่ยนจาก sleep เป็น asyncio.sleep
    print(f"{ctime()} {filename} เสร็จแล้ว!")

async def main():
    start = time()
    await asyncio.gather(        # รันทั้ง 3 พร้อมกัน!
        download("file1.txt"),
        download("file2.txt"),
        download("file3.txt")
    )
    end = time()
    print(f"\nใช้เวลาทั้งหมด: {end - start:.2f} วินาที")
if __name__ == "__main__":
    asyncio.run(main())