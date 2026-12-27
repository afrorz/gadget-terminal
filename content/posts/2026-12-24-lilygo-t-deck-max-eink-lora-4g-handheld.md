---
title: LILYGO T-Deck Max、電子ペーパーとQWERTYキーボードにLoRa・GPS・4Gを載せた開発者向けハンドヘルド。公式ストアで109.87ドル
slug: lilygo-t-deck-max-eink-lora-4g-handheld
seo_title: LILYGO T-Deck Maxの価格と仕様、LoRa対応
x_hook: |
  電子ペーパーの端末で、電話までかけられる。
  LILYGO「T-Deck Max」は物理QWERTYキーボードにLoRaとGPSを載せ、コミュニティ製ファームでSMSや通話にも対応する。
keyword: T-Deck Max
category: weird
date: 2026-12-24
modified: 2026-12-27
kicker: 深圳のLILYGOが、3.1インチの電子ペーパーと物理QWERTYキーボードを備えたハンドヘルド「T-Deck Max」を出した。ESP32-S3にLoRa、GPS、4G LTE Cat 1モデム、スピーカーまで載り、公式ストアの価格は109.87ドル。
tags:
  - LILYGO
  - T-Deck Max
  - LoRa
  - 電子ペーパー
  - ESP32-S3
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-24
  radio: Wi-Fi 4 / Bluetooth 5.0 LE / LoRa（868・915・920MHz）/ 4G LTE
  note: 総務省DBで「LILYGO」の名義では見つからなかった
origin: SZX 深圳
alternatives:
  - name: SenseCAP カードトラッカー T1000-E（Meshtastic対応）
    why: 同じLoRaメッシュ通信を試せるカード型の端末で、国内の楽天店舗が在庫を扱う。画面やキーボードは無く、スマホアプリから使う。技適の有無は販売ページで必ず確認したい。
    url: https://item.rakuten.co.jp/zmart-shop/3182/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/zmart-shop/cabinet/21/3182-1.jpg"
embeds:
  - type: youtube
    id: QYoC8_AWoQM
    caption: "メーカー公式の紹介動画。T-Deck MaxとT-Deck Proの違いを実機で見せる（LILYGO・英語）"
images:
  - url: "https://cdn.shopify.com/s/files/1/0617/7190/7253/files/T-Deck-Max.jpg?v=1784174594"
    caption: 正面の電子ペーパー、QWERTYキーボード、3つのタッチボタンと、各インターフェースの割り当て図
  - url: "https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO-T-DECK-MAX_66236be5-44c9-4813-a37f-3164f84c2218.png?v=1784174504"
    caption: 側面のUSB-Cとカードスロット、背面の透明カバー越しの1,400mAhバッテリーと振動モーター
credit: LILYGO 公式製品ページ
sources:
  - title: LILYGO T-Deck Max – A BlackBerry-like handheld with ESP32-S3, LoRa, e-paper touchscreen, and 4G LTE support
    url: https://www.cnx-software.com/2026/12/23/lilygo-t-deck-max-a-blackberry-like-handheld-with-esp32-s3-lora-e-paper-touchscreen-and-4g-lte-support/
    publisher: CNX Software
  - title: T-Deck Max（LILYGO 公式ストア）
    url: https://lilygo.cc/products/t-deck-max
    publisher: LILYGO
faq:
  - q: T-Deck Maxはいくらですか
    a: CNX Softwareによれば、LILYGO公式ストアで109.87ドル、AliExpressで133ドルです。外付けLoRaアンテナが付属します。掲載時点（2026年12月24日）の情報で、在庫は変わります。
  - q: 日本の周波数に対応していますか
    a: LoRaは868・915・920MHzから選べると報じられています。ただし技適は確認できていないため、日本の920MHz帯でそのまま使えるとは言えません。
  - q: 日本で4G通信に使えますか
    a: モデムのA7682Eは欧州・中東・アフリカ向けで、公式の図にもその地域が明記されています。日本の回線で使える保証はありません。
  - q: 何ができますか
    a: 電子ペーパーのタッチ画面と物理キーボードを備え、LoRaメッシュ通信用のRippleやMeckのファームウェア、EPUBリーダー用のファームウェアが動きます。Meshtasticの対応は、CNXが確認した時点では見当たりませんでした。
