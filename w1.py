import time

def download(filename):
    print(f"เริ่มดาวน์โหลด {filename}...")
    time.sleep(2)   # หยุดรอ 2 วินาที
    print(f"{filename} เสร็จแล้ว!")

download("file1.txt")
download("file2.txt")
download("file3.txt")