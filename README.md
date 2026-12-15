# 國立高雄科技大學海洋事務研究中心｜首頁改版

本專案為課程期末網站改版作品，以單頁式首頁呈現海洋事務研究中心的研究方向、中心願景、最新消息與活動紀錄。

## 專案內容

- `index.html`：單頁式首頁，CSS、JavaScript 與七張活動照片皆已整合於檔案中。
- `.github/workflows/deploy.yml`：GitHub Pages 自動部署工作流程。
- `.nojekyll`：停用 GitHub Pages 的 Jekyll 處理，直接發布靜態網站。

## 網站功能

- 深海藍與海洋青綠為主的視覺設計。
- 桌面版左側收合式導覽列，支援鍵盤焦點操作；手機版採窄螢幕導覽。
- 進站載入畫面與進度條。
- 研究領域、中心願景、最新消息、活動紀錄、聯絡資訊等單頁區塊。
- 活動紀錄提供七張照片輪播、左右切換、七個同步指示點及每兩秒自動播放。
- RWD 響應式排版，依桌面、平板及手機螢幕調整版面。

## 本機預覽

直接使用 Chrome、Edge 或 Firefox 開啟根目錄的 `index.html`。網站字型與部分中心圖片使用外部公開資源，預覽時建議保持網路連線。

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

本作品為獨立展示用首頁，不會覆蓋或修改學校正式網站。中心 Logo 與部分圖片連結使用原網站公開資源；活動輪播照片則嵌入 `index.html`。


## UI 設計圖

![桌機與手機版 UI 設計圖](design/ui-design.svg)
