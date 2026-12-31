---
title: Wireless-Tag WT32S31-86S、ESP32-S31搭載の3.95インチ壁埋め込みパネル。PoEとRS485つきで45ドル
slug: wireless-tag-wt32s31-86s-esp32-s31-smart-panel
seo_title: WT32S31-86Sは45ドル、PoE対応の壁パネル
x_hook: |
  壁のスイッチが、Wi-Fi 6とマイクつきの小さなコンピューターになる。
  Wireless-Tagの「WT32S31-86S」は、ESP32-S31を積んだ3.95インチの壁埋め込みパネル。PoEで給電でき、プログラマー付きで45ドル。
  ・480×480のタッチ画面、マイクとスピーカー内蔵
  ・RS485とGPIOで空調やホテルの客室制御にも使える
keyword: WT32S31-86S
category: pc
date: 2026-12-31
kicker: 中国のWireless-Tagが、ESP32-S31を積んだ壁埋め込み型のスマートホームパネル「WT32S31-86S」を出した。3.95インチ・480×480のタッチ画面、Wi-Fi 6、Bluetooth 5.4 LE、PoE対応の100Mbpsイーサネット、RS485を備え、プログラマー付きで公式ストアの価格は45ドル。
tags:
  - Wireless-Tag
  - WT32S31-86S
  - ESP32-S31
  - スマートホーム
  - 自作
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-31
  radio: Wi-Fi 6（2.4GHz） / Bluetooth 5.4 LE
  note: 総務省DBでWireless-Tag名義の別モジュールは見つかるが、WT32S31-86S自体の登録は見つからなかった
origin: SZX 深圳
alternatives:
  - name: M5Stack CoreS3 SE
    why: 同じESP32系のタッチ画面つき開発キットで、国内の電子部品店（マルツ）が在庫を持つ。壁埋め込みではないが、画面付きの制御UIの試作を今日から始められる。
    url: https://item.rakuten.co.jp/marutsuelec/2834545/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2834545_2.jpg"
images:
  - url: "https://shop.wireless-tag.com/cdn/shop/files/WT32S31-86S_800x800_7d9bcb0b-5c50-42e3-8110-cea4e9a57e54.png?v=1798104881"
    caption: 本体前面。正方形の画面に時刻と天気、中央に音声操作用のアイコンが出ている
  - url: "https://shop.wireless-tag.com/cdn/shop/files/WT32S31-86S_02_front_mcu.png?v=1798082487"
    caption: 照明・カーテン・エアコンを並べた操作画面の例。ESP32-S31、フラッシュ16MB、PSRAM 32MBと書かれている
  - url: "https://shop.wireless-tag.com/cdn/shop/files/WT32S31-86S_01_rear_size.png?v=1798082488"
    caption: 背面。RJ45とUSB-C、端子台が見える。寸法は86.77×86.77×37.40mm
credit: Wireless-Tag 公式ストア
clips:
- file: wireless-tag-wt32s31-86s-esp32-s31-smart-panel/voice.mp4
  caption: "壁のスイッチに話しかける（WT32S31-86S）"
  credit: "WIRELESS TAG 公式 YouTube"
  source: "https://www.youtube.com/watch?v=014-XstibLs"
sources:
  - title: Wireless-Tag WT32S31-86S – An 86-type Smart Home control panel with ESP32-S31, 3.95-inch touchscreen, PoE, and RS485
    url: https://www.cnx-software.com/2026/12/29/wireless-tag-wt32s31-86s-an-86-type-smart-home-control-panel-with-esp32-s31-3-95-inch-touchscreen-poe-and-rs485/
    publisher: CNX Software
  - title: WT32S31-86S（Wireless-Tag 公式ストア）
    url: https://shop.wireless-tag.com/products/wt32s31-86s-3-95-esp32-s31-smart-switch-panel-display-480x480-86-box
    publisher: Wireless-Tag
