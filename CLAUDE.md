# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 概要

Windows 向けの単一スクリプトのオートクリッカー。`pyautogui` で現在のマウス位置を一定間隔でクリックし続ける。ビルド・lint・テストの仕組みはない。

## 実行方法

依存パッケージ: `pyautogui`（requirements ファイルはない）

PowerShell:
```powershell
py -m pip install pyautogui
py .\auto-clicker.py
```

Bash:
```bash
py -m pip install pyautogui
py ./auto-clicker.py
```

`auto-clicker.bat` はダブルクリック起動用のランチャー（スクリプトのあるフォルダに移動して `py` で実行し、エラー時のみ `pause` で画面を残す）。

## 構成と動作

- [auto-clicker.py](auto-clicker.py) の `auto_clicker(interval)` が本体。クリック間隔はスクリプトと同じフォルダの `config.json`（.gitignore 対象。見本は [config.example.json](config.example.json)）の `interval`（秒）から `load_interval()` で読み込む。ファイルやキーがなければ既定値 10 秒、不正な値なら `sys.exit` でエラー終了。
- 停止条件は 2 つ:
  1. 待機中にマウス座標がクリック直後の位置から変化したら終了（0.1 秒ごとにポーリング）。
  2. Ctrl+C（`KeyboardInterrupt`）。
- `pyautogui` 既定の FAILSAFE（マウスを画面の隅へ移動すると例外）も有効なまま。

## 注意点

- メッセージ・コメントは日本語。
