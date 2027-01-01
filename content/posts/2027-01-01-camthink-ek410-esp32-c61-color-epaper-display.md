---
title: CamThink EK410、ESP32-C61を載せた7.09インチ6色電子ペーパー表示器。5,000mAhで半年持ち、139ドル
slug: camthink-ek410-esp32-c61-color-epaper-display
seo_title: CamThink EK410は139ドルの6色電子ペーパー
x_hook: |
  画像を1日1回だけ更新すれば、電池が半年持つ表示器。
  CamThinkの「EK410」は7.09インチの6色電子ペーパーに、Wi-Fi 6対応のESP32-C61を組み合わせた。
  ・5,000mAh、ファームはオープンソース
  ・139ドル（約2万円）
keyword: EK410
category: pc
date: 2027-01-01
kicker: CamThink が、ESP32-C61 を載せた7.09インチの6色電子ペーパー表示器「EK410」を出しました。Wi-Fi 6とBluetooth LE 5.0を備え、5,000mAhの電池は1日1回の更新で最長6か月とされ、公式ストアの価格は139ドルです。
tags:
  - CamThink
  - EK410
  - 電子ペーパー
  - ESP32-C61
  - IoT
giteki:
  status: 確認できない
  number: []
  checked: 2027-01-01
  radio: Wi-Fi 6 / Bluetooth LE 5.0
  note: 総務省DBでCamThinkの登録を確認できず。公式の記載はCE / FCC / NDAA
origin: SZX 深圳
alternatives:
  - name: Santek EZ Sign NFC 4.2インチ 4色
    why: 会議室の表示や卓上POPに使う電子ペーパー表示器。電池不要でスマホのNFCから書き換えられ、国内の販売元が日本語のアプリと案内を出している。Wi-Fiを使わないため無線の技適を気にせず使える。
    url: https://item.rakuten.co.jp/santekjp/ezsign-standard/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/santekjp/cabinet/epaperdisplay/epaperdisplaynfc/ezsign4i4c/imgrc0162817047.jpg"
images:
  - url: "https://www.camthink.ai/resource/ek410-front-view.webp"
    caption: 正面。黒いフレームに6色の電子ペーパーを収めた卓上型。画面は公式のサンプル画像
  - url: "https://www.camthink.ai/resource/ek410-with-stand.webp"
    caption: 背面。支柱を出して立てる。リセットボタン、LED、microSDの表記が見える
credit: CamThink 公式ストア
clips:
- file: camthink-ek410-esp32-c61-color-epaper-display/colors.mp4
  caption: "額縁の中身が6色に変わる（CamThink EK410）"
  credit: "CamThink 公式 YouTube"
  source: "https://www.youtube.com/watch?v=fNgazm6XlvQ"
sources:
  - title: "EK410 7.09-inch Full-Color E-Paper Display（CamThink 公式ストア）"
    url: https://www.camthink.ai/store/ek410-e-paper-display/
    publisher: CamThink
  - title: "CamThink EK410 – A fully integrated ESP32-C61-based 7.09-inch color e-paper display（CNX Software）"
    url: https://www.cnx-software.com/2026/12/31/camthink-ek410-a-fully-integrated-esp32-c61-based-7-09-inch-color-e-paper-display/
    publisher: CNX Software
faq:
  - q: EK410 はいくらですか
    a: 公式ストアの価格は139ドルで、通常価格は188ドルです。セールは2027年1月7日（UTC+8）までと表示されています。2027年1月1日時点の値で、送料は含みません。
  - q: 技適は取得していますか
    a: 確認できていません。公式が挙げている認証はCE、FCC、NDAAで、総務省のデータベースでもCamThinkの登録は見つかりませんでした。
  - q: 日本で買えますか
    a: 公式ストアで販売されていますが、日本向けの配送条件は確認できていません。国内の販売元も確認できていません。
---

EK410 は、CamThink が公式ストアで販売している電池式の6色電子ペーパー表示器です。CamThink は Edge AI カメラの「NeoEyes」で知られる会社で、EK410 は会議室、イベント、店頭の表示などを想定した製品です。2027年1月1日時点の公式ストアの価格は139ドルで、通常価格は188ドルです。

## 仕様

| 項目 | 内容（公式・CNX Softwareの記載） |
|---|---|
| ディスプレイ | 7.09インチ E Ink Spectra 6（黒・白・赤・黄・青・緑） |
| 解像度 | 1200×1600（縦）、282ppi。ファームの既定キャンバスは1600×1200（横） |
| SoC | Espressif ESP32-C61HR2（RISC-V 単一コア、最大160MHz） |
| メモリ・保存 | 2MB PSRAM、16MB NORフラッシュ、microSDスロット |
| 無線 | Wi-Fi 6（802.11ax）、Bluetooth LE 5.0（初期設定用） |
| バッテリー | 5,000mAh、USB-C充電。1日1回の更新で最長6か月 |
| 寸法・重さ | 185×149×14mm、280g |
| 更新 | 全面リフレッシュのみ。通常25〜35秒で、動画は不可 |

最後に表示した画像は、電源が無くても残ります。表示の入れ替えは、本体のWebコンソールからの画像アップロード、MQTT、HTTPなどで行い、ブラウザには画像変換とレイヤー式のエディタがあります。ファームはESP-IDF 5.5.xベースのオープンソースで、GitHubに公開されています。CNX Softwareによれば、ESP32-C61を使った電子ペーパー表示器は、同誌が見る限りこれが初めてです。

## 買う前に確認したいこと

公式ストアの販売ページは、日本向けの送料や関税、保証の窓口を明記していません。ストアの画像の一部には「4.1-inch」と読める記載があり、本文の7.09インチと食い違っています。仕様は本文とCNX Softwareの値に従いましたが、購入前にストアで確認してください。動画のような頻繁な更新はできず、色の切り替えには数十秒かかります。

## 日本で買える？使える？

**今の EK410 は、国内の販売元も技適も確認できていない。日本向けの型番が出るかどうかが鍵になる。**

EK410 はWi-FiとBluetoothを使う無線機器です。公式が挙げる認証はCE、FCC、NDAAで、総務省のデータベースでは CamThink の登録を見つけられませんでした。日本国内でWi-Fiを使って運用するには技適が前提になります。

海外メーカーが日本発売に合わせて技適を取るのはよくあることで、Gadget Terminal が先に紹介した製品にも、公開後に日本で発売や予約が始まったものがあります。

日本上陸を待つうえで、まだ分かっていないことは次のとおりです。

- 日本向けの型番が出るか
- 技適を取るか
- 国内で正規に売られるか

今すぐ会議室や机の表示を電子ペーパーにしたい人には、スマホのNFCで書き換える国内販売の電子ペーパー表示器が選べます。Wi-Fiを使わないため無線の技適は気にしなくてよい代わりに、色数は4色で、MQTT連携のような自動更新はできません。EK410 の技適や国内販売の動きがあれば追記します。
