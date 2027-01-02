#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
★★★【自我舉證表】rental_cloud_notify(10040436).py（ＡＭ２５）
　・★01021129 寄信時段（主帥 2027/01/02 05:27 第 3 點，股票PRO 01020716 轉述；通用SOP ＡＭ１ 補款；Ｃ-168）：排程班的信只在晚上 18:00～21:00 寄；舊：只避開 21:30～07:30，白天與 21:00～21:30 仍會寄。時段外執行的班次只寫心跳、記下漏寄日，下一個準時班補寄；20:55 以後才啟動的班次也算時段外，避免跨過 21:00。手動 Run workflow 是主帥自己按的，照舊只避開睡眠時段（網頁狀態列紅字就是請主帥急用時手動按）
　・★12301526 兩封信把「要不要處理」寫在主旨與第一段（主帥 2026/12/30 15:26 第 2、3 點；Ｃ-163、Ｃ-164）：①備份信主旨寫「存到筆電就好，不用上傳專案版首頁、不用告訴 AI」；還原說明的頁名照網頁寫「💾 備份設定」②機車補助信依標題分成「要看的」「不用處理的」，第一段列出看到哪些字不用處理；只有新的一般民眾補助公告時，主旨才寫「請看」。寄信日期、備份內容、查詢網址都沒有改
　・★12142359 甲＋案（主帥 2026/12/14 23:09 第 3 點 b「我只有一個重點,不要造成股票PRO版的設定和排程失效,或造成兩個專案版AI的設定互相衝突,造成2個專案版都失效。」；主帥 2026/12/14 23:59 第 2 點選甲＋：「採用你的建議,我選甲＋（建議）。」）：房租自己的 Apps Script 每天 20:30（±15 分）以 workflow_dispatch 帶 cron 輸入觸發 → 視同排程班（一天只執行一次、連續天數照算）；手動 Run workflow（不帶 cron）照舊不算排程班
　・★12232306 結算日提醒信先看房客有沒有轉帳水電費（主帥 2026/12/23 23:06 第 3 點 b：「突然想到,若房客都還沒轉帳水電費給我,當然也就無法進行我寄給我弟的通知信和實際轉帳金額」；Ｃ-150）：每月結算日仍寄 1 封，內容依雲端資料分四種——房客未轉帳／本期帳單未存檔→「先不要轉帳給弟」；都已收到→照舊請結算；本月已結算→「不用再轉」。日期、班次、封數都沒有改
　・★12151139 機車汰換補助查詢改由雲端程式寄 Gmail（主帥 2026/12/15 11:39 第 3 點選甲：「當然要採用你的建議,我選甲案啊!」；12/08 14:13「寄發gmail通知信給我」）：每月 15 日與月底之準時班讀嘉義市環保局網站，標題含「機車」者列出標題、日期、網址寄 NOTIFY_TO；同日只查一次；讀取失敗當天寄查詢失敗信；Claude 排程任務同批停用
　・★12131818（主帥 2026/12/13 18:18 第 2 點「好,請改成只寄一個檔案就好。」、第 3 點備份檔名區隔）：雲端備份只寄 1 個附檔——即時登入紀錄（loginLog/data）併入主檔 loginLog 欄；附檔改名「科蓁房租備份_YYYYMMDD_HHMM_雲端.json」（網頁手動匯出為「_手動」）
　・★10211758 先修後報（主帥 2026/10/21 17:19 第 3 點：10/20 16:46 收到結算日提醒信，信尾寫「20:30 提醒」）：09262351 丁案、09301845 甲案後漏改——結算日提醒信尾註與第⑤項說明改「由當天第一個準時排程班寄出」、睡眠時段補寄訊息改「下次準時排程班」；邏輯、常數、排程零變動（F-01、F-02 未動）
　・★10051623 稽核第 1 回合修復（主帥 10/05 15:38 第 3～5 點、16:23「好,請繼續。」；改版記錄(10051538)【0-5-7】）：甲-1 五處提醒函式 today 預設改 _now_tw()（台灣時區、naive；原 datetime.now 無時區參數，取雲端主機 UTC 時間，台灣 07:30～08:00 執行會差一天）；乙-1 write_heartbeat 讀舊心跳非 200／404 即丟錯、不以空資料整份覆寫（防 totalSent、連續天數歸零）；丙-1 版本識別註解歸位、丙-2 說明編號順序、丙-3 法規確認信文字改「每月第一個準時排程班」、丙-4 連續天數上限 10 註明；凍結常數零變動；單元實測見改版記錄(10051623) 第十一章
　・★10040436 法規監控（主帥 2026/10/04 04:36「採用你的建議,我選甲案。查詢行政院當然更好,全國最高行政機關,資料更具可信度和即時性。」）：每月第一個準時班次讀行政院全球資訊網《住宅租賃定型化契約應記載及不得記載事項》頁，比對「日期」欄與修正沿革；首次寄確認信、改版寄通知、讀不到每月寄一封失敗通知，只寄 NOTIFY_TO（主帥本人）；心跳加 law* 欄位（舊值逐次帶回）
　・★10032335 P4-19 第二步：DUP_TRANSITION 改 False，過渡期重複信標示消失（主帥 09/23 題二A 兩步走；10/03 主帥貼心跳「排程準時連續 3 天」）
　・★09301945 心跳加寫 totalSent（雲端累計寄出封數）與 sentSince（起算日），供網頁滑鼠提示（主帥 2026/09/30 13:12 b：兩版心跳文字與運作邏輯統一；股票PRO 09301529 第九節③）；被取消的排程班不寫心跳，累計不重複
　・★09301845 甲案＋一天一次：排程加 11:30 首班（主帥 2026/09/30 18:36「好,採用你的建議,我選甲案。」）；排程班若本應執行日已有準時成功之排程班紀錄（schedOnTimeDates），本班一啟動即結束——不讀資料、不寄信、不寫心跳（主帥 09/30 18:45 2c「一天只要執行一次就好…第2個時段和第3個時段…自動取消不執行」）；手動 Run workflow 不受影響｜主帥截圖 09301818：延後 5.7～8.2 小時
　・★09280929 N-11：①當天已記的準時紀錄不因同日後續班次（深夜或失敗）被刪除 ②連續天數只算排程班（手動 Run workflow 不算，才能證明排程可靠）｜主帥 09/28 09:29 貼 Actions 紀錄「連續準時 3 天」含手動執行；GitHub 官方文件：預設環境變數每一步驟可讀、GITHUB_EVENT_NAME＝觸發事件名稱
　・★09280841 N-10：連續準時天數改從「本應執行日」往回數（原從日曆今天往回數，01:2x 備援班一寫入就成 0，網頁「滿 3 天可交付第二步」永遠等不到）｜本版 N-09 稽核模擬情境A（09/30 01:25 連續=0）；網頁 index 第 2725、2731 行讀 okStreak
　關鍵結論｜來源
　・★09262351 丁案：排程 15:30＋20:30 兩班；當天第一個準時（21:30 前）班次寄出，同日後續班次只寫心跳（同日去重）；心跳多寫 lastOnTimeAt 供網頁判斷「準時」｜主帥 2026/09/26 15:26「我採用你的建議,我選丁案。」
　・★09262351 起因：主帥截圖 09261508——GitHub 排程對本倉庫固定延後約 4.5～5 小時（#84～#87 08:00 班實際 12:24～12:42；#89～#91 20:30 班實際 01:20～01:25），20:30 班自 9/23 起從未準時｜截圖 09261422、09261508
　・★09250857 甲案：排程維持 20:30；落在睡眠時段而沒寄的提醒，下一次 20:30 補寄；心跳只算準時｜主帥 2026/09/25 08:57 後裁示「甲：維持20:30＋補寄＋心跳只算準時」
　・★09250857 起因：9/24 20:30 排程被 GitHub 延到 9/25 01:25 才跑，落在睡眠時段寄出 0 封、備份未寄｜主帥 09/25 08:57 回報網頁心跳列原文
　・排程改台灣 20:30｜主帥 2026/08/30 13:23「全面改成當天晚上 20:30」（ＡＭ１④）；本檔搭配 rental_notify(09230021).yml
　・重複的 4 種提醒交雲端寄｜主帥 2026/09/23 00:0x 題一 A
　・雲端心跳兩步走｜主帥 2026/09/23 00:0x 題二 A（同意新增心跳）
　・過渡期重複信標示｜主帥 2026/09/23 00:21 第3點
　・公開紀錄不印主旨｜鐵律ＡＪ２（kj-repository 為公開倉庫，Actions 紀錄不必登入即可看）
　・結算日只寄提醒、不自動結算｜主帥 2026/09/23 02:5x 裁示 P3-8 方案 A
　・奇數月結算日 15 日｜主帥 2026/09/21 21:17 第7點原話（對話紀錄檔 2026-09-21-19-24-00）
　・雲端每 15 天寄完整備份到主帥 Gmail｜主帥 2026/09/23 18:3x 回覆「21 選 Ａ」（本機備份程式未帶身分，主帥 18:18 無痕視窗測試證實讀不到）
　・實測｜改版記錄(09231830) 第十一章
★★★【推定清單】
　・★09250857 推定 GitHub 排程延遲不會連續兩天都落在睡眠時段 → ★09262351 已被推翻（連三班落在睡眠時段，補寄永遠等不到準時班次）→ 改由 15:30 班承接
　・★09262351 推定 GitHub 延後維持約 4.5～5 小時（15:30 班約 20:00～20:30 執行）→ 若延後縮短：信在 15:30 起寄出（非睡眠時段，無害）；若延後超過 6 小時：兩班皆落入睡眠時段，隔天第一個準時班次補寄（主旨【補寄】），網頁紅字提醒
　・★09301845 推定延後不超過約 10 小時（11:30 班約 17:10～19:40 執行）→ 若超過：三班皆落入睡眠時段，隔天第一個準時班次補寄，網頁紅字提醒；GitHub 官方文件載明排程事件可能延遲或被丟棄 → 丟班由下一班承接
　・★09250857 推定補寄時各提醒函式個別失敗只印警告（沿用原設計）→ 若為假或寄信失敗：該日補寄不重試，GitHub 紀錄可見警告
　・★10051623 推定心跳文件 GET 回 404＝尚無文件（首次執行），其餘非 200 皆為錯誤 → 若為假：首次執行被誤判為錯誤、該次心跳不寫（網頁 26 小時後紅字），寄信與結算不受影響
　・推定 Firestore 服務帳號可寫 artifacts/kj-rental/landlord/heartbeat（與 landlord/data 同集合）
　　→ 若為假：心跳寫入失敗，GitHub 紀錄印出警告，網頁 26 小時後紅色警示；寄信與結算不受影響
─────────────────────────────────────────────
嘉義房租 雲端通知（GitHub Actions 版）
─────────────────────────────────────────────
每日定時讀 Firestore 房東資料，用 Gmail 自動寄提醒給房東（筆電關機也收得到）：
  ① 房客租約到期前 45 天
  ② 定期維護到期前 30 天（廚房濾心／冷氣／洗衣機／水塔）
  ③ 每月預存提醒（每月 1 日，稅務備用金哥哥半額）
  ④ 帳單最後應繳日提醒（偶數月 14、19 日，若仍有緩收帳單）
  ⑤ 哥弟結算日提醒（奇數月 15 日、偶數月 20 日；由當天第一個準時排程班寄出（09301845 甲案）；★只寄提醒、不自動結算，結算一律在網頁完成）
  ⑥ ★09231830 雲端備份：距上次滿 15 天即把房東資料與登入紀錄寄到主帥 Gmail（附 JSON，可用網頁匯入還原）
