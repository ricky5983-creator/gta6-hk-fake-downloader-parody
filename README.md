# Hong Kong Parody Fake Downloader UI (Meme Simulator)

> **⚠️ 免責聲明 / Disclaimer**
> 本專案**純屬二創惡搞 Meme 與前端介面練習（Parody / Prank UI）**，並非 Rockstar Games 或 Take-Two Interactive 之官方軟件，亦與兩者無任何關聯。程式**不包含任何真實遊戲檔案、下載連結或執行檔**（模擬進度完成後實際輸出為 **0 KB**）。本倉庫**不提供預先打包嘅 `.exe` 檔案**，僅公開原始碼供檢視及本機學習。
>
> *This project is a **non-official parody / meme simulator** created solely for entertainment and UI demonstration purposes. It is **not affiliated with, endorsed by, or connected to Rockstar Games or Take-Two Interactive**. It contains **no real game assets, no actual network downloads (0 KB output), and no prebuilt `.exe` binaries**.*

## 功能特色 / Features

* **16:9 香港主題惡搞介面**：模擬「HONG KONG EDITION / ASIA-HKG」預載啟動器畫面（`302.00 GB` 假總容量、`0.5x` 模擬速度倍率）。
* **動態進度面板**：即時跳動嘅模擬下載速度（`MB/s` 與 `Mbps`）、磁碟寫入速度、剩餘時間估算，以及港式主題假封包檔名（`.pak` / `.bin` / `.dat`）。
* **互動控制與結尾彩蛋**：支援「暫停／繼續」按鈕，跑滿 100% 後會彈出「實際檔案：0 KB」惡搞畫面。
* **鍵盤快捷鍵**：
  * `→`（右箭頭）：下載進度直接跳 **`+10%`**（方便截圖）。
  * `Space`：暫停／繼續模擬下載。
  * `R`：重置進度至 0%。

## 檔案結構 / Project Structure

* `gta6_hk_client.html`：主要 16:9 網頁介面與假下載模擬邏輯。
* `app.py`：使用 `pywebview` 開啟 1280×720 獨立視窗並載入本地 HTML。
* `make_icon.py`：使用 Pillow 自動去除外圍白底並轉換 `icon.ico`。
* `bg.jpg`：背景圖片。
* `icon.jpeg` / `icon.png` / `icon.ico`：圖標原圖與轉換後嘅 Windows 圖標檔。

## 本機執行方式 / How to Run Locally

### 方式 1：瀏覽器直接預覽（最簡單）
直接雙擊開啟 `gta6_hk_client.html` 即可喺瀏覽器體驗。

### 方式 2：獨立視窗版（Python）
```bat
python -m pip install pywebview
python app.py
```

### 方式 3：自行製作圖標或打包 Windows `.exe`（可選）
如需要由原圖重新產生透明邊 `icon.ico`（支援 `icon.png` / `icon.jpg` / `icon.jpeg` / `icon.webp`）：
```bat
python -m pip install pillow
python make_icon.py
```

如需於本機自行打包成單一 `.exe`（僅限 Windows，不會上載至 GitHub）：
```bat
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --icon="icon.ico" --add-data "gta6_hk_client.html;." --add-data "bg.jpg;." --name "GTA6_HK_Client" app.py
```
打包完成後執行檔位於本機 `dist/` 資料夾內。

## 聲明與移除要求 / Rights Notice

若任何版權或商標持有人認為本二創頁面內容有誤導或侵權疑慮，歡迎透過本倉庫的 Issues 提出通知，維護者將儘快處理或下架。
