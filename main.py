"""SBI証券の入金指示およびドコモSMTBネット銀行の入金確定処理。"""
# ======================================================
# ライブラリ
# ======================================================
from config import CONFIG
from sbisec_passkey import create_firefox_driver, sbisec_login_with_passkey, passkey_path
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ======================================================
# 設定ファイル（config.py）の読み込み
# ======================================================
# 使用するブラウザの種類
USE_BROWSER = CONFIG['useBrowser']
# ヘッドレスブラウザを使用するかどうか
USE_HEADLESS_BROWSER = CONFIG['useHeadlessBrowser']
# Chromeユーザプロファイルの格納先パス
CHROME_USER_DATA_DIR = CONFIG['chromeUserDataDir']
# Firefoxユーザプロファイルの格納先パス
FIREFOX_USER_DATA_DIR = CONFIG['firefoxUserDataDir']
# SBI証券情報
SBI_SEC_TRAN_PWD = CONFIG['sbisecTranPassword']
SBI_SEC_MONEYAMT = CONFIG['sbisecAmountOfMoney']
# NEOBANK情報
NEOBANK_USERNAME = CONFIG['neobankUserName']
NEOBANK_PASSWORD = CONFIG['neobankPassword']
NEOBANK_TRAN_PWD = CONFIG['neobankTranPassword']
# XPATH一覧
XPATH_INPUT_AMOUNT = CONFIG['xpath_input_amount']
XPATH_INPUT_TRANPW = CONFIG['xpath_input_tran_pw']
XPATH_CHK_TRAN = CONFIG['xpath_check_tran']
XPATH_EXE_TRAN = CONFIG['xpath_execute_tran']
XPATH_CMT_TRAN = CONFIG['xpath_commit_tran']
XPATH_LOGIN_BUTTON = CONFIG['xpath_login_button']
XPATH_AUTH_BUTTON = CONFIG['xpath_auth_button']
XPATH_CLOSE_BUTTON = CONFIG['xpath_close_button']
# 待機時間
ELEMENT_WAIT_TIME = CONFIG['elementWaitTime']
# パスキー関連情報
SBI_SEC_PASSKEY_FILE = CONFIG["sbisecPasskeyFile"]
SBI_SEC_PASSKEY_LOGIN_URL = CONFIG["sbisecPasskeyLoginUrl"]
SBI_SEC_PASSKEY_SUCCESS_PATH = CONFIG["sbisecPasskeySuccessPath"]
SBI_SEC_PASSKEY_LOGIN_SELECTOR = CONFIG["sbisecPasskeyLoginSelector"]

# ======================================================
# ドライバの設定
# ======================================================
def create_driver():
  if USE_BROWSER != "Firefox":
    raise ValueError("パスキーログインには Firefox が必要です。")
  return create_firefox_driver(headless=USE_HEADLESS_BROWSER)

# ======================================================
# メイン処理
# ======================================================
def auto_payment():
  # driverの設定
  driver = create_driver()

  # ======================================================
  # 1. SBI証券パスキーログイン処理
  # ======================================================
  sbisec_login_with_passkey(
      driver,
      passkey_path(SBI_SEC_PASSKEY_FILE),
      SBI_SEC_PASSKEY_LOGIN_SELECTOR,
      ELEMENT_WAIT_TIME,
      SBI_SEC_PASSKEY_LOGIN_URL,
      SBI_SEC_PASSKEY_SUCCESS_PATH
  )
  # 表示されていればあとで確認する押下
  time.sleep(ELEMENT_WAIT_TIME)
  msg_skip_btn = driver.find_elements(By.NAME, "ACT_skipMsg")
  if msg_skip_btn:
    msg_skip_btn[0].click()
  else: pass
  
  # ======================================================
  # 2. SBI証券入金指示処理
  # ======================================================
  # SBI証券の入金ボタンを押下
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.LINK_TEXT, "入金"))).click()
  # SBI証券の入金額を入力
  input_money = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_INPUT_AMOUNT)))
  input_money.send_keys(SBI_SEC_MONEYAMT)
  # SBI証券の取引パスワード入力
  input_tran_passwd = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_INPUT_TRANPW)))
  input_tran_passwd.send_keys(SBI_SEC_TRAN_PWD)
  # SBI証券の入金指示確認ボタン押下
  insert_money_check = WebDriverWait(driver,  ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_CHK_TRAN)))
  insert_money_check.send_keys(Keys.SPACE)
  # SBI証券の入金指示ボタン押下
  insert_money_execute = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_EXE_TRAN)))
  insert_money_execute.send_keys(Keys.SPACE)

  # ======================================================
  # 3. ドコモSMTBネット銀行ログイン処理
  # ======================================================
  # 現在のウィンドウハンドルを保存
  main_window_handle = driver.current_window_handle
  # 新しいウィンドウが開くのを待つ
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(EC.number_of_windows_to_be(2))
  # 新しいウィンドウへ切り替え
  for handle in driver.window_handles:
      if handle != main_window_handle:
          driver.switch_to.window(handle)
          break
  # 支店選択
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.ID, "CCC"))).click()
  # ドコモSMTBネット銀行のユーザ名を入力
  username = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, "//input[@id='username']")))
  username.send_keys(NEOBANK_USERNAME)
  # ログインボタン押下
  login_button = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_LOGIN_BUTTON)))
  login_button.click()
  # ドコモSMTBネット銀行のログインパスワード入力
  try:
    neopassword = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
      EC.element_to_be_clickable((By.ID, "loginPwd")))
  # パスキー登録時、1度目のログインに失敗するため、再試行を行う
  except TimeoutException:
    WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
      EC.element_to_be_clickable((By.XPATH, XPATH_LOGIN_BUTTON))).click()
    neopassword = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
      EC.element_to_be_clickable((By.ID, "loginPwd")))
  neopassword.send_keys(NEOBANK_PASSWORD)
  # ログインボタン押下
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_AUTH_BUTTON))).click()

  # ======================================================
  # 4. ドコモSMTBネット銀行入金確定処理
  # ======================================================
  # ドコモSMTBネット銀行の確定するボタン押下
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_CMT_TRAN))).click()
  # ドコモSMTBネット銀行の取引パスワード入力 
  tra_passwd = WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.ID, "transPW")))
  tra_passwd.send_keys(NEOBANK_TRAN_PWD)
  # ドコモSMTBネット銀行の認証ボタン押下
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_AUTH_BUTTON))).click()
  # ドコモSMTBネット銀行の閉じるボタン押下
  WebDriverWait(driver, ELEMENT_WAIT_TIME).until(
    EC.element_to_be_clickable((By.XPATH, XPATH_CLOSE_BUTTON))).click()
  # 処理終了
  driver.quit()

if __name__ == "__main__":
    auto_payment()