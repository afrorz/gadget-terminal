---
title: M5Stack「CoreP4X」、ESP32-P4Xに2.64インチ480×480タッチ画面と有線LANを載せた54mm角の制御端末
slug: m5stack-corep4x-esp32-p4x-touch-controller
seo_title: M5Stack CoreP4Xは59ドル、国内は11,000円
x_hook: |
  Wi-Fiが付いていないのに、IoT制御端末として売られている。
  M5Stackの「CoreP4X」は54mm角の筐体に2.64インチのタッチ画面と有線LANを収めた。Wi-Fi 6は別売の小さな基板を差して足す。
  ・ESP32-P4X、PSRAM 32MB
  ・マイク2個とスピーカー内蔵
keyword: M5Stack CoreP4X
category: pc
date: 2026-12-05
modified: 2026-12-20
kicker: M5Stackが、ESP32-P4Xを載せた制御端末「CoreP4X」を出した。54mm角の筐体に2.64インチ・480×480のタッチ画面、10/100Mbpsの有線LAN、マイク2個と1Wスピーカーを収め、Wi-Fi 6は別売の拡張モジュールで足す。
tags:
  - M5Stack
  - CoreP4X
  - ESP32-P4
  - IoT
  - 電子工作
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-09
  radio: なし（Wi-Fi 6は別売の拡張モジュールで追加）
  note: CoreP4X本体の登録は確認できない。本体は無線を内蔵せず、Wi-Fiは別売のStamp-AddOn C6 For P4で足す構成。そのモジュールは、スイッチサイエンスの商品ページに技適マークをパッケージに表示していると書かれている
alternatives:
  - name: M5Stack Core2 v1.3
    why: 同じM5Stackの2インチ級タッチ画面付きコア。Core2 V1.3は技適の登録（211-260310）があり、国内の電子部品店で買える。
    url: https://item.rakuten.co.jp/marutsuelec/3760301/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/260723/3760301_2.jpg"
faq:
  - q: CoreP4Xの主な仕様は何ですか
    a: SoCはESP32-P4NRW32X（400MHzのデュアルコアRISC-Vと40MHzの低消費電力コア）、フラッシュ16MB、PSRAM 32MB。2.64インチ・480×480のタッチ画面、10/100Mbpsの有線LAN、USB3系統、microSDを備えます。
  - q: Wi-Fiは使えますか
    a: 本体には無線が内蔵されていません。2.4GHzのWi-Fi 6は、別売のStamp-AddOn C6 For P4を差して追加します。モジュールは付属しません。
  - q: 技適は取得していますか
    a: CoreP4X本体の登録は総務省の情報では確認できていません。本体は無線を内蔵していません。Wi-Fiを足す別売のStamp-AddOn C6 For P4は、スイッチサイエンスの商品ページに「技適マークは本体ではなくパッケージに表示」と書かれています。
  - q: 日本で買えますか
    a: 国内の取扱店スイッチサイエンスが2026年12月7日に発売しました。価格は11,000円（税込）です。12月20日時点では売り切れで、入荷通知の登録を受け付けています。M5Stackの公式ストアでも59ドルで売られています。
  - q: いくらですか
    a: M5Stackの公式ストアで59ドル（送料別）です。国内ではスイッチサイエンスが11,000円（税込）で扱っています（いずれも2026年12月20日時点）。Wi-Fiを足すStamp-AddOn C6 For P4は別売で、スイッチサイエンスでは1,331円（税込）です。
japan:
  status: 発売済み
  checked: 2026-12-20
  summary: 国内の取扱店スイッチサイエンスが12月7日に11,000円（税込）で発売した。12月20日時点では売り切れで、再入荷を待つ形。本体にWi-Fiは無く、Wi-Fiを足す別売のStamp-AddOn C6 For P4（1,331円、税込）は、商品ページに技適マークをパッケージに表示していると書かれている。
  source:
    title: M5Stack CoreP4X（スイッチサイエンス）
    url: https://www.switch-science.com/products/11545
images:
  - url: "https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1302/C157_CoreP4X_main_pictures_01.jpg"
    caption: 前面と背面を開けた内部。前面は2.64インチのタッチ画面、側面にLANとUSB。背面にM5-Bus、Wi-Fi拡張用の接続部、CSIコネクタがある
  - url: "https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/1302/C157_CoreP4X_main_pictures_03.jpg"
    caption: 製品パッケージ。「Core P4X Development Kit」と表示されている
credit: M5Stack 公式ドキュメント
clips:
- file: m5stack-corep4x-esp32-p4x-touch-controller/touch.mp4
  caption: "2.64インチのタッチ画面（480×480・5点まで）"
  credit: "M5Stack 公式 YouTube"
  source: "https://www.youtube.com/watch?v=XcAgNce2lWI"
