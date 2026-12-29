---
title: M5Stack「Cardputer for UNO Q」、46キーのキーボードと8MPカメラを載せたLinuxポケットコンピューター
slug: m5stack-cardputer-uno-q-linux-pocket-computer
seo_title: M5Stack Cardputer UNO Qの仕様と発売時期
x_hook: |
  ポケットに入るLinuxマシンに、親指で打つキーボードが付いた。
  M5Stack「Cardputer for UNO Q」はArduino UNO Qを包み、46キーと8MPカメラ、1.9インチ画面を載せる。
  ・Cortex-A53 2.0GHzのLinuxと、リアルタイムMCUの二本立て
  ・待ち受けリスト受付中
keyword: Cardputer Q
category: weird
date: 2026-12-27
kicker: M5StackがArduino UNO Qを包む携帯キット「Cardputer for UNO Q」を発表した。1.9インチ画面、46キーのキーボード、8MPカメラ、バッテリーを備え、UNO QのLinuxとリアルタイムMCUをポケットで使える。待ち受けリストは受付中。
tags:
  - M5Stack
  - Cardputer
  - Arduino UNO Q
  - Linux
  - 自作
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-30
  radio: Wi-Fi 5 / Bluetooth 5.1
  note: 総務省DBにM5Stack名義の別製品はあるが、このキットとArduino UNO Qは型番を照合できていない
origin: SZX 深圳
alternatives:
  - name: M5Stack Cardputer Adv
    why: 同じ46〜56キー級の物理キーボード携帯機で、国内の楽天店舗が在庫を扱う。ESP32-S3機でLinuxは動かないが、買ってすぐ遊べる。
    url: https://item.rakuten.co.jp/zmart-shop/3407/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/zmart-shop/cabinet/25/3407-1.jpg"
images:
  - url: "https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1318/Cardputer-for-UNO-Q-main-pictures_01.jpg"
    caption: 斜めから見た本体。画面の右上にカメラ、下に46キーのキーボード、側面に青い基板が見える
  - url: "https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1318/Cardputer-for-UNO-Q-main-pictures_02.jpg"
    caption: 正面。画面にはPython・STORE・CLIのアプリアイコンが並ぶ
credit: M5Stack 公式ドキュメント
sources:
  - title: M5Stack's latest Cardputer packs Linux, a camera, and 46 tiny keys
    url: https://www.yankodesign.com/2026/12/25/m5stacks-latest-cardputer-packs-linux-a-camera-and-46-tiny-keys/
    publisher: Yanko Design
  - title: Cardputer for UNO Q（M5Stack 公式ドキュメント）
    url: https://docs.m5stack.com/en/Cardputer_for_UNO_Q
    publisher: M5Stack
faq:
  - q: Cardputer for UNO Qはいくらですか
    a: Yanko Designによれば価格は未発表です。公式ドキュメントも作業中の表記で、仕様は変わる可能性があります。掲載時点（2026年12月27日）の情報です。
  - q: 2種類のキットは何が違いますか
    a: K166はArduino UNO Q（2GBメモリ、16GB eMMC）を含む完成セットで、C166はUNO Qを含まず、手持ちの2GBか4GB版を組み込む拡張キットです。
  - q: 技適は取得していますか
    a: 確認できていません。UNO QにWi-Fi 5とBluetooth 5.1が入っているため、国内で使うなら技適の確認が必要です。
---

M5Stack が、Arduino UNO Q を入れて使う携帯キット「Cardputer for UNO Q」を発表しました。掲載時点（2026年12月27日）で、待ち受けリストは開いていますが、価格は未発表です。公式ドキュメントは「作業中」と明記しており、仕様は変わる可能性があります。

## 何が入っているか

UNO Q は、Linux を動かす Qualcomm Dragonwing QRB2210（Cortex-A53 4コア、2.0GHz）と、リアルタイム制御用の STM32U585 を1枚に載せた Arduino の基板です。Yanko Design は、前者でLinuxアプリを動かし、後者でセンサーなどのタイミング制御をする「二つの頭脳」と説明しています。Cardputer はそこに入出力を足します。

| 項目 | 内容 |
|---|---|
| 画面 | 1.9インチ、320×170 |
| 入力 | 46キーのキーボード |
| カメラ | IMX219、8MP |
| センサー | IMU、3軸磁気センサー、赤外線送受信 |
| 無線（UNO Q側） | Wi-Fi 5（2.4/5GHz）、Bluetooth 5.1 |
| 拡張 | microSD、Qwiic×2、Grove I2C・UART |
| 音声 | マイク、スピーカー、3.5mm端子 |
| バッテリー | 3.7V・1,000mAh以上 |

## 2種類のキット

K166 は UNO Q（2GB・16GB eMMC）を含む完成セット、C166 は UNO Q を含まない拡張キットです。C166 は手持ちの 2GB か 4GB 版の UNO Q を使います。

画面には CPOS という独自の画面がアプリを並べます。Yanko Design は、コミュニティ製ソフトを探せると紹介しています。CPOS が UNO Q 標準の Debian とどう関係するかは、確認できた範囲では説明が見つかっていません。

## 日本で買える？使える？

**今の段階では、日本の販売元も価格も発売時期も出ていません。技適の確認がとれるかどうかが、日本で使えるようになる条件です。**

UNO Q 側に Wi-Fi 5 と Bluetooth 5.1 があります。総務省のデータベースには M5Stack 名義の別製品の登録が複数ありますが、このキットと UNO Q は型番を照合できていません。海外メーカーが日本発売に合わせて無線部の技適を取り、国内の取扱店がつくのは、よくある流れです。

日本上陸を待つうえで、まだ分かっていないことは次のとおりです。

- 価格と発売時期
- 無線部の技適を取るか
- 国内の取扱店がつくか

今すぐ物理キーボードの携帯機で遊びたい人には、国内の楽天店舗が扱う Cardputer Adv が現実的です。まずは待ち受けリストに登録しておき、日本向けが出たらこの記事に追記します。
