import requests
import pandas as pd
import sqlite3

# --- ใส่ข้อมูล ---
API_KEY = "YOUR_API_KEY_HERE"
PLATFORM = "steam"
MATCH_ID = "YOUR_MATCH_ID_HERE"

def get_match_details_and_transform():
    url = f"https://api.pubg.com/shards/{PLATFORM}/matches/{MATCH_ID}"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/vnd.api+json"
    }

    print(f"กำลังโหลดข้อมูลรายละเอียดแมตช์: {MATCH_ID}...")
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        
        # ข้อมูลสถิติผู้เล่นจะซ่อนอยู่ใน key ที่ชื่อว่า 'included' และมี type เป็น 'participant'
        participants = [item for item in data['included'] if item['type'] == 'participant']
        
        # สกัดเอาเฉพาะสถิติที่สำคัญ (Stats) ออกมาเก็บใน List
        player_stats = []
        for p in participants:
            stats = p['attributes']['stats']
            player_stats.append({
                "Player_Name": stats.get("name"),
                "Kills": stats.get("kills"),
                "Damage": stats.get("damageDealt"),
                "Headshots": stats.get("headshotKills"),
                "Time_Survived(s)": stats.get("timeSurvived")
            })

        # --- ส่วนของ TRANSFORM ---
        # แปลงข้อมูล List of Dictionaries ให้เป็น Pandas DataFrame (ตาราง)
        df = pd.DataFrame(player_stats)
        
        # จัดเรียงลำดับตาม Kills และ Damage
        df_sorted = df.sort_values(by=['Kills', 'Damage'], ascending=[False, False]).reset_index(drop=True)
        
        print("\nแปลงข้อมูลสำเร็จ นี่คือ Top 10 ผู้เล่นในแมตช์นี้:")
        print(df_sorted.head(10).to_string())


        # บันทึกเป็นไฟล์ CSV
        csv_filename = "pubg_match_stats.csv"
        df_sorted.to_csv(csv_filename, index=False, encoding='utf-8')
        print(f"บันทึกข้อมูลลงไฟล์ {csv_filename} สำเร็จ")

        # บันทึกลงฐานข้อมูล SQLite
        db_filename = "gaming_stats.db"
        # สร้างการเชื่อมต่อกับฐานข้อมูล (ถ้าไม่มีไฟล์ระบบจะสร้างให้ใหม่โดยอัตโนมัติ)
        conn = sqlite3.connect(db_filename)
        # นำ DataFrame ไปใส่ในตารางชื่อ match_results 
        # (if_exists="replace" รันใหม่ให้เอาข้อมูลใหม่ทับตารางเดิม)
        df_sorted.to_sql("match_results", conn, if_exists="replace", index=False)
        conn.close()
        print(f"บันทึกข้อมูลลงฐานข้อมูล {db_filename} (ตาราง match_results) สำเร็จ")
        
        return df_sorted
    else:
        print(f"เกิดข้อผิดพลาด: {response.status_code}")

if __name__ == "__main__":
    get_match_details_and_transform()