★09230021：排程改每天台灣 20:30（ＡＭ１④）；每次執行寫「雲端心跳」到 landlord/heartbeat（網頁顯示）；
  過渡期（DUP_TRANSITION=True）①～④ 主旨與內文標示「過渡期重複信・正常」。
★09230308：通知三級分類（ＡＭ１⑦：急迫／次日有效／一般）：本程式所有信件皆屬【一般】，只在排程 20:30 寄；
  寄信入口 send_mail 只在 18:00～21:00 寄非急迫信（★01021129；手動執行只避開 21:30～07:30）；時段外執行只驗證讀取並寫心跳、不寄信（ＡＭ１①⑥⑦）。
★09262351 丁案：排程 15:30＋20:30 兩班（GitHub 固定延後約 4.5～5 小時，15:30 班約 20:00～20:30 執行）；當天第一個準時班次寄出，同日後續班次只寫心跳（同日去重）。
★09301845 甲案：排程 11:30＋15:30＋20:30 三班；當天第一個準時排程班完成後，其餘排程班一啟動即結束（不寫心跳；主帥 09/30 18:45 2c）。
★09230308：⑤ 改為只寄結算日提醒（主帥 2026/09/23 裁示 P3-8 方案 A）：雲端不再自動標記已結算、不寫結算單，避免與網頁三桶重複結算；
  奇數月結算日改 15 日（主帥 2026/09/21 21:17：「網路費帳單13日中華電信公司就寄電子帳單出來,就算再拖個2天緩衝期…算9/15好了」）。