sources:
  - title: CoreP4X（M5Stack公式ドキュメント）
    url: https://docs.m5stack.com/ja/core/CoreP4X
    publisher: M5Stack（公式）
  - title: M5Stack CoreP4X – An ESP32-P4X IoT controller with a 2.64-inch touchscreen, Ethernet, and optional WiFi 6
    url: https://www.cnx-software.com/2026/12/05/m5stack-corep4x-an-esp32-p4x-iot-controller-with-a-2-64-inch-touchscreen-ethernet-and-optional-wifi-6/
    publisher: CNX Software
  - title: M5Stack CoreP4X Dev Kit with 2.64 inch Display (ESP32-P4)
    url: https://shop.m5stack.com/products/m5stack-corep4x-dev-kit-with-2-64-inch-display-esp32-p4
    publisher: M5Stack（公式ストア）
  - title: M5Stack CoreP4X - 2.64インチ液晶搭載 ESP32-P4開発キット
    url: https://www.switch-science.com/products/11545
    publisher: スイッチサイエンス
  - title: M5Stamp ESP32P4用 Wi-Fi 6 拡張モジュール
    url: https://www.switch-science.com/products/11127
    publisher: スイッチサイエンス
---

M5Stackが、ESP32-P4Xを載せた制御端末「CoreP4X」を公開した。ESP32を使った電子工作で知られるM5Stackの「Core」シリーズの新顔で、タッチ画面・音声・有線LANを1つの小さな筐体にまとめている。価格はM5Stackの公式ストアで59ドル（送料別、2026年12月20日時点）。

## 12月20日の追記：59ドルで発売、国内は11,000円

公開から2週間で分かったことをまとめる。

- **公式ストアの価格は59ドル。** M5Stackの公式ストアに、型番C157として59ドル（送料別）で載っている。12月20日時点で注文できる表示だった
- **国内ではスイッチサイエンスが12月7日に発売した。** 価格は11,000円（税込）。商品ページの発売日は12月7日で、12月20日時点では在庫0の売り切れ。入荷通知の登録を受け付けている
- **Wi-Fiの拡張モジュールは国内で1,331円。** 別売のStamp-AddOn C6 For P4（型番A172）は、スイッチサイエンスで1,331円（税込）。こちらも12月20日時点では売り切れだった。商品ページには、技適マークはモジュール本体ではなくパッケージに表示していると書かれている

## どんな製品か

中心はESP32-P4NRW32X。400MHzのデュアルコアRISC-Vと、40MHzの低消費電力コアを持つ。メモリはPSRAM 32MB、フラッシュは16MB。前面には2.64インチ・480×480の静電容量式タッチ画面（最大5点）を置く。

| 項目 | 内容 |
|---|---|
| SoC | ESP32-P4NRW32X（RISC-V 400MHz×2 + 40MHz×1） |
| メモリ | PSRAM 32MB、フラッシュ16MB |
| 画面 | 2.64インチ、480×480、タッチ対応 |
| 音声 | デュアルMEMSマイク（エコー除去対応）、1Wスピーカー |
| 有線通信 | 10/100Mbps Ethernet |
| 無線 | 本体には無し。2.4GHz Wi-Fi 6は別売のStamp-AddOn C6 For P4で追加 |
| 端子 | USB-C×2、USB-A×1、microSD、Grove、M5-Bus、MIPI CSI（2レーン） |
| ほか | 6軸IMU、RTC、赤外線の送受信、PoE拡張コネクタ |
| 大きさ・重さ | 54.0×54.0×23.5mm、51.7g |
| 価格 | 59ドル（M5Stack公式ストア）、国内はスイッチサイエンスで11,000円（税込）。いずれも2026年12月20日時点 |

特徴は電源管理だ。専用の管理チップで、画面・音声回路・USB・LANなどを個別に切れる。CNX Softwareの記事は、停止時の消費電流を9.59µA、全負荷で約381mAと伝えている（無線モジュール付き、画面最大輝度、スピーカー最大音量の条件）。プログラムはESP-IDF、Arduino IDE、M5Stack独自のUiFlow2で書ける。

用途として公式は、スマートホームの制御パネル、音声対話端末、遠隔監視、産業用HMIを挙げている。ただし、これらは作り手の想定で、第三者の評価はまだない。

## 日本で買える？使える？

**国内では、スイッチサイエンスが12月7日に11,000円（税込）で発売した。**12月20日時点では売り切れで、商品ページで入荷通知の登録を受け付けている。M5Stackの公式ストアでも59ドル（送料別）で売られている（いずれも掲載時点）。

技適は、CoreP4X本体の登録は確認できなかった。本体は無線を内蔵せず、有線LANだけでも動く。Wi-Fiを使うなら別売のStamp-AddOn C6 For P4を足す。こちらはスイッチサイエンスで1,331円（税込）で、商品ページには技適マークをパッケージに表示していると書かれている（12月20日時点では売り切れ）。

再入荷を待たずにタッチ画面付きのコアを使いたいなら、同じM5StackのCore2 V1.3がある。総務省の登録情報に211-260310として載っている。CoreP4Xの高い処理能力や有線LANが目的なら、スイッチサイエンスの入荷通知に登録しておくとよい。

## 注意点

- 国内のスイッチサイエンスでは、本体もWi-Fiモジュールも12月20日時点で売り切れ
- Wi-Fi 6のモジュールは付属しない
