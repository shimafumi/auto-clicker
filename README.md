# auto-clicker

マウスカーソルの位置を一定間隔で自動クリックする、Windows 向けの簡単なツールです。

## 必要なもの

- Windows
- Python 3（`py` コマンドで起動できること）
- `pyautogui`

## インストール

PowerShell:
```powershell
py -m pip install pyautogui
```

Bash:
```bash
py -m pip install pyautogui
```

## 使い方

1. クリックしたい場所にマウスカーソルを置きます。
2. 次のどちらかで起動します。
   - `auto-clicker.bat` をダブルクリックする
   - コマンドで実行する

     PowerShell:
     ```powershell
     py .\auto-clicker.py
     ```

     Bash:
     ```bash
     py ./auto-clicker.py
     ```
3. 起動するとすぐに 1 回クリックし、以降 10 秒ごとにクリックします。

## 止め方

- マウスを動かす
- Ctrl+C を押す
- マウスを画面の四隅のどこかへ素早く移動する（`pyautogui` の安全機能）

## 設定

クリックの間隔は [auto-clicker.py](auto-clicker.py) の最後の行で指定しています（単位は秒）。

```python
auto_clicker(10)
```
