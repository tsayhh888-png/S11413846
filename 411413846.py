from datetime import datetime
import random
import math

# 1. 建立停車場資料庫（使用字典：key 是車牌，value 是進場時間）
parking_lot = {}

# 費率設定：為了方便測試，這裡設定「每分鐘 2 元」（實際專題可改為每小時）
RATE_PER_MINUTE = 2

def vehicle_entry():
    """模擬車輛進場"""
    print("\n--- 【車輛進場 (Webcam 辨識中...)】 ---")
    
    # 選擇輸入方式
    choice = input("是否要手動輸入車牌？(y/n，直接按 Enter 則隨機產生): ").strip().lower()
    
    if choice == 'y':
        plate = input("請輸入車牌號碼 (例如 ABC-1234): ").strip().upper()
    else:
        # 隨機產生一個模擬車牌
        letters = "ABCDEFGH"
        numbers = "".join([str(random.randint(0, 9)) for _ in range(4)])
        plate = f"{letters[random.randint(0, 7)]}{letters[random.randint(0, 7)]}-{numbers}"
        print(f"📷 Webcam 自動辨識成功！車牌為：{plate}")
        
    # 檢查車牌是否已經在停車場內
    if plate in parking_lot:
        print(f"⚠️ 錯誤：車牌 {plate} 已經在停車場內了，無法重複進場！")
        return

    # 記錄進場時間
    entry_time = datetime.now()
    parking_lot[plate] = entry_time
    
    print(f"🟢 【柵門開啟】歡迎光臨！")
    print(f"   車號：{plate}")
    print(f"   進場時間：{entry_time.strftime('%Y-%m-%d %H:%M:%S')}")

def vehicle_exit():
    """模擬車輛出場"""
    print("\n--- 【車輛出場 (Webcam 辨識中...)】 ---")
    
    if not parking_lot:
        print("⚠️ 目前停車場內沒有任何車輛。")
        return

    print("🚗 目前在場車齡/車牌清單：", list(parking_lot.keys()))
    plate = input("請輸入要出場的車牌號碼: ").strip().upper()

    if plate not in parking_lot:
        print(f"❌ 找不到車牌 {plate} 的進場紀錄，請確認車牌是否正確！")
        return

    # 記錄出場時間與取得進場時間
    exit_time = datetime.now()
    entry_time = parking_lot[plate]

    # 計算停放時間 (轉換為分鐘)
    duration_seconds = (exit_time - entry_time).total_seconds()
    duration_minutes = duration_seconds / 60
    
    # 計算總分鐘數（無條件進位，未滿一分鐘算一分鐘，方便測試）
    total_minutes = math.ceil(duration_minutes)
    if total_minutes < 1:
        total_minutes = 1  
        
    # 計算停車費用
    fee = total_minutes * RATE_PER_MINUTE

    # 從停車場資料庫移除該車輛
    del parking_lot[plate]

    print(f"🟢 【柵門開啟】一路順風！")
    print(f"   車號：{plate}")
    print(f"   進場時間：{entry_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   出場時間：{exit_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   總停車時間：{total_minutes} 分鐘")
    print(f"   應繳費用：${fee} 元")

def show_status():
    """查看目前停車場即時狀態"""
    print("\n--- 【 停車場即時狀態 】 ---")
    if not parking_lot:
        print("🅿️ 目前停車場是空的。")
    else:
        print(f"📊 目前在場車輛總數：{len(parking_lot)} 台")
        print("-" * 40)
        for plate, entry_time in parking_lot.items():
            print(f" • 車牌: {plate} | 進場時間: {entry_time.strftime('%H:%M:%S')}")
        print("-" * 40)

def main():
    """主選單迴圈"""
    while True:
        print("\n==============================")
        print("   🚗 智慧停車場模擬系統 🚗   ")
        print("==============================")
        print("1. 車輛進場 (模擬 Webcam 辨識)")
        print("2. 車輛出場 (計算時間與費用)")
        print("3. 查看停車場目前狀態")
        print("4. 離開系統")
        
        choice = input("請選擇功能 (1-4): ").strip()
        
        if choice == '1':
            vehicle_entry()
        elif choice == '2':
            vehicle_exit()
        elif choice == '3':
            show_status()
        elif choice == '4':
            print("👋 感謝使用智慧停車場模擬系統，再見！")
            break
        else:
            print("❌ 輸入錯誤，請重新輸入 1 到 4 的數字。")

# 程式執行起點
if __name__ == "__main__":
    main()