依賴：pip install google-auth requests
Secrets：GMAIL_ACCOUNT / GMAIL_PASSWORD（應用程式密碼）/ FIREBASE_SERVICE_KEY / NOTIFY_TO(可選)
"""
import os, json, smtplib, calendar
from datetime import datetime, timezone, timedelta
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.header import Header

PROJECT_ID = 'kj-wealth-manager'
APP_ID     = 'kj-rental'
DOC_PATH   = f'artifacts/{APP_ID}/landlord/data'

ROOMS = ['3F前','3F後','4F前','4F後','5F前']
RL = {'3F前':'3樓前','3F後':'3樓後','4F前':'4樓前','4F後':'4樓後','5F前':'5樓前'}

MAINTENANCE_LABELS = {
    'filter': '廚房濾心', 'ac': '冷氣清洗(3台)',
    'washer': '洗衣機清洗', 'tank': '水塔清洗+水管',
}

LEASE_MILESTONES = {45, 30, 21, 14, 7, 3, 1, 0}
MAINT_MILESTONES = {30, 14, 7, 3, 1, 0}
BILL_DUE_DAYS    = {14, 19}   # 偶數月這幾天提醒未收帳單（最後應繳日 19）

GMAIL_ACCOUNT  = os.environ.get('GMAIL_ACCOUNT', '').strip()
GMAIL_PASSWORD = os.environ.get('GMAIL_PASSWORD', '').strip()
NOTIFY_TO      = os.environ.get('NOTIFY_TO', '').strip() or GMAIL_ACCOUNT

SCRIPT_VERSION = '01021129'   # 鐵律AA：全檔唯一版本識別處，須＝檔名括號時間戳（★10051623 丙-1：註解自下一行歸位）
EVENT = os.environ.get('GITHUB_EVENT_NAME', '')   # ★09280929 N-11：GitHub 預設環境變數（schedule＝排程班；workflow_dispatch＝手動 Run workflow；本機執行為空）
DISPATCH_CRON = os.environ.get('DISPATCH_CRON', '').strip()   # ★12142359 甲＋案：房租 Apps Script 準時觸發帶入之排程字串（手動 Run workflow 為空）
SCHEDULED = (EVENT == 'schedule') or (EVENT == 'workflow_dispatch' and bool(DISPATCH_CRON))   # ★09280929 N-11 排程班判定；★12142359 準時觸發（帶 cron）視同排程班
LOGIN_PATH = f'artifacts/{APP_ID}/loginLog/data'   # ★09231830 雲端備份一併寄登入紀錄
BACKUP_EVERY_DAYS = 15   # ★09231830 主帥 09/23 選Ａ：雲端每 15 天把完整備份寄到主帥 Gmail（取代從未成功的本機備份程式）
HB_PATH = f'artifacts/{APP_ID}/landlord/heartbeat'   # ★雲端心跳：獨立文件，只有本程式寫、網頁只讀
TW = timezone(timedelta(hours=8))


def _now_tw():
    """★10051623 甲-1：各提醒函式的 today 一律用台灣時間（naive，供與 strptime 結果相減）；原 datetime.now 無時區參數，取雲端主機（UTC）時間，台灣 07:30～08:00 執行會差一天"""
    return datetime.now(TW).replace(tzinfo=None)
KIND_URGENT, KIND_NEXT_DAY, KIND_NORMAL = '急迫', '次日有效', '一般'   # ★通知三級分類（ＡＭ１⑦）；本程式信件皆為一般


def in_quiet_hours(now=None):
    """睡眠時段＝台灣 21:30～次日 07:30（ＡＭ１①）"""
    t = (now or datetime.now(TW)).astimezone(TW)
    m = t.hour * 60 + t.minute
    return m >= 21 * 60 + 30 or m < 7 * 60 + 30


# ★01021129 主帥 2027/01/02 05:27「晚餐時段18:00~21:00收到gmail通知信」：排程班只在這個時段寄；MANUAL＝主帥自己按 Run workflow（或本機執行）
MANUAL = not SCHEDULED
WIN_FROM, WIN_RUN_END, WIN_TO = 18 * 60, 20 * 60 + 55, 21 * 60


def in_send_window(now=None, end=WIN_TO):
    """晚上 18:00～21:00（台灣）"""
    t = (now or datetime.now(TW)).astimezone(TW)
    return WIN_FROM <= t.hour * 60 + t.minute < end


def mail_allowed(kind, now=None):
    if kind == KIND_URGENT: return True
    return (not in_quiet_hours(now)) if MANUAL else in_send_window(now)


class QuietSkip(Exception):
    """睡眠時段不寄非急迫信（寄信入口攔截，ＡＭ１⑥⑦）；呼叫端既有 except 會接住，不會被記成已寄"""


_SUBJ_PREFIX = ''   # ★09250857 補寄時加在主旨前（例：【補寄：9/24 排程延遲】）

DUP_TRANSITION = False   # ★10032335 P4-19 第二步：過渡期結束（主帥 10/03 心跳「排程準時連續 3 天」）


def dup_head(src):
    return f'【過渡期重複信・正常｜{src}寄】' if DUP_TRANSITION else ''


def dup_foot(src):
    return ('\n\n──────────\n★這是【過渡期的重複信】，屬正常，不是程式壞掉，不必找 AI 修。\n・原因：2026/09/23 起，雲端通知改為每天 20:30 寄出，並加裝「雲端心跳」（每次執行都在雲端留下紀錄）。依鐵律ＡＭ１２，必須先確認雲端連續 3 天正常，網頁才能停寄，所以驗收期間同一類提醒會收到兩封：一封【網頁寄】、一封【雲端寄】。\n・本信由：【' + src + '】寄出。\n・何時結束：房租網頁「🏠 房客管理」頁最上方顯示「雲端已連續 3 天正常」後，AI 會交付第二步，之後只剩雲端一封（改版記錄待辦 P3-19）。') if DUP_TRANSITION else ''


def firestore_decode(v):
    if 'stringValue'  in v: return v['stringValue']
    if 'integerValue' in v: return int(v['integerValue'])
    if 'doubleValue'  in v: return v['doubleValue']
    if 'booleanValue' in v: return v['booleanValue']
    if 'nullValue'    in v: return None
    if 'timestampValue' in v: return v['timestampValue']
    if 'mapValue'   in v: return {k: firestore_decode(x) for k, x in v['mapValue'].get('fields', {}).items()}
    if 'arrayValue' in v: return [firestore_decode(x) for x in v['arrayValue'].get('values', [])]
    return None


def add_months(d, n):
    m = d.month - 1 + int(n)
    y = d.year + m // 12
    m = m % 12 + 1
    day = min(d.day, calendar.monthrange(y, m)[1])
    return d.replace(year=y, month=m, day=day)


def load_db():
    import requests
    from google.oauth2 import service_account
    from google.auth.transport.requests import Request
    key_json = os.environ.get('FIREBASE_SERVICE_KEY', '')
    if not key_json:
        raise RuntimeError('缺少 FIREBASE_SERVICE_KEY')
    creds = service_account.Credentials.from_service_account_info(
        json.loads(key_json), scopes=['https://www.googleapis.com/auth/datastore'])
    creds.refresh(Request())
    url = (f'https://firestore.googleapis.com/v1/projects/{PROJECT_ID}'
           f'/databases/(default)/documents/{DOC_PATH}')
    r = requests.get(url, headers={'Authorization': f'Bearer {creds.token}'}, timeout=30)
    r.raise_for_status()
    return {k: firestore_decode(x) for k, x in r.json().get('fields', {}).items()}



def firestore_encode(v):
    if v is None: return {'nullValue': None}
    if isinstance(v, bool): return {'booleanValue': v}
    if isinstance(v, int): return {'integerValue': str(v)}
    if isinstance(v, float): return {'doubleValue': v}
    if isinstance(v, str): return {'stringValue': v}
    if isinstance(v, dict): return {'mapValue': {'fields': {k: firestore_encode(x) for k, x in v.items()}}}
    if isinstance(v, (list, tuple)): return {'arrayValue': {'values': [firestore_encode(x) for x in v]}}
    return {'stringValue': str(v)}


def save_fields(fields: dict):
    """把指定欄位寫回 Firestore（只更新這些欄位，其餘不動）"""
    import requests
    from google.oauth2 import service_account
    from google.auth.transport.requests import Request
    creds = service_account.Credentials.from_service_account_info(
        json.loads(os.environ.get('FIREBASE_SERVICE_KEY', '')),
        scopes=['https://www.googleapis.com/auth/datastore'])
    creds.refresh(Request())
    mask = '&'.join(f'updateMask.fieldPaths={k}' for k in fields)
    url = (f'https://firestore.googleapis.com/v1/projects/{PROJECT_ID}'
           f'/databases/(default)/documents/{DOC_PATH}?{mask}')
    body = {'fields': {k: firestore_encode(v) for k, v in fields.items()}}
    r = requests.patch(url, headers={'Authorization': f'Bearer {creds.token}'}, json=body, timeout=30)
    r.raise_for_status()
    print(f'  💾 已寫回 Firestore：{", ".join(fields)}')


def send_mail(subject, body, to=None, kind=KIND_NORMAL):
    if not mail_allowed(kind):
        raise QuietSkip(f'不在 18:00～21:00，不寄（{kind}通知，ＡＭ１）')
    msg = MIMEText(body, 'plain', 'utf-8')
    msg['Subject'] = Header(_SUBJ_PREFIX + subject, 'utf-8')
    msg['From'] = GMAIL_ACCOUNT
    msg['To']   = to or NOTIFY_TO
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=30) as s:
        s.login(GMAIL_ACCOUNT, GMAIL_PASSWORD)
        s.sendmail(GMAIL_ACCOUNT, [to or NOTIFY_TO], msg.as_string())
    # ★09230021 待辦 P4-15（鐵律ＡＪ２）：公開倉庫的 Actions 執行紀錄任何人都看得到，主旨含房客姓名與金額 →
    #   預設只印封數；除錯時在 workflow 設環境變數 DEBUG_LOG=1 才印主旨，查完須改回
    print(f'  ✅ 已寄出：{subject}' if os.environ.get('DEBUG_LOG') == '1' else '  ✅ 已寄出 1 封（主旨含個資，公開紀錄不印；設 DEBUG_LOG=1 可看）')


def check_lease(db, today=None):
    """① 房客租約到期前 45 天"""
    tenants = db.get('tenants') or {}
    today = today or _now_tw()   # ★10051623 甲-1
    sent = 0
    for r in ROOMS:
        t = tenants.get(r)
        if not t or t.get('status') == 'vacant':
            continue
        name = (t.get('name') or '').strip()
        expiry = (t.get('expiry') or '').strip()
        if not name or not expiry:
            continue
        try:
            exp = datetime.strptime(expiry[:10], '%Y-%m-%d')
        except ValueError:
            continue
        days = (exp.date() - today.date()).days
        if days not in LEASE_MILESTONES:
            continue
        intent = t.get('renewalIntent')
        act = ('房客已表達續約意願，請準備續約契約。' if intent == 'yes'
               else '房客已表達不續約，請準備退租點交與押金退還。' if intent == 'no'
               else '房客續約意願未定，請及早確認並安排續約或退租點交。')
        left = '今天到期' if days == 0 else f'還有 {days} 天'
        body = (f'{RL.get(r, r)}　{name}\n租約到期日：{expiry}（{left}）\n\n{act}\n\n'
                f'—— 嘉義房租雲端通知（到期前 45 天起，於 45/30/21/14/7/3/1 天自動提醒）')
        try:
            send_mail(dup_head('雲端') + f'📅 契約到期提醒：{RL.get(r, r)} {name}（{left}）', body + dup_foot('雲端')); sent += 1
        except Exception as e:
            print(f'  ⚠️ 契約寄送失敗 {r}: {e}')
    return sent


def check_maintenance(db, today=None):
    """② 定期維護到期前 30 天"""
    recs = db.get('maintenanceRecords') or []
    today = today or _now_tw()   # ★10051623 甲-1
    sent = 0
    for r in recs:
        last = (r.get('lastDate') or '').strip()
        if not last:
            continue
        try:
            ld = datetime.strptime(last[:10], '%Y-%m-%d')
        except ValueError:
            continue
        cycle = int(r.get('cycle') or 24)
        nxt = add_months(ld, cycle)
        days = (nxt.date() - today.date()).days
        if days not in MAINT_MILESTONES:
            continue
        lbl = MAINTENANCE_LABELS.get(r.get('type', ''), r.get('type', ''))
        left = '今天到期' if days == 0 else f'還有 {days} 天'
        body = (f'維護項目：{lbl}\n上次維護：{last}（週期 {cycle} 個月）\n'
                f'預計到期：{nxt.strftime("%Y-%m-%d")}（{left}）\n\n請提前安排廠商。\n\n'
                f'—— 嘉義房租雲端通知（到期前 30 天起，於 30/14/7/3/1 天自動提醒）')
        try:
            send_mail(dup_head('雲端') + f'🔧 維護到期提醒：{lbl}（{left}）', body + dup_foot('雲端')); sent += 1
        except Exception as e:
            print(f'  ⚠️ 維護寄送失敗: {e}')
    return sent


def check_reserve(db, today=None):
    """③ 每月預存提醒（每月 1 日，稅務備用金哥哥半額）"""
    today = today or _now_tw()   # ★10051623 甲-1
    if today.day != 1:
        return 0
    tr = db.get('taxRecords') or {}
    house = float((tr.get('houseTax') or {}).get('amount') or 0)
    land  = float((tr.get('landTax')  or {}).get('amount') or 0)
    half = round((house + land) / 12 / 2)
    if half <= 0:
        return 0
    body = (f'本月請預存稅務備用金（哥哥半額）約 NT${half}。\n'
            f'（房屋稅 {round(house)}＋地價稅 {round(land)}，全年 ÷12 ÷2）\n\n'
            f'房屋稅每年 5 月、地價稅每年 11 月各繳一次；每月預存到期不慌。\n\n'
            f'—— 嘉義房租雲端通知（每月 1 日提醒）')
    try:
        send_mail(dup_head('雲端') + f'💰 每月預存提醒：稅務備用金約 NT${half}', body + dup_foot('雲端')); return 1
    except Exception as e:
        print(f'  ⚠️ 預存寄送失敗: {e}'); return 0


def check_bill_deadline(db, today=None):
    """④ 帳單最後應繳日提醒（偶數月 14、19 日，若仍有緩收帳單）"""
    today = today or _now_tw()   # ★10051623 甲-1
    if today.month % 2 != 0 or today.day not in BILL_DUE_DAYS:
        return 0
    pending = [b for b in (db.get('utilBills') or []) if b.get('deferred')]
    if not pending:
        return 0
    lines = '\n'.join(f'・{b.get("period","")} 期（{b.get("dateStart","")}～{b.get("dateEnd","")}）'
                      for b in pending)
    body = (f'下列水電帳單仍有房客未繳（緩收中），最後應繳日 {today.month}/19：\n\n{lines}\n\n'
            f'請提醒房客於 {today.month}/19 前完成郵局轉帳，避免逾期被台電／台水／瓦斯併入下期。\n\n'
            f'—— 嘉義房租雲端通知（偶數月 14、19 日提醒）')
    try:
        send_mail(dup_head('雲端') + f'⏰ 帳單最後應繳日 {today.month}/19 將至，仍有未收帳單', body + dup_foot('雲端')); return 1
    except Exception as e:
        print(f'  ⚠️ 帳單提醒寄送失敗: {e}'); return 0



# ═══════════ ⑤ 哥弟結算通知（動態結算日） ═══════════

def _month_list(a, b):
    """a..b（含）月份字串清單，如 202603..202607"""
    y, m = int(a[:4]), int(a[4:])
    out = []
    while y * 100 + m <= int(b):
        out.append(f'{y}{m:02d}')
        m += 1
        if m > 12: m = 1; y += 1
    return out


def unsettled_net_months(db, today):
    base = str(db.get('settleBaseMonth') or db.get('netBaseMonth') or '202603')  # 結算起算月（房租/水電/網路共用）
    # ★計算日期判定：網路費每月 13 日出帳、25 日扣款。
    #   今天若還沒到出帳日 → 本月尚未發生，不納入（避免多算弟一期）。
    bill_day = int(db.get('netBillDay') or 13)
    _y, _m = today.year, today.month
    if today.day < bill_day:
        _m -= 1
        if _m < 1:
            _m = 12; _y -= 1
    cur = f'{_y}{_m:02d}'
    done = set(str(x) for x in (db.get('netSettledMonths') or []))
    return [m for m in _month_list(base, cur) if m not in done]


def _rent_days(db):
    """在租房客的契約收租日清單"""
    out = []
    for r, t in (db.get('tenants') or {}).items():
        if not t or t.get('status') == 'vacant' or not t.get('name'):
            continue
        d = int(t.get('rentDay') or 0)
        if d:
            out.append(d)
    return out


def settle_days(db, today):
    """回傳 (早鳥結算日, 最終結算日)；自動辨別大小月"""
    y, m = today.year, today.month
    last = calendar.monthrange(y, m)[1]          # 大小月：31/30/29/28
    cost_day = 19 if m % 2 == 0 else 13          # 費用確定日：網路13；偶數月水電19
    # ★09230308 奇數月＋2 天緩衝（中華電信電子帳單不一定準時 13 日寄，主帥 09/21 21:17）；偶數月維持＋1
    early = min(cost_day + (1 if m % 2 == 0 else 2), last)   # 奇數月15 / 偶數月20
    rds = _rent_days(db)
    late = min((max(rds) if rds else 1) + 1, last)   # 最後一位房客收租日+1，壓月底
    return early, max(late, early)


def calc_settle(db, today):
    """只計『未標記已結算』的項目 → 徹底避免重複計算"""
    base  = str(db.get('settleBaseMonth') or db.get('netBaseMonth') or '202603')  # 房租／網路
    bbase = str(db.get('billBaseMonth') or '202602')                              # 水電帳單／公共電費
    # ★兩者不可共用：水電帳單「期別」與網路費「月份」編號基準不同
    rent = 0; lines = []; unpaid = []; periods = []
    pause_keys = []
    for k, p in (db.get('rentPause') or {}).items():
        if p.get('settledTo') and not p.get('bxSettled'):
            amt = int(p.get('settledAmount') or 0)
            rent += amt; pause_keys.append(k); periods.append(str(p.get('settledTo') or ''))
            _tn = (db.get('tenants') or {}).get(p.get('room'), {}).get('name') or ''
            _ms = _month_list(str(p.get('from') or ''), str(p.get('settledTo') or '')) if p.get('from') else []
            lines.append(f"・{RL.get(p.get('room'), p.get('room'))}{('・'+_tn) if _tn else ''} 併收 {len(_ms)} 期（{p.get('from')}～{p.get('settledTo')}）共 {amt:,}")
    rec_idx = []
    for i, rec in enumerate(db.get('rentRecords') or []):
        if rec.get('bxSettled') or str(rec.get('period') or '') < base:
            continue   # ★抓「所有未結算」收租，不再只抓本月
        got = False
        for room, pay in (rec.get('payments') or {}).items():
            amt = int(pay.get('amount') or 0)
            if amt <= 0: continue
            if pay.get('paid'):
                rent += amt; got = True
                periods.append(str(rec.get('period') or ''))
                _tn = (db.get('tenants') or {}).get(room, {}).get('name') or ''
                lines.append(f"・{RL.get(room, room)}{('・'+_tn) if _tn else ''} {rec.get('period')} 房租 {amt:,}")
            else:
                unpaid.append(f'{RL.get(room, room)}（應收 {amt:,}）')
        if got: rec_idx.append(i)
    rent_bro = rent // 2

    adv = odd = pub_bro = pub_big = 0
    bill_idx = []
    unassigned = []; pub_lines = []
    for i, b in enumerate(db.get('utilBills') or []):
        if b.get('bxSettled') or str(b.get('period') or '') < bbase: continue
        if not b.get('utilPaidBy') and int(b.get('n14') or 0) > 0:
            unassigned.append(str(b.get('period') or ''))
        periods.append(str(b.get('period') or ''))
        used = False
        if int(b.get('n9') or 0) or int(b.get('pubBro') or 0) or int(b.get('pubBig') or 0) or int(b.get('n14') or 0):
            used = True
        odd     += int(b.get('n9') or 0)
        _pp = str(b.get('period') or '')
        if int(b.get('pubBro') or 0) > 0:
            pub_lines.append((_pp, f"・{_pp} 期：你代墊 {int(b.get('pubBro')):,}"))
        if int(b.get('pubBig') or 0) > 0:
            pub_lines.append((_pp, f"・{_pp} 期：我代墊 {int(b.get('pubBig')):,}"))
        pub_bro += int(b.get('pubBro') or 0)
        pub_big += int(b.get('pubBig') or 0)
        if b.get('utilPaidBy') == '弟':          # ★只算「明示弟先付」，不再預設弟
            adv += int(b.get('n14') or 0)
        if used: bill_idx.append(i)
    odd_bro = odd // 2 if (db.get('bsOddOwner') == 'half') else 0
    # 哥已還弟的水電代墊：優先取自「轉帳給弟紀錄簿」（水電代墊且尚未納入結算者）
    _bts = [t for t in (db.get('broTransfers') or [])
            if not t.get('settled') and (t.get('kind') or '') == '水電代墊']
    bt_ids = [str(t.get('id')) for t in _bts]
    if _bts:
        paid_back = sum(int(t.get('amount') or 0) for t in _bts)
        _last = max((str(t.get('date') or '') for t in _bts), default='')
        _pp = _last.split('-')
        paid_date = f'{int(_pp[1])}/{int(_pp[2])}' if len(_pp) == 3 else _last
    else:
        paid_back = int(db.get('bsPaidBack') or 0)
        paid_date = (db.get('bsPaidDate') or '').strip()
    util_to_bro = adv - odd_bro - paid_back
    pub_to_bro = pub_bro - ((pub_bro + pub_big) // 2)

    fee = int(db.get('defaultNetFee') or 1409)
    nm = unsettled_net_months(db, today)
    net = fee * len(nm)
    net_bro = net // 2

    common_to_bro = 0; clines = []; com_idx = []
    for i, c in enumerate(db.get('bsCommonCosts') or []):
        if c.get('settled'): continue
        amt = int(c.get('amount') or 0); payer = c.get('payer') or '哥'
        common_to_bro += (amt if payer == '弟' else 0) - amt // 2
        _d = str(c.get('date') or ''); _s = str(c.get('desc') or '')
        _pre = (_d + ' ') if (_d and not _s.startswith(_d)) else ''
        clines.append(f"・{_pre}{_s} ${amt:,}（{'我付' if payer=='哥' else '你付'}，各半 {amt//2:,}）")
        com_idx.append(i)

    transfer = rent_bro + util_to_bro - net_bro + pub_to_bro + common_to_bro
    periods.extend([str(x) for x in nm])
    maxp = max([x for x in periods if x], default='')
    cutoff = ''
    if len(maxp) == 6 and maxp.isdigit():
        _y, _m = int(maxp[:4]), int(maxp[4:])
        cutoff = f'{_y}年{_m}/{calendar.monthrange(_y, _m)[1]}'
    pub_lines.sort(key=lambda x: x[0])
    return dict(cutoff=cutoff, unassigned=unassigned, pub_lines=[t for _, t in pub_lines],
                paid_date=paid_date, bt_ids=bt_ids,
                rent=rent, rent_bro=rent_bro, lines=lines, unpaid=unpaid,
                adv=adv, odd_bro=odd_bro, paid_back=paid_back, util_to_bro=util_to_bro,
                pub_bro=pub_bro, pub_big=pub_big, pub_to_bro=pub_to_bro,
                fee=fee, net_months=nm, net=net, net_bro=net_bro,
                clines=clines, common_to_bro=common_to_bro, transfer=transfer,
                pause_keys=pause_keys, rec_idx=rec_idx, bill_idx=bill_idx, com_idx=com_idx)


def mark_settled(db, c, today):
    """寄信成功後：自動標記已結算 + 存結算單（可在網頁撤銷）"""
    bills = db.get('utilBills') or []
    for i in c['bill_idx']: bills[i]['bxSettled'] = True
    common = db.get('bsCommonCosts') or []
    for i in c['com_idx']: common[i]['settled'] = True
    pause = db.get('rentPause') or {}
    for k in c['pause_keys']: pause[k]['bxSettled'] = True
    recs = db.get('rentRecords') or []
    for i in c['rec_idx']: recs[i]['bxSettled'] = True
    bts = db.get('broTransfers') or []
    _ids = set(c.get('bt_ids') or [])
    for t in bts:
        if str(t.get('id')) in _ids:
            t['settled'] = True
    done = [str(x) for x in (db.get('netSettledMonths') or [])] + c['net_months']
    sett = db.get('settlements') or []
    sett.append({
        'id': f"{today.strftime('%Y%m%d%H%M%S')}",
        'at': today.isoformat(timespec='seconds'),
        'transfer': int(c['transfer']),
        'rent': int(c['rent']), 'adv': int(c['adv']), 'net': int(c['net']),
        'netMonths': c['net_months'],
        'billIdx': c['bill_idx'], 'comIdx': c['com_idx'],
        'pauseKeys': c['pause_keys'], 'recIdx': c['rec_idx'],
        'btIds': c.get('bt_ids') or [],
        'confirmed': False,
    })
    save_fields({'utilBills': bills, 'bsCommonCosts': common, 'rentPause': pause,
                 'rentRecords': recs, 'netSettledMonths': done, 'settlements': sett,
                 'broTransfers': bts})


def util_unpaid(db):
    """★12232306 Ｃ-150：未與弟結算的水電帳單中，還沒收到錢的房客（「已收」旗標與收款日期都有才算收到）→ [(期別, [房名…])]"""
    bbase = str(db.get('billBaseMonth') or '202602'); out = []
    for b in db.get('utilBills') or []:
        if b.get('bxSettled') or str(b.get('period') or '') < bbase: continue
        rc = b.get('roomCollect') or {}
        rooms = [RL.get(r, r) for r, u in sorted((b.get('rooms') or {}).items())
                 if '房東' not in r and int((u or {}).get('total') or 0) > 0
                 and not ((rc.get(r) or {}).get('paid') and (rc.get(r) or {}).get('date'))]
        if rooms: out.append((str(b.get('period') or ''), rooms))
    return sorted(out)


def settle_state(db, today):
    """★12232306 Ｃ-150、Ｃ-151：結算日當天的狀態 → (狀態, 內容)；done 已結算／nobill 本期帳單未存檔／unpaid 房客未轉帳／ready 可結算"""
    ym = f'{today.year}{today.month:02d}'
    bill = next((b for b in (db.get('utilBills') or []) if str(b.get('period') or '') == ym), None)
    st = next((s for s in reversed(db.get('settlements') or []) if ym in [str(x) for x in (s.get('netMonths') or [])]), None)
    if st and (bill is None or bill.get('bxSettled')):
        tr = next((x for x in (db.get('broTransfers') or []) if str(x.get('autoFrom') or '') == str(st.get('id'))), {})
        return 'done', f"{tr.get('date') or str(st.get('at') or '')[:10]} 已轉帳給弟 {int(tr.get('amount') or st.get('transfer') or 0):,} 元"
    un = util_unpaid(db)
    if un:
        return 'unpaid', '\n'.join(f"・{p} 期：{'、'.join(r)}" for p, r in un)
    if today.month % 2 == 0 and bill is None:
        return 'nobill', f'・{ym} 期水電帳單還沒有在網頁存檔'
    return 'ready', ''


def check_monthly_settle(db, today=None):
    """⑤ 哥弟結算日提醒（★09230308 主帥裁示 P3-8 方案 A：只寄提醒、不自動結算、不寫結算單）
    結算日＝奇數月 15 日／偶數月 20 日（若最後一位房客收租日＋1 更晚，取較晚者）。
    ★舊版在此計算金額並呼叫 mark_settled 自動標記已結算，會寫出網頁無法撤銷的舊格式結算單，
      且與網頁「房東課（哥弟結算）」重複結算 → 停用；calc_settle／mark_settled 保留供待辦 P3-21 驗證用，本函式不再呼叫。"""
    today = today or _now_tw()   # ★10051623 甲-1
    early, late = settle_days(db, today)
    if today.day != late:
        return 0
    odd = (today.month % 2 == 1)
    what = ('本月為奇數月：只有網路費（中華電信每月 13 日寄電子帳單，已過 2 天緩衝）。' if odd
            else '本月為偶數月：含水、電、瓦斯帳單（台電、台水、瓦斯最後應繳日 19 日已過）。')
    state, info = settle_state(db, today)   # ★12232306 Ｃ-150、Ｃ-151
    ymt = f'{today.year}年{today.month}月'
    if state != 'ready':
        subj, msg = {
            'done': (f'✅ 哥弟結算已完成（{ymt}）：不用再轉帳給弟', f'{info}。\n本月不用再結算，也不用再轉帳。'),
            'unpaid': (f'⏸️ 今天是哥弟結算日（{ymt}）：房客還沒轉帳水電費，先不要轉帳給弟',
                       f'下列房客的水電費還沒登記收款：\n{info}\n\n請先等房客轉帳，並在網頁【水電帳單】→ 歷史帳單按【已收款】登記；都收到後，再寄通知信、轉帳給弟。'),
            'nobill': (f'⏸️ 今天是哥弟結算日（{ymt}）：本期水電帳單還沒存檔，先不要轉帳給弟',
                       f'{info}\n\n順序：存水電帳單 → Line 通知房客 → 房客轉帳 → 寄通知信、轉帳給弟。'),
        }[state]
        try:
            send_mail(subj, f'今天（{today.month}/{today.day}）是哥弟結算日。\n\n{msg}\n\n—— 嘉義房租雲端通知（奇數月 15 日、偶數月 20 日提醒）'); return 1
        except Exception as e:
            print(f'  ⚠️ 結算日提醒寄送失敗: {e}'); return 0
    body = (f'今天（{today.month}/{today.day}）是哥弟結算日。\n{what}\n\n'
            '請開啟房租網頁 → 🔑 房東專區 → 房東課（哥弟結算）→ 按「自動套入」，\n'
            '產生給弟的通知信與轉帳金額，確認後儘快轉帳給弟。\n\n'
            '★雲端不再自動結算、不會自動標記已結算（主帥 2026/09/23 裁示），結算一律在網頁完成，避免重複結算。\n\n'
            '—— 嘉義房租雲端通知（奇數月 15 日、偶數月 20 日提醒；由當天第一個準時排程班寄出，實際時間依 GitHub 排程延後而定）')
    try:
        send_mail(f'💵 今天是哥弟結算日（{today.year}年{today.month}月）：請到網頁結算並轉帳給弟', body)
        return 1
    except Exception as e:
        print(f'  ⚠️ 結算日提醒寄送失敗: {e}'); return 0

def intended_date(now):
    """★09250857 排程本應執行的日期：★01021129 排程班只有 20:30，18:00 前執行者屬前一天的班次（原為 07:30 前）"""
    return (now - timedelta(days=1)).date() if now.hour * 60 + now.minute < WIN_FROM else now.date()

def skip_if_done(hb, now, scheduled):
    """★09301845 一天只執行一次（主帥 09/30 18:45 2c）：排程班且本應執行日已在 schedOnTimeDates（已有準時成功之排程班）→ True＝本班取消"""
    return bool(scheduled and hb and intended_date(now).strftime('%Y-%m-%d') in (hb.get('schedOnTimeDates') or []))


def plan_catchup(hb, now, on_time):
    """★09250857 甲案：回傳（保留的 missedDates, 本次要補寄的日期）。
    睡眠時段執行 → 記下本應執行的日期（該日若已有準時執行則不記）；準時執行 → 補寄早於今天的漏寄日。"""
    ontd = set(hb.get('onTimeDates') or [])
    missed = [d for d in (hb.get('missedDates') or []) if d not in ontd]
    if not on_time:
        s = intended_date(now).strftime('%Y-%m-%d')
        if s not in ontd and s not in missed:
            missed.append(s)
        return missed[-10:], []
    today = now.strftime('%Y-%m-%d')
    return [d for d in missed if d >= today], sorted(d for d in missed if d < today)


def hb_dates(old, now, ok, on_time, scheduled=True):
    """★09250857 心跳只算準時：只有 21:30 前成功跑完的日子列入 onTimeDates／okDates
    ★09280929 N-11：①當天已記者不因同日後續班次被刪除 ②連續天數改由 schedOnTimeDates（只收排程班）計算
    ★10051623 丙-4：各日期清單只保留最近 10 筆，連續天數最多算到 10，網頁最多顯示 10 天"""
    today = now.strftime('%Y-%m-%d')
    def _keep(key, cond):
        prev = list(old.get(key) or [])
        return ([d for d in prev if d != today] + ([today] if (cond or today in prev) else []))[-10:]
    dates = _keep('onTimeDates', ok and on_time)
    sdates = _keep('schedOnTimeDates', ok and on_time and scheduled)
    streak = 0; d = intended_date(now)   # ★09280841 N-10：原為 now.date()，07:30 前執行者屬前一天班次
    while d.strftime('%Y-%m-%d') in sdates:
        streak += 1; d = d - timedelta(days=1)
    return dates, streak, sdates


def run_checks(db, day=None):
    return dict(lease=check_lease(db, day), maint=check_maintenance(db, day), reserve=check_reserve(db, day),
                bill=check_bill_deadline(db, day), settle=check_monthly_settle(db, day))


def _get_doc(path):
    """以服務帳號讀 Firestore 文件；404 回傳 None"""
    import requests
    url = f'https://firestore.googleapis.com/v1/projects/{PROJECT_ID}/databases/(default)/documents/{path}'
    r = requests.get(url, headers={'Authorization': f'Bearer {_token()}'}, timeout=30)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    return {k: firestore_decode(x) for k, x in r.json().get('fields', {}).items()}


def send_mail_files(subject, body, files, kind=KIND_NORMAL):
    """寄附檔信（files＝[(檔名, bytes)]）；寄信入口同 send_mail，睡眠時段攔截非急迫信"""
    if not mail_allowed(kind):
        raise QuietSkip(f'不在 18:00～21:00，不寄（{kind}通知，ＡＭ１）')
    msg = MIMEMultipart()
    msg['Subject'] = Header(subject, 'utf-8')
    msg['From'] = GMAIL_ACCOUNT
    msg['To'] = NOTIFY_TO
    msg.attach(MIMEText(body, 'plain', 'utf-8'))
    for fname, data in files:
        part = MIMEApplication(data, _subtype='json')
        part.add_header('Content-Disposition', 'attachment', filename=('utf-8', '', fname))
        msg.attach(part)
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, timeout=60) as s:
        s.login(GMAIL_ACCOUNT, GMAIL_PASSWORD)
        s.sendmail(GMAIL_ACCOUNT, [NOTIFY_TO], msg.as_string())
    # ★ＡＪ２：公開紀錄只印大小，不印內容
    print(f'  ✅ 已寄出雲端備份（附檔 {len(files)} 個，共 {sum(len(d) for _, d in files) // 1024} KB）')


def backup_if_due(db, last_backup_at):
    """⑥ 雲端備份：距上次滿 BACKUP_EVERY_DAYS 天才寄；回傳（寄出封數, 本次備份時間或 None）。
    寄信失敗會往外丟 → 本次執行標為失敗、心跳顯示錯誤、隔天自動重試（ＡＭ６０）。"""
    now = datetime.now(TW)
    if last_backup_at:
        try:
            last = datetime.fromisoformat(str(last_backup_at))
            if (now - last).days < BACKUP_EVERY_DAYS:
                return 0, None
        except ValueError:
            pass
    stamp = now.strftime('%Y%m%d_%H%M')
    main = dict(db); main['_backupAt'] = now.strftime('%Y/%m/%d %H:%M:%S'); main['_backupBy'] = f'雲端 rental_cloud_notify {SCRIPT_VERSION}'
    note = ''
    try:
        lg = _get_doc(LOGIN_PATH)
        if lg is not None and isinstance(lg.get('log'), list):
            main['loginLog'] = lg['log']   # ★12131818 即時登入紀錄併入主檔、只寄一檔（主帥 2026/12/13 18:18 第 2 點）
    except Exception as e:
        note = f'\n★登入紀錄本次讀取失敗（{type(e).__name__}），附檔內登入紀錄為網頁上次存檔時的副本；主資料不受影響。'
    files = [(f'科蓁房租備份_{stamp}_雲端.json', json.dumps(main, ensure_ascii=False, indent=2).encode('utf-8'))]
    nxt = (now + timedelta(days=BACKUP_EVERY_DAYS)).strftime('%m/%d')
    # ★12301526 主帥 12/30 15:26 第 2 點：主旨與第一段提醒不用上傳首頁、不用告訴 AI
    body = ('★附檔存到筆電資料夾「雲端版gmail每15天自動備份(嘉義房租版)」就好。\n★不用上傳到專案版首頁，也不用告訴 AI。\n'
            '（網頁資料有改過時，照舊上傳您在網頁按【⬇ 匯出完整備份（JSON）】匯出的那一份，不是這封信的附檔。）\n\n'
            f'嘉義房租雲端完整備份（每 {BACKUP_EVERY_DAYS} 天自動寄出）\n\n'
            f'附檔：{"、".join(f for f, _ in files)}{note}\n\n'
            '還原方式：房租網頁 → 🔑 房東專區 → 💾 備份設定 → 「⬆ 匯入備份還原」或「🛟 資料救援還原：只補空欄位」→ 選這個附檔。\n'
            '★此信附檔含房客個資，請勿轉寄；可存到您自己的雲端硬碟保管。\n\n'
            f'下次預計寄出：約 {nxt}。\n—— 嘉義房租雲端通知（取代從未成功的本機備份程式，主帥 2026/09/23 選Ａ）')
    send_mail_files(f'🗄️ 嘉義房租雲端備份（{now.strftime("%Y/%m/%d")}）：存到筆電就好，不用上傳專案版首頁、不用告訴 AI', body, files)
    return 1, now.isoformat(timespec='seconds')


def _hb_url():
    return (f'https://firestore.googleapis.com/v1/projects/{PROJECT_ID}'
            f'/databases/(default)/documents/{HB_PATH}')


def _token():
    from google.oauth2 import service_account
    from google.auth.transport.requests import Request
    creds = service_account.Credentials.from_service_account_info(
        json.loads(os.environ.get('FIREBASE_SERVICE_KEY', '')),
        scopes=['https://www.googleapis.com/auth/datastore'])
    creds.refresh(Request())
    return creds.token


# ★10040436 法規監控（主帥 10/04 04:36 選甲）：行政院全球資訊網為來源（國土署頁防火牆擋自動讀取、內政部法規查詢系統 robots 不允許）
LAW_URL = 'https://www.ey.gov.tw/Page/DFB720D019CCCB0A/478917df-7599-418f-8715-fd2716b623b4'
LAW_MOI_URL = 'https://pip.moi.gov.tw/Publicize/Info/G1020'
LAW_NAME = '《住宅租賃定型化契約應記載及不得記載事項》'


def law_parse(html):
    import re, hashlib
    m = re.search(r'日期：\s*(\d{2,3}-\d{2}-\d{2})', html)
    revs = []
    for x in re.findall(r'中華民國\d{2,3}年\d{1,2}月\d{1,2}日內政部[^。<"]{0,60}?公告[^。<"]*。', html):
        if x not in revs: revs.append(x)
    if not m or not revs:
        raise ValueError('頁面格式不符（找不到日期欄或修正沿革）')
    sig = hashlib.sha1('|'.join([m.group(1)] + revs).encode('utf-8')).hexdigest()[:16]
    return m.group(1), revs, sig


def law_watch(hb_old, now):
    """每月第一個準時班次檢查是否改版；有改版只寄主帥本人（NOTIFY_TO），不寄弟、家人、房客"""
    month = now.strftime('%Y-%m'); hb_old = hb_old or {}
    if hb_old.get('lawCheckedMonth') == month:
        return 0, None
    import requests
    links = f'\n\n・行政院全球資訊網：{LAW_URL}\n・內政部國土署：{LAW_MOI_URL}\n\n（本信只寄給您，不寄弟、家人、房客；主帥 2026/10/04 04:36 選甲）'
    try:
        r = requests.get(LAW_URL, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'}, timeout=30)
        r.raise_for_status(); r.encoding = 'utf-8'
        date, revs, sig = law_parse(r.text)
    except Exception as e:
        if hb_old.get('lawFailMonth') == month:
            print(f'  ⚠️ 法規監控本月仍讀取失敗（本月已通知過，靜默重試）：{type(e).__name__}')
            return 0, {'lawFailMonth': month}
        send_mail(f'【法規監控】本月無法自動檢查{LAW_NAME}', f'雲端程式本月讀取行政院網頁失敗（{type(e).__name__}），本月尚未確認是否改版。\n請手動查看下列網頁；之後每天會自動重試，成功後依結果通知（本月不再寄失敗通知）。' + links)
        return 1, {'lawFailMonth': month}
    upd = {'lawCheckedMonth': month, 'lawCheckedAt': now.isoformat(timespec='seconds'), 'lawDate': date, 'lawSig': sig, 'lawRevCount': len(revs)}
    old_sig = hb_old.get('lawSig') or ''
    if not old_sig:
        send_mail(f'【法規監控】已開始監控{LAW_NAME}（現行 {date} 版）', f'已開始每月檢查{LAW_NAME}。\n現行版本：{date}\n最新修正：{revs[-1]}\n\n之後每月第一個準時排程班檢查一次；有改版才寄信通知您。' + links)
        return 1, upd
    if old_sig != sig:
        send_mail(f'【法規改版】{LAW_NAME}有更新（{hb_old.get("lawDate") or "?"} → {date}）', f'{LAW_NAME}頁面已更新。\n上次紀錄：{hb_old.get("lawDate") or "?"}（共 {hb_old.get("lawRevCount") or "?"} 次公告）\n本次：{date}（共 {len(revs)} 次公告）\n\n最新修正：\n' + '\n'.join(revs[-3:]) + '\n\n請確認您使用的租賃契約是否需要更新。' + links)
        return 1, upd
    print(f'  📜 法規監控：現行 {date} 版，與上次相同，不寄信')
    return 0, upd


# ★12151139 機車汰換補助查詢（主帥 12/15 11:39 選甲；12/08 14:13「每個月的15日和當月最後一天,查看嘉義市政府有沒有公告機車報廢汰換的政府補助方案,寄發gmail通知信給我」）
SCOOTER_URLS = [('嘉義市環保局補助資訊專區', 'https://epb.chiayi.gov.tw/News.aspx?n=12643&sms=14642'), ('嘉義市環保局首頁', 'https://epb.chiayi.gov.tw/')]
SCOOTER_KEY = '機車'


def scooter_parse(html, base='https://epb.chiayi.gov.tw/'):
    """回傳 [(標題, 日期或空字串, 網址)]：只取標題含「機車」之連結；日期取連結後 400 字內第一個 民國或西元日期"""
    import re, html as _h
    out, seen = [], set()
    for m in re.finditer(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S | re.I):
        href, inner = m.group(1), m.group(2)
        tm = re.search(r'title="([^"]+)"', m.group(0))
        title = _h.unescape(re.sub(r'<[^>]+>', '', tm.group(1) if tm else inner)).strip()
        title = re.sub(r'\s+', ' ', title)
        if SCOOTER_KEY not in title or title in seen:
            continue
        seen.add(title)
        dm = re.search(r'(\d{3,4})[-/.](\d{1,2})[-/.](\d{1,2})', html[m.end():m.end() + 400])
        date = '%s-%02d-%02d' % (dm.group(1), int(dm.group(2)), int(dm.group(3))) if dm else ''
        url = href if href.startswith('http') else base.rstrip('/') + '/' + href.lstrip('/')
        out.append((title, date, _h.unescape(url)))
    return out


# ★12301526 主帥 12/30 15:26 第 3 點「提醒我【看到什麼文字不用處理】」：標題含下列文字者不用處理
SCOOTER_SKIP = [('機車業', '給機車行申請的，不是車主'), ('執行進度', '只是辦理進度'), ('額滿', '名額已滿'), ('停止收件', '已停止收件'), ('停止受理', '已停止受理')]
SCOOTER_YEAR_FROM = 116   # 115 年度補助金額已用完（主帥 2026/12/08 14:13「補助金額全數用光補助完畢,所以只能等下個月或新年度了」）


def scooter_skip_reason(title, now):
    """不用處理 → 回傳理由；要看 → 回傳空字串。只依標題判斷"""
    import re
    for k, why in SCOOTER_SKIP:
        if k in title:
            return f'標題有「{k}」，{why}'
    if '補助' not in title:
        return '標題沒有「補助」兩字（例：定檢宣導、系統連結）'
    m = re.search(r'(\d{3})\s*[)）]?\s*年', title)
    y0 = max(now.year - 1911, SCOOTER_YEAR_FROM)
    if m and int(m.group(1)) < y0:
        return f'{m.group(1)} 年度的舊計畫'
    return ''


def scooter_ad(date):
    """公告日期轉成西元 YYYY-MM-DD（民國年加 1911），供排序與新舊比較；沒有日期回傳空字串"""
    if not date:
        return ''
    y, m, d = date.split('-')
    return '%04d-%s-%s' % (int(y) + (1911 if int(y) < 1911 else 0), m, d)


def scooter_due(now, checked=''):
    """每月 15 日與月底；★01021129 那天的班次漏跑時，3 天內的下一個準時班補查（Ｃ-170）"""
    for k in range(4):
        d = now - timedelta(days=k)
        if d.day == 15 or d.day == calendar.monthrange(d.year, d.month)[1]:
            return k == 0 or bool(checked and checked < d.strftime('%Y-%m-%d'))
    return False


def scooter_watch(hb_old, now):
    """每月 15 日與月底之準時班各查一次；結果一律寄 Gmail（NOTIFY_TO）；回傳（寄出封數, 心跳欄位）"""
    hb_old = hb_old or {}; today = now.strftime('%Y-%m-%d')
    if not scooter_due(now, hb_old.get('scooterCheckedDate')) or hb_old.get('scooterCheckedDate') == today:
        return 0, None
    import requests
    wk = '一二三四五六日'[now.weekday()]; md = f'{now.month}/{now.day}（週{wk}）'
    items, fails = [], []
    for name, url in SCOOTER_URLS:
        try:
            r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'}, timeout=30)
            r.raise_for_status(); r.encoding = r.apparent_encoding or 'utf-8'
            for it in scooter_parse(r.text):
                if it[0] not in [x[0] for x in items]:
                    items.append(it)
        except Exception as e:
            fails.append(f'{name}：{type(e).__name__}')
    links = '\n'.join(f'・{n}：{u}' for n, u in SCOOTER_URLS)
    note = '\n\n（只列標題含「機車」的公告，要不要看是依標題判斷；受理期間與金額請點網址看公告全文。下次檢查：每月 15 日與月底 20:30。本信由房租雲端程式寄出，主帥 2026/12/15 11:39 選甲）'
    upd = {'scooterCheckedDate': today, 'scooterCount': len(items), 'scooterFail': ''}
    if fails and len(fails) == len(SCOOTER_URLS):
        send_mail(f'【機車汰換補助查詢】{md}：查詢失敗', '雲端程式讀取嘉義市環保局網站失敗：\n' + '\n'.join(fails) + '\n\n請手動查看：\n' + links + note)
        upd['scooterFail'] = '；'.join(fails)
        return 1, upd
    # ★12301526 分成「要看的」「不用處理的」，新的排前面；主旨直接寫要不要處理
    items.sort(key=lambda x: scooter_ad(x[1]), reverse=True)
    why = {t: scooter_skip_reason(t, now) for t, _, _ in items}
    look = [x for x in items if not why[x[0]]]; skip = [x for x in items if why[x[0]]]
    last = hb_old.get('scooterCheckedDate') or ''
    new = [x for x in look if not last or not scooter_ad(x[1]) or scooter_ad(x[1]) >= last]
    y0 = max(now.year - 1911, SCOOTER_YEAR_FROM)
    if new:
        head = f'★請看：有 {len(new)} 則給一般民眾的新公告（列在「一、要看的」）。'; tag = f'★請看，一般民眾的新公告 {len(new)} 則'
    elif fails:
        head = f'★有 {len(fails)} 個網頁讀不到，這次不能確定有沒有新公告，請點最下面的網址看。'; tag = f'有 {len(fails)} 個網頁讀不到，請點網址看'
    elif look:
        head = f'★這封不用處理：沒有新公告。「一、要看的」{len(look)} 則，上次的信已經列過。'; tag = f'不用處理（沒有新公告；{len(look)} 則上次列過）'
    else:
        head = '★這封不用處理：沒有給一般民眾的補助公告。'; tag = '不用處理（沒有給一般民眾的補助公告）'
    def _rows(g, r):
        return '\n'.join(f'{i}. {t}\n   日期：{d or "頁面未列"}\n' + (f'   不用處理的理由：{why[t]}\n' if r else '') + f'   網址：{u}' for i, (t, d, u) in enumerate(g, 1)) or '（無）'
    body = (head + '\n\n★看到這些文字，不用處理：\n' + '\n'.join(f'　・標題有「{k}」：{w}' for k, w in SCOOTER_SKIP)
            + '\n　・標題沒有「補助」兩字：定檢宣導、系統連結這類\n　・' + f'{y0 - 1} 年度以前的計畫'
            + f'\n★要看的是：「{y0} 年度…淘汰老舊機車…補助計畫」，而且標題沒有上面那些字。\n\n'
            + f'一、要看的（{len(look)} 則）\n' + _rows(look, False) + f'\n\n二、不用處理的（{len(skip)} 則）\n' + _rows(skip, True))
    subj = f'【機車汰換補助查詢】{md}：{tag}'
    if fails:
        body += '\n\n部分頁面讀取失敗：' + '；'.join(fails)
    send_mail(subj, body + '\n\n查詢頁面：\n' + links + note)
    return 1, upd


def write_heartbeat(ok, counts, err='', backup_at=None, on_time=True, missed=None, law=None):
    """★雲端心跳：成功與失敗都寫；網頁房客管理頁顯示，超過 26 小時沒成功即紅色警示（ＡＭ６０ 失敗要送到使用者會看的地方）"""
    import requests
    tok = _token(); hdr = {'Authorization': f'Bearer {tok}'}
    r = requests.get(_hb_url(), headers=hdr, timeout=30)
    if r.status_code not in (200, 404):   # ★10051623 乙-1：暫時性錯誤不得以空資料整份覆寫 totalSent／okDates／schedOnTimeDates；丟錯交 main 之 finally 印警告、本次不寫心跳
        raise RuntimeError(f'讀心跳失敗 HTTP {r.status_code}（本次不覆寫心跳）')
    old = {k: firestore_decode(x) for k, x in r.json().get('fields', {}).items()} if r.status_code == 200 else {}
    now = datetime.now(TW); today = now.strftime('%Y-%m-%d')
    ok_dates, streak, sched_dates = hb_dates(old, now, ok, on_time, SCHEDULED)   # ★09280929 N-11 連續天數只算排程班
    hb = {'version': SCRIPT_VERSION, 'lastRunAt': now.isoformat(timespec='seconds'), 'lastRunOk': bool(ok),
          'lastOkAt': now.isoformat(timespec='seconds') if ok else (old.get('lastOkAt') or ''),
          'lastError': (err or '')[:300], 'sent': counts, 'total': int(sum(counts.values())) if counts else 0,
          'okDates': ok_dates, 'okStreak': streak,
          'lastBackupAt': backup_at or (old.get('lastBackupAt') or ''),
          'onTimeDates': ok_dates, 'lastRunOnTime': bool(on_time),
          'schedOnTimeDates': sched_dates, 'lastRunTrigger': EVENT or 'local',   # ★09280929 N-11
          'lastOnTimeAt': now.isoformat(timespec='seconds') if (ok and on_time) else (old.get('lastOnTimeAt') or ''),   # ★09262351 網頁以此判斷「準時」，只看成功會被深夜執行蒙蔽
          'totalSent': int(old.get('totalSent') or 0) + (int(sum(counts.values())) if counts else 0),   # ★09301945 雲端累計寄出（網頁滑鼠提示）
          'sentSince': old.get('sentSince') or today,   # ★09301945 累計起算日（首次寫入當天）
          'missedDates': missed if missed is not None else (old.get('missedDates') or [])}
    for _k in ('lawCheckedMonth', 'lawCheckedAt', 'lawDate', 'lawSig', 'lawFailMonth'):   # ★10040436 法規監控欄位：本次有更新用新值，否則帶回舊值（整份覆寫防清空）
        hb[_k] = (law or {}).get(_k, old.get(_k) or '')
    hb['lawRevCount'] = int((law or {}).get('lawRevCount', old.get('lawRevCount') or 0))
    for _k in ('scooterCheckedDate', 'scooterFail'):   # ★12151139 機車汰換補助查詢欄位：本次有更新用新值，否則沿用舊值
        hb[_k] = (law or {}).get(_k, old.get(_k) or '')
    hb['scooterCount'] = int((law or {}).get('scooterCount', old.get('scooterCount') or 0))
    r = requests.patch(_hb_url(), headers=hdr, json={'fields': {k: firestore_encode(v) for k, v in hb.items()}}, timeout=30)
    r.raise_for_status()
    print(f'  🛰️ 雲端心跳已寫入：ok={ok}、準時={bool(on_time)}、觸發={EVENT or "local"}、排程班連續準時 {streak} 天、共寄 {hb["total"]} 封、待補寄 {len(hb["missedDates"])} 日')


def main():
    print(f'▶ 嘉義房租雲端通知 啟動（版本 {SCRIPT_VERSION}；觸發 {EVENT or "local"}{"／準時觸發 " + DISPATCH_CRON if DISPATCH_CRON else ""}；排程班 {SCHEDULED}）')
    global _SUBJ_PREFIX
    counts = {}; err = ''; backup_at = None; law_upd = None
    now = datetime.now(TW); on_time = (not in_quiet_hours(now)) if MANUAL else in_send_window(now, WIN_RUN_END); missed = None   # ★01021129
    if SCHEDULED:   # ★09301845 一天只執行一次（主帥 09/30 18:45 2c）；手動 Run workflow 不受影響
        try:
            _hb0 = _get_doc(HB_PATH)
        except Exception as _e0:
            _hb0 = None
            print(f'  ⚠️ 讀心跳失敗，照常執行（避免誤取消）：{type(_e0).__name__}')
        if skip_if_done(_hb0, now, SCHEDULED):
            print(f'  ⏭ {intended_date(now):%m/%d} 已由較早的排程班準時完成，本班取消不執行（不讀資料、不寄信、不寫心跳；主帥 09/30 18:45）')
            return
    try:
        if not (GMAIL_ACCOUNT and GMAIL_PASSWORD):
            raise RuntimeError('缺少 GMAIL_ACCOUNT / GMAIL_PASSWORD')
        db = load_db()
        try:
            _hb_old = _get_doc(HB_PATH) or {}
        except Exception as _he:
            _hb_old = None
            print(f'  ⚠️ 讀心跳失敗，本次不寄備份（避免天天重寄）：{type(_he).__name__}')
        print(f'  已讀取（房客 {len(db.get("tenants") or {})}、維護 {len(db.get("maintenanceRecords") or [])}、帳單 {len(db.get("utilBills") or [])}）')
        if _hb_old is not None:
            missed, due = plan_catchup(_hb_old, now, on_time)
        else:
            due = []
        if not on_time:
            print('  🌙 不在晚上 18:00～21:00：只驗證讀取並寫心跳，不寄任何信，漏寄日由下一個準時班補寄（ＡＭ１；主帥 2027/01/02 05:27）')
            counts.update(lease=0, maint=0, reserve=0, bill=0, settle=0, backup=0, catchup=0, law=0)
            if missed: print(f'  📝 已記錄待補寄日期 {len(missed)} 日，下次準時排程班執行時補寄（主帥 09/25 甲案）')
        elif _hb_old is not None and now.strftime('%Y-%m-%d') in (_hb_old.get('onTimeDates') or []):
            # ★09262351 丁案同日去重：今天已由較早的準時班次寄過 → 本班只寫心跳，不重寄（主帥 09/26 15:26）
            print('  ✔ 今天已由較早的準時班次寄過，本班只寫心跳、不重寄（同日去重，丁案）')
            counts.update(lease=0, maint=0, reserve=0, bill=0, settle=0, backup=0, catchup=0, law=0)
        else:
            counts.update(run_checks(db))
            counts['catchup'] = 0
            for _s in due:   # ★09250857 甲案：補寄前幾天因排程延遲落在睡眠時段而沒寄的提醒
                _d = datetime.strptime(_s, '%Y-%m-%d')
                _SUBJ_PREFIX = f'【補寄：{_d.month}/{_d.day} 排程延遲】'
                try:
                    counts['catchup'] += sum(run_checks(db, _d).values())
                finally:
                    _SUBJ_PREFIX = ''
            counts['backup'] = 0
            if _hb_old is not None:
                counts['backup'], backup_at = backup_if_due(db, _hb_old.get('lastBackupAt'))
            counts['law'] = 0
            if _hb_old is not None:   # ★10040436 法規監控；出錯不影響其他提醒與心跳
                try:
                    counts['law'], law_upd = law_watch(_hb_old, now)
                except Exception as _le:
                    print(f'  ⚠️ 法規監控失敗：{type(_le).__name__}')
            counts['scooter'] = 0
            if _hb_old is not None:   # ★12151139 機車汰換補助查詢；出錯不影響其他提醒與心跳
                try:
                    counts['scooter'], _sc_upd = scooter_watch(_hb_old, now)
                    if _sc_upd: law_upd = {**(law_upd or {}), **_sc_upd}
                except Exception as _se:
                    print(f'  ⚠️ 機車汰換補助查詢失敗：{type(_se).__name__}')
        print(f'✔ 完成：契約 {counts["lease"]}、維護 {counts["maint"]}、預存 {counts["reserve"]}、帳單最後應繳日 {counts["bill"]}、結算日提醒 {counts["settle"]}、補寄 {counts["catchup"]}、雲端備份 {counts["backup"]}、法規監控 {counts.get("law", 0)}、機車補助查詢 {counts.get("scooter", 0)} 封')
    except Exception as e:
        err = f'{type(e).__name__}: {e}'
        raise
    finally:
        try:
            write_heartbeat(not err, counts, err, backup_at, on_time, missed, law_upd)
        except Exception as he:
            print(f'  ⚠️ 雲端心跳寫入失敗（網頁 26 小時後會顯示紅色警示）: {he}')

if __name__ == '__main__':
    main()
