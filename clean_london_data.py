import pandas as pd

# 1. อ่านไฟล์ block_0.csv จากโฟลเดอร์ halfhourly_dataset
input_path = "halfhourly_dataset/block_0.csv"
df = pd.read_csv(input_path)

# 2. เปลี่ยนชื่อคอลัมน์ให้ตรงกับตารางใน pgAdmin 4
df = df.rename(columns={
    "LCLid": "meter_id",
    "tstp": "timestamp",
    "energy(kWh/hh)": "kwh"
})

# 3. แปลงค่าไฟเป็นตัวเลข (คำว่า 'Null' จะถูกเปลี่ยนเป็นค่าว่าง) แล้วลบทิ้ง
df["kwh"] = pd.to_numeric(df["kwh"], errors="coerce")
df = df.dropna(subset=["kwh"])

# 4. ตัดเศษทศนิยมวินาทีส่วนเกินออก (เช่น .0000000) ให้เหลือรูปแบบ YYYY-MM-DD HH:MM:SS
df["timestamp"] = df["timestamp"].astype(str).str.slice(0, 19)

# 5. บันทึกเป็นไฟล์สะอาดพร้อมใช้งานในโฟลเดอร์หลัก
df.to_csv("smart_meter_data.csv", index=False)

print(f"เตรียมไฟล์สำเร็จ! ได้ข้อมูลสะอาดทั้งหมด {len(df):,} แถว จาก {df['meter_id'].nunique()} บ้าน")