/**
 * 資安賽事報名提醒 / Competition registration reminders
 * ---------------------------------------------------------------
 * 在每個賽事「報名截止前 7、3、1 天」各寄一封提醒信給 TO_EMAIL。
 * 跑在你自己的 Google 帳號上（Google Apps Script），完全自動、
 * 不依賴 Claude 對話。設定步驟見 reminders.md。
 *
 * 寄件者 = 你授權的 Google 帳號；收件人 = TO_EMAIL。
 * 只寄公開的賽事資訊，不含個資。
 */

// ── 設定 ──────────────────────────────────────────────
const TO_EMAIL   = 'jerry940197@gmail.com'; // 收件人
const REMIND_DAYS = [7, 3, 1];              // 截止前幾天寄（可改）
const TZ          = 'Asia/Taipei';          // 時區

// 賽事清單：官網公布報名截止日後，把下面每筆的註解打開並填好。
// 格式：{ name: '賽事名', deadline: 'YYYY-MM-DD', url: '報名連結' }
const COMPETITIONS = [
  // { name: 'AIS3 My First CTF', deadline: '2027-07-15', url: 'https://ais3.org/mfctf/' },
  // { name: '資安技能金盾獎',     deadline: '2027-09-01', url: 'https://moda.gov.tw/ACS' },
  // { name: 'HITCON CTF',        deadline: '2027-10-01', url: 'https://hitcon.org/' },
];
// ─────────────────────────────────────────────────────

/** 每日觸發這個函式（Triggers → checkReminders → 時間驅動 → 日計時器） */
function checkReminders() {
  if (!COMPETITIONS.length) return; // 清單為空：什麼都不做

  const todayStr = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd');
  const t0 = dateOnly_(todayStr);

  COMPETITIONS.forEach(function (c) {
    if (!c || !c.deadline || !/^\d{4}-\d{2}-\d{2}$/.test(c.deadline)) return; // 跳過沒填/非日期
    const days = Math.round((dateOnly_(c.deadline) - t0) / 86400000);
    if (REMIND_DAYS.indexOf(days) === -1) return; // 只在 7/3/1 天寄

    const subject = '【報名提醒】' + c.name + '｜剩 ' + days + ' 天（截止 ' + c.deadline + '）';
    const body =
      c.name + ' 報名即將截止。\n\n' +
      '報名截止：' + c.deadline + '（還剩 ' + days + ' 天）\n' +
      (c.url ? '報名連結：' + c.url + '\n' : '') +
      '\n記得報名／揪隊！\n\n—— 自動提醒 (Google Apps Script)';
    MailApp.sendEmail(TO_EMAIL, subject, body);
  });
}

/** 把 'YYYY-MM-DD' 轉成當地零點的 Date（兩邊同構造，相減得整數天，避免時區誤差） */
function dateOnly_(ymd) {
  const p = ymd.split('-');
  return new Date(Number(p[0]), Number(p[1]) - 1, Number(p[2]));
}

/** 測試用：寄一封測試信給自己，確認授權與寄信正常（把 you@gmail.com 改成你的信箱後手動執行一次） */
function sendTestToSelf() {
  MailApp.sendEmail('you@gmail.com', '【測試】資安賽事報名提醒腳本', '若你收到這封，代表腳本可以寄信了。');
}
