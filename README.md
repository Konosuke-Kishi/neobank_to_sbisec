# SBI 証券自動入金ツール

SBI 証券に毎日入金するのを自動化しました。<br>

## 使い方

### 1. ソースコードをクローン

```
git clone https://github.com/Konosuke-Kishi/neobank_to_sbisec.git
```

### 2. 事前準備

SBI証券のログイン時にパスキー認証が必須となるため <br>
事前にFirefoxブラウザにてパスキー登録を済ませる必要がある。<br>
パスキーログインの事前登録手順は下記。

①ターミナルから`python3 sbisec_passkey.py register`を実行し、出力メッセージに従いログイン用JSONファイルを生成する<br>
②ターミナルから`python3 sbisec_passkey.py verify`を実行し、作成したJSONファイルでログイン出来ることを確認する<br>
　※②は複数回の確認を推奨

### 3. 設定ファイルの編集

config.py を開いて、下記必須の設定値を入力してください。<br>

```
CONFIG = {
    # SBI証券情報（必須）
    'sbisecTranPassword': '<SBI証券の取引パスワード>',
    'sbisecAmountOfMoney': 10000, #入金金額
    # NEOBANK認証情報（必須）
    'neobankUserName': '<NEOBANKのユーザ名(ログインメールアドレス)>',
    'neoBankPassword': '<NEOBANKのログインパスワード>',
    'neobankTranPassword': '<NEOBANKの取引パスワード>',
    ...
}
```

### 4. 準備完了！

これで、スクリプトの準備が完了しました。<br>
下記コマンドを入力すれば、自動入金作業が動作するはずです。

`python3 main.py`

### 5.定期実行の設定

定期実行する場合は cron.py を実行することでエラーの内容を LINE に通知することができる<br>
config.py に必要なクレデンシャル情報を設定すれば`notify.py`から LINE へ通知が飛ぶ<br>