---

深圳の LILYGO が、電子ペーパー搭載のハンドヘルド「T-Deck Max」を出しました。一般消費者向けの完成品ではなく、Arduino IDE・PlatformIO・ESP-IDF で自分でプログラムする開発者・愛好家向けの端末です。掲載時点（2026年12月24日）の価格は、CNX Software によると公式ストアで109.87ドル、AliExpress で133ドルです。

## どんな端末か

3.1インチ・320×240の電子ペーパー（フロントライト付き、タッチ対応）の下に、BlackBerry 風のバックライト付きQWERTYキーボードと3つの静電容量タッチボタンが並びます。本体は 120×66×13.5mm で、背面は透明カバーです。

| 項目 | 内容 |
|---|---|
| SoC | ESP32-S3（デュアルコア最大240MHz）、PSRAM 8MB、フラッシュ16MB |
| 無線 | Wi-Fi 4、Bluetooth 5.0 LE |
| LoRa | SX1262、868/915/920MHz、最大+22dBm、内蔵アンテナと外付けアンテナを切り替え |
| 測位 | u-blox MIA-M10Q（GPS） |
| 携帯回線 | SIMCom A7682E（4G LTE Cat 1）、SIMスロット |
| 音声 | ES8311コーデック、マイク、スピーカー、イヤホン対応 |
| バッテリー | 1,400mAh |
| その他 | microSDスロット（SIMスロットと兼用）、IMU、振動モーター、UART/Qwiic端子 |

同社の既存モデル T-Deck Pro は、4G と音声コーデックのどちらか一方だけだった、と CNX は説明しています。T-Deck Max は両方を載せ、LoRaアンテナの切り替えや音声経路の切り替え用のI/Oエキスパンダー、振動モーターのドライバーも足しました。

## 動くソフトウェア

ソースコード、回路図、STLの筐体データ、ビルド済みファームウェアはGitHubで公開されています。LoRaメッシュ通信用の Ripple と Meck のファームウェアが動き、Meck は GPS の追跡、電子書籍、SMS、通話にも対応するとされています。EPUB・TXT・XTC を読む TDeckMax-Reader もあります。CNX は、執筆時点で Meshtastic の対応は確認できなかった、と書いています。

## 日本で買える？使える？

**今は国内の販売元がなく、入手は海外ストアからの個人輸入になります。日本向けの技適つきモデルが出るかどうかが鍵です。**

LILYGO の公式ストアは世界向けで、日本語で「T-Deck Max 国内 発売」を検索しても国内の取扱いは見つかりませんでした。技適も、総務省DBで LILYGO の名義では確認できていません。Wi-Fi・Bluetooth・LoRa のどれを動かすかで話が変わる点にも注意が必要です。LoRa は 920MHz 版を選べますが、日本の 920MHz 帯で使うには技適が必要です。4G モデムの A7682E は、公式の図に「Europe, the Middle East, and Africa」向けと書かれており、日本の回線で通話・通信できるかは確認できません。

海外メーカーが日本発売に合わせて技適を取ることはよくあります。この端末でそうなるかは、現時点では分かりません。

日本上陸を待つうえで、まだ分かっていないことは次のとおりです。

- 日本向けの 920MHz 帯モデルが出るか
- 技適を取るか
- 国内で正規に売られるか
- 4G モデムが日本の回線に対応した版が出るか

今すぐ国内で LoRa メッシュを試したい人には、Meshtastic 対応のカード型トラッカーのような国内在庫品があります（下の代替品）。電子ペーパーの画面やキーボードは無いので、T-Deck Max の代わりというより、同じ通信の世界に入る入口です。日本向けの情報が出たら、この記事に追記します。
