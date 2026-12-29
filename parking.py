from datetime import datetime
import json
import math
import os
import random

# 1. 建立停車場資料庫（使用字典：key 是車牌，value 是進場時間字串）
parking_lot = {}
# [新增] 歷史出場紀錄與車位上限（對應「其他功能 / 與期中 demo 差異」）
history_records = []
MAX_CAPACITY = 10
DATA_FILE = "parking_lot_data.json"

# 費率設定：為了方便測試，這裡設定「每分鐘 2 元」（實際專題可改為每小時）
RATE_PER_MINUTE = 2


# [新增] 讀取與儲存 JSON 檔案，讓重啟後仍保留紀錄
def load_data():
    global parking_lot, history_records
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            parking_lot = data.get("parking_lot", {})
            history_records = data.get("history_records", [])


def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {
                "parking_lot": parking_lot,
                "history_records": history_records,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )


def vehicle_entry():
    """模擬車輛進場"""
    print("\n--- 【車輛進場 (Webcam 辨識中...)】 ---")

    # [新增] 滿場阻擋
    if len(parking_lot) >= MAX_CAPACITY:
        print(f"🚫 停車場已滿（{MAX_CAPACITY}/{MAX_CAPACITY}），阻擋進場！")
        return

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

    # [修改] 空白車牌防呆＋明確標示「阻擋重複入場」
    if not plate:
        print("❌ 錯誤：車牌不可為空白！")
        return

    if plate in parking_lot:
        print(f"⚠️ 阻擋重複入場：車牌 {plate} 已經在停車場內了，無法重複進場！")
        return

    # [修改] 記錄進場時間為字串，方便 JSON 存檔與重啟還原
    entry_time = datetime.now()
    parking_lot[plate] = entry_time.strftime('%Y-%m-%d %H:%M:%S')
    save_data()

    print("🟢 【柵門開啟】歡迎光臨！")
    print(f"   車號：{plate}")
    print(f"   進場時間：{parking_lot[plate]}")
    print(f"   剩餘車位：{MAX_CAPACITY - len(parking_lot)}/{MAX_CAPACITY}")


def vehicle_exit():
    """模擬車輛出場"""
    print("\n--- 【車輛出場 (Webcam 辨識中...)】 ---")

    if not parking_lot:
        print("⚠️ 目前停車場內沒有任何車輛。")
        return

    # [修改] 文案修正（移除原本的「車齡/」）
    print("🚗 目前在場車牌清單：", list(parking_lot.keys()))
    plate = input("請輸入要出場的車牌號碼: ").strip().upper()

    # [修改] 明確標示「阻擋不在場車牌出場」
    if plate not in parking_lot:
        print(f"❌ 阻擋出場：找不到車牌 {plate} 的進場紀錄，請確認車牌是否正確！")
        return

    # [修改] 記錄出場時間與將儲存的字串轉回 datetime 計算
    exit_time = datetime.now()
    entry_str = parking_lot[plate]
    entry_time = datetime.strptime(entry_str, '%Y-%m-%d %H:%M:%S')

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

    # [新增] 寫入歷史出場紀錄並存檔
    exit_str = exit_time.strftime('%Y-%m-%d %H:%M:%S')
    history_records.append({
        "plate": plate,
        "entry_time": entry_str,
        "exit_time": exit_str,
        "minutes": total_minutes,
        "fee": fee,
    })
    save_data()

    print("🟢 【柵門開啟】一路順風！")
    print(f"   車號：{plate}")
    print(f"   進場時間：{entry_str}")
    print(f"   出場時間：{exit_str}")
    print(f"   總停車時間：{total_minutes} 分鐘")
    print(f"   應繳費用：${fee} 元")


def show_status():
    """查看目前停車場即時狀態"""
    print("\n--- 【 停車場即時狀態 】 ---")
    print(f"🅿️ 車位使用：{len(parking_lot)} / {MAX_CAPACITY}")
    if not parking_lot:
        print("🅿️ 目前停車場是空的。")
    else:
        print(f"📊 目前在場車輛總數：{len(parking_lot)} 台")
        print("-" * 40)
        for plate, entry_time in parking_lot.items():
            print(f" • 車牌: {plate} | 進場時間: {entry_time}")
        print("-" * 40)


# [新增] 歷史紀錄與總營收查詢（對應「其他功能」）
def show_history():
    """查看歷史出場紀錄與累計營收"""
    print("\n--- 【 歷史紀錄與營收統計 】 ---")
    if not history_records:
        print("📭 目前尚無歷史出場紀錄。")
        return

    total_fee = sum(item["fee"] for item in history_records)
    print(f"🧾 累計出場車輛：{len(history_records)} 台 | 總營收：${total_fee} 元")
    print("-" * 55)
    for item in history_records:
        print(
            f" • {item['plate']} | 進: {item['entry_time']} | "
            f"出: {item['exit_time']} | {item['minutes']}分 | ${item['fee']}元"
        )
    print("-" * 55)


def main():
    """主選單迴圈"""
    load_data()  # [新增] 啟動時載入先前存檔
    while True:
        print("\n==============================")
        print("   🚗 智慧停車場模擬系統 🚗   ")
        print("==============================")
        print("1. 車輛進場 (模擬 Webcam 辨識)")
        print("2. 車輛出場 (計算時間與費用)")
        print("3. 查看停車場目前狀態")
        print("4. 查看歷史紀錄與總營收")  # [新增]
        print("5. 離開系統")                # [修改] 原 4 改為 5

        choice = input("請選擇功能 (1-5): ").strip()

        if choice == '1':
            vehicle_entry()
        elif choice == '2':
            vehicle_exit()
        elif choice == '3':
            show_status()
        elif choice == '4':
            show_history()
        elif choice == '5':
            save_data()  # [新增] 離開前再存一次檔
            print("👋 感謝使用智慧停車場模擬系統，再見！")
            break
        else:
            print("❌ 輸入錯誤，請重新輸入 1 到 5 的數字。")


# 程式執行起點
if __name__ == "__main__":
    main()
