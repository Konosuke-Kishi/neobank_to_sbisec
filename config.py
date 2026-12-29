# ======================================================
# 設定ファイル
# ======================================================
CONFIG = {
    # 使用するブラウザの種類
    'useBrowser': 'Firefox',
    # ヘッドレスブラウザを使用するかどうか
    'useHeadlessBrowser': False, # True or False
    # ページ要素が見つかるまでの待機時間（秒）
    'elementWaitTime': 20,
    # デバイス認証の完了を待機する時間（秒）
    'deviceAuthWaitTime': 60,
    # SBI証券情報（必須）
    'sbisecTranPassword': '<SBI証券の取引パスワード>',
    'sbisecAmountOfMoney': 10000, #入金金額
    # NEOBANK認証情報（必須）
    'neobankUserName': '<NEOBANKのユーザ名(ログインメールアドレス)>',
    'neobankPassword': '<NEOBANKのログインパスワード>',
    'neobankTranPassword': '<NEOBANKの取引パスワード>',
    # LINE Messaging API情報（任意）
    'lineUserId': '<LINE Messaging API設定で払い出したユーザID>',
    'lineChannelToken': '<LINE Messaging API設定で払い出したチャネルアクセストークン（長期）>',
    # XPATH一覧（変更しない）
    'xpath_input_amount': '/html/body/main/section/article/section/div/div[7]/div[1]/div/div/input',
    'xpath_input_tran_pw': '/html/body/main/section/article/section/div/div[11]/div/input',
    'xpath_check_tran': '/html/body/main/section/article/section/div/div[11]/button',
    'xpath_execute_tran': '/html/body/main/section/article/section/div/div[3]/div[2]/button[2]',
    'xpath_commit_tran': '/html/body/app/div/ng-component/div/main/ng-component/section[2]/div/ul/li/nb-button/a',
    'xpath_login_button': '/html/body/app/div/ng-component/div/main/ng-component/form/div/section/ul/li[1]/a',
    'xpath_auth_button': '/html/body/div[2]/div[2]/div/mat-dialog-container/wplauthcommon/div/section/form/div/ul/li/button',
    'xpath_close_button': '/html/body/table/tbody/tr[2]/td/div/form/input',
    # SBI証券のパスキー関連設定
    'sbisecPasskeyFile': 'sbisec_passkey.json',
    'sbisecPasskeyLoginSelector': 'pk-btn',
    'sbisecPasskeyLoginUrl': 'https://login.sbisec.co.jp/login/entry',
    'sbisecPasskeySuccessPath': '/ETGate/'
}