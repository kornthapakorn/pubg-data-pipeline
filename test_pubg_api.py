import requests
import json

API_KEY = "YOUR_API_KEY_HERE"
PLAYER_NAME = "Smoggybite" 
PLATFORM = "steam" # kakao, psn, xbox

def test_fetch_player_data():
    # Endpoint สำหรับดึงข้อมูลผู้เล่นเพื่อหา Account ID
    url = f"https://api.pubg.com/shards/{PLATFORM}/players?filter[playerNames]={PLAYER_NAME}"
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/vnd.api+json"
    }

    print(f"กำลังเชื่อมต่อ API เพื่อค้นหาข้อมูลของผู้เล่น: {PLAYER_NAME}...")
    response = requests.get(url, headers=headers)

    # ตรวจสอบว่า API ตอบกลับสำเร็จหรือไม่ (Status 200 คือ สำเร็จ)
    if response.status_code == 200:
        data = response.json()
        
        # ดึง Account ID 
        account_id = data['data'][0]['id']
        print(f"เชื่อมต่อสำเร็จ! พบ Account ID: {account_id}")

        # ดึงรายการ Match ล่าสุด
        matches = data['data'][0]['relationships']['matches']['data']
        if matches:
            latest_match_id = matches[0]['id']
            print(f"พบประวัติการเล่น! Match ล่าสุดของคุณคือ ID: {latest_match_id}")
            print("\nระบบ API ของคุณพร้อมสำหรับการทำ ETL")
        else:
            print("ไม่พบประวัติการเล่นในเร็วๆ นี้ (อาจจะต้องลองเข้าไปเล่นสักตาครับ)")
            
    else:
        print(f"เกิดข้อผิดพลาดในการเชื่อมต่อ (Status Code: {response.status_code})")
        print(response.text)

if __name__ == "__main__":
    test_fetch_player_data()