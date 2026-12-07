---
title: Waveshare「ESP32-S3-ePaper-1.69-ER2」は丸い6色電子ペーパーを載せた腕時計型の開発キット、公式ストアで26.99ドルから
slug: waveshare-esp32-s3-epaper-1-69-round-kit
seo_title: Waveshare 丸型電子ペーパー開発キット、27ドルから
x_hook: |
  腕時計の形をしているのに、時計アプリは付いていない。
  Waveshareの開発キット「ESP32-S3-ePaper-1.69-ER2」。丸い6色電子ペーパー、マイク2つ、スピーカー、RTCまで載って公式ストアで26.99ドルから。
  ・ESP32-S3、Wi-Fi・Bluetooth LE
  ・USB-C、リチウム電池の充放電に対応
keyword: 丸型電子ペーパー
category: weird
date: 2026-12-08
kicker: Waveshareが、1.69インチ・400×400画素の丸い6色電子ペーパーを載せたESP32-S3搭載ボード「ESP32-S3-ePaper-1.69-ER2」を出した。腕時計に似た形で、マイク・スピーカー・6軸センサー・RTCを備え、公式ストアの価格は26.99ドルから。
tags:
- Waveshare
- ESP32-S3
- 電子ペーパー
- 開発ボード
images:
- url: "https://raw.githubusercontent.com/waveshareteam/ESP32-S3-ePaper-1.69-ER2/main/docs/images/ESP32-S3-ePaper-1.69-ER2-1.webp"
  caption: 表面。丸い電子ペーパーの上下にバンド用の固定ねじ穴が付き、腕時計のような形をしている。表示はサンプルのイラスト
- url: "https://docs.waveshare.com/assets/images/ESP32-S3-ePaper-1.69-ER2-details-intro-88fc1a9861cb1c9c39c7db5a8894b109.webp"
  caption: 裏面の基板。左はmicroSDスロットやチップ類、右はUSB-Cとバッテリー・スピーカー用コネクタ、マイク、ボタン
credit: Waveshare 公式ドキュメント・公式GitHub
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-08
  radio: Wi-Fi 2.4GHz / Bluetooth 5 LE
  note: ボード単体の技適番号は公式情報で確認できず、総務省DBでも型番では見つからなかった
sources:
- title: ESP32-S3 watch-like development kit features 1.69-inch full color round e-paper display（CNX Software）
  url: https://www.cnx-software.com/2026/12/07/esp32-s3-watch-like-development-kit-features-1-69-inch-full-color-round-e-paper-display/
  publisher: CNX Software
- title: ESP32-S3-ePaper-1.69-ER2（Waveshare 公式ドキュメント）
  url: https://docs.waveshare.com/ESP32-S3-ePaper-1.69-ER2
  publisher: Waveshare（公式）
- title: waveshareteam/ESP32-S3-ePaper-1.69-ER2（Waveshare 公式GitHub）
  url: https://github.com/waveshareteam/ESP32-S3-ePaper-1.69-ER2
  publisher: Waveshare（公式）
alternatives:
  - name: M5Stack CoreS3
    why: 同じESP32-S3搭載の開発キットで、国内の販売店（マルツ）が在庫を持つ。電子ペーパーではなく2.0インチのカラー液晶だが、まず国内で動くESP32-S3機を試したい人向け。
    url: https://item.rakuten.co.jp/marutsuelec/2727519/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2727519_2.jpg"
faq:
- q: ESP32-S3-ePaper-1.69-ER2はいくらですか
  a: CNX Softwareによると、Waveshare公式ストアで26.99〜27.99ドル、AliExpressで31.99〜32.99ドル、Amazonで37.99〜38.99ドルです（2026年12月7日付の記事の値。送料・税別）。
- q: 日本で買えますか
  a: 日本の販売店での取り扱いは確認できていません。Waveshareの公式ストアやAliExpressから個人で取り寄せる形になります。
- q: 技適は取得していますか
  a: 確認できていません。ボード単体の技適番号は公式情報になく、総務省のデータベースにも型番では見つかりませんでした。
- q: 腕時計として使えますか
  a: 腕時計向けのアプリは付属していません。CNX Softwareは、Waveshareの開発キットとして腕時計用の特定のアプリは無いと書いています。出荷時はAI音声デモ（XiaoZhi）が入っています。
---

Waveshareが、丸いフルカラー電子ペーパーを載せたESP32-S3搭載の開発キット「ESP32-S3-ePaper-1.69-ER2」を出した。CNX Softwareが2026年12月7日に、丸形のカラー電子ペーパーを載せたESP32-S3の開発キットはこれまで見たことがなかったとして紹介している。製品ではなく、自分でプログラムを書くための基板である。

## どんな基板か

表示は1.69インチ、400×400画素の6色電子ペーパー。Waveshareの公式GitHubの説明による。基板は腕時計に似た形で、上下にバンドを付けられそうな固定穴がある。

| 項目 | 内容 |
|---|---|
| チップ | ESP32-S3（2.4GHz Wi-Fi、Bluetooth 5 LE） |
| メモリ | 32MBフラッシュ、8MB PSRAM |
| 表示 | 1.69インチ 400×400画素 6色電子ペーパー |
| センサー | 6軸モーションセンサー（QMI8658）、RTC（PCF85063） |
| 音声 | マイク2基、スピーカー（CNXは8Ω・1Wのものを掲載） |
| そのほか | USB-C、microSDスロット、3.7Vリチウム電池コネクタ（PMICで充放電） |

出荷時のファームウェアは、AI音声アシスタント「XiaoZhi」のデモ。ArduinoとESP-IDFのサンプルがGitHubにあり、RTC・加速度センサー・microSD・音声・電子ペーパーの表示を試せる。CNX Softwareは、腕時計のようでも、時計用のアプリは付いていないと書く。表示の更新にかかる時間は、取得した資料に数字が無く確認できていない。

## 価格

| 購入先 | 価格（2026年12月7日付のCNX Software記事） |
|---|---|
| Waveshare公式ストア | 26.99〜27.99ドル |
| AliExpress | 31.99〜32.99ドル |
| Amazon | 37.99〜38.99ドル |

CNX Softwareによると、AliExpressの2つの価格は電池なし・ありの順。ほかの店の価格差の内訳は確認できていない。送料と税は含まない。

## 日本で買える？使える？

**日本の販売店での取り扱いは、掲載時点で見つけられていない。** WaveshareはLCDモジュールなど別の製品を日本円表示で売っているが、この電子ペーパー版の国内販売は確認できなかった。公式ストアかAliExpressから取り寄せる形になる。

Wi-FiとBluetoothを内蔵した無線機器なので、国内で電波を出す使い方では技適が論点になる。ボード単体の技適番号は公式情報になく、総務省のデータベースでも型番では見つからなかった。机上で電波を出さずに表示だけ試すなら問題は小さいが、屋外や常用ではその点を理解してから使いたい。

国内で動くESP32-S3機を先に触りたい人は、国内の販売店が在庫を持つM5Stack CoreS3が選べる。電子ペーパーではなく液晶だが、同じチップで同じ開発環境の入口になる。丸い電子ペーパーそのものを試したいなら、取り寄せを待つことになる。
