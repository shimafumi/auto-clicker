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
3. 起動するとすぐに 1 回クリックし、以降は設定した間隔（既定は 10 秒）ごとにクリックします。

## 止め方

- マウスを動かす
- Ctrl+C を押す
- マウスを画面の四隅のどこかへ素早く移動する（`pyautogui` の安全機能）

## 設定

クリックの間隔は、スクリプトと同じフォルダに置く `config.json` の `interval` で指定します（単位は秒。小数も指定できます）。

`config.json` は個人ごとの設定ファイルで、git の管理対象外です。見本の [config.example.json](config.example.json) をコピーして作成してください。

PowerShell:
```powershell
Copy-Item .\config.example.json .\config.json
```

Bash:
```bash
cp ./config.example.json ./config.json
```

```json
{
  "interval": 10
}
```

- `config.json` がない場合や `interval` がない場合は 10 秒になります。
- `interval` が正の数でない場合や JSON の書式が正しくない場合は、エラーメッセージを表示して終了します。
