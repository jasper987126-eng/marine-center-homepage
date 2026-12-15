# 國立高雄科技大學海洋事務研究中心｜首頁改版

本專案為課程期末網站改版作品，以單頁式首頁呈現海洋事務研究中心的研究方向、中心願景、最新消息與活動紀錄。

## 專案內容

- `index.html`：單頁式首頁與七張活動紀錄照片原始資料。
- `scripts/prepare_site.py`：將圖片轉成 JPEG 並輸出為本機靜態資產，避免手機瀏覽器相容性與外站圖片連線問題。
- `.github/workflows/deploy.yml`：GitHub Pages 自動部署工作流程。

## 網站功能

- 深海藍與海洋青綠為主的視覺設計。
- 桌面版（≥1025px）：左側收合式垂直導覽列。
- 平板版（701–1024px）：頂部 Logo 與漢堡選單，導覽以下拉面板呈現。
- 手機版（≤700px）：頂部 Logo 與觸控友善的漢堡選單，內容改為單欄排列。
- 進站載入畫面與進度條。
- 研究領域、中心願景、最新消息、活動紀錄、聯絡資訊等單頁區塊。
- 活動紀錄提供七張照片輪播、左右切換、七個同步指示點及每兩秒自動播放。
- RWD 響應式排版，採桌面、平板、手機三段斷點，並另外處理 380px 以下窄螢幕。
- 手機與觸控裝置選單支援點擊開關、點選連結後收合、點擊外部關閉及 Escape 鍵關閉；另以 coarse pointer 作為手機／觸控裝置版型備援，避免瀏覽器回報桌面寬度時顯示固定側欄。

## 本機預覽

先安裝 Pillow（`python -m pip install Pillow`），再執行 `python scripts/prepare_site.py`。開啟 `dist/index.html` 即可預覽已完成圖片整理的版本；字型仍會嘗試載入 Google Fonts，離線時會使用系統字型。

## GitHub Pages 部署

本專案使用 GitHub Actions 部署：

1. 將本 Repository 設為 Public。
2. 進入 **Settings → Pages**，若尚未設定，將 Source 設為 **GitHub Actions**。
3. 推送至 `main` 分支後，工作流程會自動建置並發布網站。
4. 在 **Actions** 頁籤確認 `Deploy to GitHub Pages` 工作流程成功。
5. 網站網址為：https://jasper987126-eng.github.io/marine-center-homepage/

## 技術

HTML5、CSS3、原生 JavaScript、Responsive Web Design（RWD）、GitHub Pages、GitHub Actions。

## 備註

本作品為獨立展示用首頁，不會覆蓋或修改學校正式網站。部署時只將原本內嵌的活動照片轉為 JPEG 靜態資產；原始圖片所屬區塊與順序保持不變。


## UI 設計圖

![桌機與手機版 UI 設計圖](design/ui-design.svg)


## V5.22 RWD 重構

- 整理舊有窄螢幕媒體查詢，建立桌面、平板及手機的分段響應式規則。
- 手機和平板改用頂部導覽，內容區不再預留桌面左側導覽欄寬度。
- 依螢幕寬度調整研究卡片、願景區、最新消息、頁尾及活動輪播的欄數、間距與字級。


## V5.20 修正記錄

- 手機直立版導覽列固定於左側，維持垂直圖示排列。
- 原本內嵌的活動照片轉換為 JPEG，但每張圖片仍保留原本區塊與順序，不替換成其他照片。


## V5.23 觸控裝置 RWD 備援

- 除螢幕寬度斷點外，新增 coarse pointer 判斷，避免 Android 內嵌瀏覽器回報異常版面寬度時仍顯示桌面側欄。
- 觸控手機固定使用頂部導覽與單欄內容；觸控平板／桌面模式則使用頂部導覽與較寬的雙欄內容。
