---
title: M5Stack「CoreP4X」、ESP32-P4Xに2.64インチ480×480タッチ画面と有線LANを載せた54mm角の制御端末
slug: m5stack-corep4x-esp32-p4x-touch-controller
seo_title: M5Stack CoreP4Xのスペック、国内で買える？
x_hook: |
  Wi-Fiが付いていないのに、IoT制御端末として売られている。
  M5Stackの「CoreP4X」は54mm角の筐体に2.64インチのタッチ画面と有線LANを収めた。Wi-Fi 6は別売の小さな基板を差して足す。
  ・ESP32-P4X、PSRAM 32MB
  ・マイク2個とスピーカー内蔵
keyword: M5Stack CoreP4X
category: pc
date: 2026-12-05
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
  checked: 2026-12-05
  radio: なし（Wi-Fi 6は別売の拡張モジュールで追加）
  note: CoreP4X本体の登録は確認できない。本体は無線を内蔵せず、Wi-Fiは別売のStamp-AddOn C6 For P4で足す構成。そのモジュール単体の登録も今回は確認できていない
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
    a: CoreP4X本体の登録は総務省の情報では確認できていません。Wi-Fiを使う場合は、拡張モジュール側の技適の表示を確かめる必要があります。
  - q: 日本で買えますか
    a: 国内の取扱店スイッチサイエンスが商品ページを公開しており、12月7日夕方ごろの販売開始予定と案内していました（12月8日時点の検索結果では「未発売」表示・在庫0）。実際に販売が始まったか、円の価格は確認できていません。
  - q: いくらですか
    a: 今回確認できた公式ドキュメントとCNX Softwareの記事には、価格の記載がありません。
japan:
  status: 発売予定
  checked: 2026-12-08
  summary: 国内の取扱店スイッチサイエンスが商品ページ（「未発売」表示・在庫0）を公開し、12月7日夕方ごろの販売開始予定と案内している。12月8日時点で販売が始まったか、円の価格は確認できていない。技適は本体の登録を確認できておらず、Wi-Fiは別売のStamp-AddOn C6 For P4で足す構成。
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
---

M5Stackが、ESP32-P4Xを載せた制御端末「CoreP4X」を公開した。ESP32を使った電子工作で知られるM5Stackの「Core」シリーズの新顔で、タッチ画面・音声・有線LANを1つの小さな筐体にまとめている。価格と発売日は、公式ドキュメントとCNX Softwareの記事では確認できなかった。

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

特徴は電源管理だ。専用の管理チップで、画面・音声回路・USB・LANなどを個別に切れる。CNX Softwareの記事は、停止時の消費電流を9.59µA、全負荷で約381mAと伝えている（無線モジュール付き、画面最大輝度、スピーカー最大音量の条件）。プログラムはESP-IDF、Arduino IDE、M5Stack独自のUiFlow2で書ける。

用途として公式は、スマートホームの制御パネル、音声対話端末、遠隔監視、産業用HMIを挙げている。ただし、これらは作り手の想定で、第三者の評価はまだない。

## 日本で買える？使える？

**国内の販売ページは、今回の調べでは見つかっていない。ただ、M5Stackの製品は国内で買えるものが多く、同系統の製品には国内で扱われた実績がある。**M5Stackの製品は国内の販売店で扱われており、同じESP32-P4系のStamp-P4とTab5は国内で扱われた実績がある。ただしCoreP4Xの国内取り扱いは未確認だ。

技適は、CoreP4X本体の登録は確認できなかった。本体は無線を内蔵せず、有線LANだけでも動く。Wi-Fiを使うなら別売のモジュールを足すことになり、そのモジュール側の技適の表示が日本で使う条件になる。今回、モジュール単体の登録は確認できていない。

同じM5Stackの、今日から国内で買えるタッチ画面付きコアなら、Core2 V1.3がある。総務省の登録情報に211-260310として載っている。CoreP4Xの高い処理能力や有線LANが目的なら、国内の取り扱いを待つことになる。国内の取り扱いとモジュール側の技適が確認できたら追記する。

## 注意点

- 価格・発売日は、公式ドキュメントでは確認できなかった
- Wi-Fi 6のモジュールは付属しない
