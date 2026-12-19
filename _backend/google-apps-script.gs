/**
 * علامة لتطوير الأعمال — استقبال طلبات التواصل (Leads) في Google Sheets
 * + إشعار على الإيميل لكل طلب جديد.
 * طريقة التركيب في README.md
 */
var NOTIFY_EMAIL = "alama2.iq@gmail.com";
var SHEET_NAME = "Leads";
var HEADERS = ["الوقت", "نوع الطلب", "برنامج الدعم", "الاسم", "المشروع", "الهاتف", "الإيميل", "نوع المشروع",
               "النتيجة %", "المحور الأضعف", "المحور الأقوى", "تفاصيل التقييم", "الرسالة", "الصفحة"];

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var d = JSON.parse(e.postData.contents);
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sh.getLastRow() === 0) { sh.appendRow(HEADERS); sh.setFrozenRows(1); sh.setRightToLeft(true); }
    sh.appendRow([new Date(), d.type, d.program, d.name, d.project, "'" + (d.phone || ""), d.email, d.sector,
                  d.total, d.weakest, d.strongest, d.details, d.message, d.page]);

    var body = [
      "طلب جديد من موقع علامة", "",
      "نوع الطلب: " + d.type + (d.program ? " (برنامج الدعم)" : ""),
      "الاسم: " + d.name, "المشروع: " + d.project,
      "الهاتف: " + (d.phone || "—"), "الإيميل: " + (d.email || "—"),
      "نوع المشروع: " + (d.sector || "—"),
      d.total !== "" ? "النتيجة: " + d.total + "% — الأضعف: " + (d.weakest || "—") : "",
      d.details ? "التفاصيل: " + d.details.split(" | ").join("\n") : "",
      d.message ? "الرسالة: " + d.message : ""
    ].filter(String).join("\n");
    MailApp.sendEmail({ to: NOTIFY_EMAIL, subject: "Lead جديد: " + d.name + " — " + d.project, body: body, replyTo: d.email || NOTIFY_EMAIL });

    return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: String(err) })).setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}