faq:
  - q: WT32S31-86Sはいくらですか
    a: 公式ストアでは、プログラマー付きの構成が45ドルです。掲載時点（2026年12月31日）の値です。
  - q: 日本の壁にそのまま付けられますか
    a: 規格は中国で一般的な「86型」の壁ボックス用で、本体は86.77×86.77mmです。日本の電気工事で使う埋込スイッチボックスとは寸法が違うため、そのままは付きません。取り付けの可否は、設置する壁の仕様で確かめる必要があります。
  - q: 技適は取得していますか
    a: 総務省のデータベースで、WT32S31-86Sの登録は見つかりませんでした。Wi-Fi 6とBluetooth 5.4 LEを内蔵するため、国内で無線を使うなら確認が必要です。
---

中国の Wireless-Tag が、壁に埋め込むタイプのスマートホーム用パネル「WT32S31-86S」を出しました。公式ストアでは、書き込み用のプログラマーが付く構成が45ドルです。CNX Software が12月29日に紹介しています。掲載時点（2026年12月31日）の情報です。

## どんな製品か

前面は3.95インチ・480×480の正方形IPSタッチ画面です。チップは Espressif の新しい ESP32-S31（デュアルコア）で、フラッシュ 16MB、PSRAM 32MB を載せています。公式ページによると、前の世代の WT32S3-86S には無かったマイクとスピーカーが加わり、音声で操作できます。

| 項目 | 内容 |
|---|---|
| チップ | ESP32-S31（デュアルコア） |
| メモリ | フラッシュ 16MB、PSRAM 32MB |
| 画面 | 3.95インチ 480×480 IPS、静電容量タッチ |
| 無線 | Wi-Fi 6（2.4GHz）、Bluetooth 5.4 LE |
| 有線 | 100Mbps イーサネット（IEEE 802.3af の PoE 対応）、RS485 |
| センサー | 明るさ、温湿度（GXHT31C） |
| 音声 | マイク、スピーカー |
| 端子 | USB 2.0 High-Speed の USB-C、GPIO 拡張 |
| 寸法 | 86.77×86.77×37.40mm |
| 価格 | 45ドル（プログラマー付き、公式ストア） |

用途は、スマートホームの操作、空調の制御、ホテルの客室管理、産業用の操作画面などと説明されています。開発は ESP-IDF か Arduino IDE と LVGL で行い、メーカー独自の開発環境も用意されています。CNX によると、ユーザーガイドには端子の配置と寸法図があり、前面基板と電源基板の回路図、3Dデータへのリンクも載っています。一方で、この機種専用のサンプルコードは見つからなかったとのことです。

## 買う前に知っておくこと

公式ページには、ESP32-S31 は現時点で本体の USB-C 経由でのファームウェア書き込みに対応しないと書かれています。初期の開発には、外付けのプログラマーが付く構成を勧めています。PoE は IEEE 802.3af に沿った方式のみで、パッシブ PoE の環境での動作は保証されません。

## 日本で買える？使える？

**国内の販売元はまだなく、今は個人輸入で手に入れる形です。技適は確認できていません。**

入手先は Wireless-Tag の公式ストアか AliExpress です。無線は Wi-Fi 6 と Bluetooth 5.4 LE を内蔵していますが、総務省のデータベースで WT32S31-86S の登録は見つかりませんでした。Wireless-Tag 名義では別のモジュール（WT32-S3-WROVER など）の登録があります。この製品について技適を取っていないとは言えず、確認できていないという状態です。海外メーカーが日本発売に合わせて技適を取ることはよくあります。

壁への取り付けにも注意が必要です。86型は中国で一般的な壁ボックスの規格で、日本の埋込スイッチボックスとは寸法が違います。日本の壁に付けるなら、パネル用の別の取り付け方法を考える必要があります。

日本上陸を待つうえで、まだ分かっていないことは次の3つです。

- 国内の販売元が付くか
- この製品で技適を取るか
- 日本の壁ボックスに合う取り付け方法が用意されるか

今すぐ試したい人は、国内で在庫のある ESP32 系のタッチ画面つき開発キットで、制御画面の試作を今日から始められます。日本向けが出たら追記します。
