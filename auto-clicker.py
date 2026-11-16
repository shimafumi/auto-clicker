import pyautogui
import time

def auto_clicker(interval):
    print("オートクリッカーを開始します。")
    print("停止するには、マウスを動かすか、Ctrl+C を押してください。")

    try:
        while True:
            # 現在の座標でクリック
            pyautogui.click()
            print(f"{time.strftime('%H:%M:%S')} - クリックしました")

            # 指定された秒数待機（マウスが動いたら終了）
            start_pos = pyautogui.position()
            end_time = time.time() + interval
            while time.time() < end_time:
                if pyautogui.position() != start_pos:
                    print("マウスが動いたため終了します。")
                    return
                time.sleep(0.1)

    except KeyboardInterrupt:
        print("\nプログラムを終了しました。")

if __name__ == "__main__":
    # 10秒間隔に設定
    auto_clicker(10)