import json
import sys
import time
from pathlib import Path

import pyautogui

CONFIG_PATH = Path(__file__).resolve().parent / "config.json"
DEFAULT_INTERVAL = 10


def load_interval():
    """設定ファイルからクリック間隔（秒）を読み込む。ファイルがなければ既定値を使う。"""
    if not CONFIG_PATH.exists():
        print(f"設定ファイルがないため、既定の間隔 {DEFAULT_INTERVAL} 秒を使います。")
        return DEFAULT_INTERVAL

    try:
        with CONFIG_PATH.open(encoding="utf-8") as f:
            config = json.load(f)
    except json.JSONDecodeError as e:
        sys.exit(f"設定ファイル {CONFIG_PATH.name} の書式が正しくありません: {e}")

    interval = config.get("interval", DEFAULT_INTERVAL)
    if isinstance(interval, bool) or not isinstance(interval, (int, float)) or interval <= 0:
        sys.exit(f"設定ファイル {CONFIG_PATH.name} の interval には正の数（秒）を指定してください: {interval!r}")
    return interval


def auto_clicker(interval):
    print(f"オートクリッカーを開始します（{interval} 秒間隔）。")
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
    auto_clicker(load_interval())