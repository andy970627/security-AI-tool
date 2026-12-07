# 報名提醒系統 / Registration Deadline Reminders

## 目的 / Goal

在每個賽事**報名截止前 7、3、1 天**各寄一封提醒信給 **jerry940197@gmail.com**，避免錯過報名。

## 為什麼用 Google Apps Script（不是平台排程）

> 本專案所在的雲端 Claude 環境，這個**組織不允許排程任務使用 Gmail 等連接器**，因此無法由 Claude 排程自動寄信（實測：建立排程時被擋）。

最可靠的替代、也是正解：用 **Google Apps Script**——跑在你**自己的 Google 帳號**上，Google 的伺服器每天自動執行，完全不依賴 Claude 對話是否開著。腳本見 [`reminder-appsscript.gs`](reminder-appsscript.gs)。

## 設定（一次性，約 3 分鐘）/ Setup

1. 用 **andy 的 Google 帳號**開 [script.google.com](https://script.google.com/) → 新增專案。
2. 把 [`reminder-appsscript.gs`](reminder-appsscript.gs) 的內容整段貼進去、存檔。
3. （可先測）把 `sendTestToSelf()` 裡的 `you@gmail.com` 改成你的信箱，手動執行一次，確認會收到測試信、並完成授權。
4. 官網公布報名日期後，編輯腳本最上面的 `COMPETITIONS` 陣列（填「名稱／截止日 `YYYY-MM-DD`／連結」）。
5. 左側 ⏰「觸發條件 Triggers」→ 新增 → 函式選 `checkReminders`、事件來源「時間驅動」、類型「日計時器」，選一個時段（建議早上 8–9 點）。
6. 第一次執行會要求授權寄信，允許即可。完成。

## 運作 / How it works

- 每天自動檢查 `COMPETITIONS` 清單；哪個賽事距截止**剛好 7 / 3 / 1 天**，就寄一封提醒給 Jerry。
- 清單為空、或當天沒有符合的賽事，就不寄。
- 寄件者＝你的 Google 帳號；收件人＝jerry940197@gmail.com；內容只含公開賽事資訊。

## 現況 / Status

- ⏳ **COMPETITIONS 目前為空**：2027 各賽報名日期多未公布（見 [`competitions.md`](competitions.md)）。官網公布後把日期填進陣列即可，不必改其他地方。
- 提醒頻率：截止前 **7 / 3 / 1 天** 各一封（可在腳本 `REMIND_DAYS` 調整）。

## 資料一致 / Keep in sync

- [`competitions.md`](competitions.md) 是**人類可讀**的賽事總表；`reminder-appsscript.gs` 的 `COMPETITIONS` 是**給腳本用**的那份。兩邊的截止日請保持一致。
- 想手機上好改日期：可把清單改成讀 Google Sheet（要的話叫 Claude 幫你改腳本）。

## 其他方式 / Alternatives

- **只提醒你自己**：把截止日放進 Google Calendar／Todoist，設多個提醒。
- **請 Claude 代勞（非自動）**：你跟 Claude 聊天時，給它某個截止日，它可當場幫你建 Gmail 草稿或加到行事曆。

> 寄信給第三方屬對外動作；本系統只發送公開的賽事資訊與官網連結，不含個資。
