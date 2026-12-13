import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 1. โหลดข้อมูลฟีเจอร์ที่สกัดจาก SQL
df = pd.read_csv("customer_features.csv").dropna()

# 2. เลือก 4 ตัวแปรพฤติกรรมที่จะให้โมเดลใช้พิจารณาจัดกลุ่ม
features = [
    "avg_kwh_per_reading",
    "peak_to_offpeak_ratio",
    "midnight_share",
    "weekend_surge_ratio"
]

# 3. ปรับสเกลข้อมูล (Standardization) ให้ทุกตัวแปรมีน้ำหนักเท่ากัน
# ป้องกันไม่ให้ตัวเลขใหญ่ไปกลบตัวเลขสัดส่วนที่มีค่าน้อยกว่า 1
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[features])

# 4. รันโมเดล K-Means เพื่อแบ่งลูกค้าออกเป็น 4 กลุ่ม (Cluster 0, 1, 2, 3)
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)

# 5. สรุปจำนวนบ้านและค่าเฉลี่ยพฤติกรรมของแต่ละกลุ่มเพื่อนำไปวิเคราะห์
summary = df.groupby("cluster")[features].mean().round(3)
summary["meter_count"] = df.groupby("cluster")["meter_id"].count()

print("\n=== ตารางสรุปพฤติกรรมแต่ละกลุ่ม (Cluster Profile) ===")
print(summary)

# 6. บันทึกไฟล์ผลลัพธ์เพื่อนำไปสร้าง Dashboard ใน Power BI
df.to_csv("segmented_customers.csv", index=False)
print("\nบันทึกไฟล์ segmented_customers.csv สำเร็จเรียบร้อย!")