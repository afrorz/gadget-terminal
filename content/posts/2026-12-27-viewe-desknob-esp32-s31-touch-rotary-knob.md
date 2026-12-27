---
title: VIEWE DeskNob、ESP32-S31搭載の2.1インチ丸型タッチ画面つきスマートノブ。公式ストアで49.99ドルから
slug: viewe-desknob-esp32-s31-touch-rotary-knob
seo_title: VIEWE DeskNobは49.99ドル、ESP32-S31ノブ
x_hook: |
  音量つまみに、画面とスピーカーとZigbeeが入っている。
  VIEWE「DeskNob」は2.1インチの丸型タッチ画面を回せるノブにしたESP32-S31機で、49.99ドル（約7千円）から。
  ・Wi-Fi 6、Bluetooth 5.4、Zigbee/Thread対応
  ・マイク、スピーカー、RGB LED12個
keyword: DeskNob
category: weird
date: 2026-12-27
kicker: 中国のVIEWEが、2.1インチ・360×360の丸型タッチ画面を回して使うスマートノブ「DeskNob」を出した。チップはESP32-S31で、Wi-Fi 6とBluetooth 5.4に加えZigbeeとThreadも使える。公式ストアの価格は49.99ドルから。
tags:
  - VIEWE
  - DeskNob
  - ESP32-S31
  - スマートホーム
  - 自作
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-27
  radio: Wi-Fi 6 / Bluetooth 5.4 / Zigbee・Thread（802.15.4）
  note: 総務省DBで「VIEWE」名義の登録は見つからなかった
origin: SZX 深圳
alternatives:
  - name: M5Stack CoreS3 SE
    why: 同じESP32系のタッチ画面つき開発キットで、国内の電子部品店（マルツ）が在庫を持つ。丸型でもノブでもないが、ESP-IDFやArduinoでの試作を今日から始められる。
    url: https://item.rakuten.co.jp/marutsuelec/2834545/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2834545_2.jpg"
images:
  - url: "https://raw.githubusercontent.com/VIEWESMART/VIEWE-DesKnob/main/images/VIEWE-DesKnob_Hero_EN.png"
    caption: 公式が示す6つの用途（スマートホーム、会議操作、AIアシスタント、キッチン家電、産業用HMI、工作・教育）のイメージ図
  - url: "https://raw.githubusercontent.com/VIEWESMART/VIEWE-DesKnob/main/images/exploded.png"
    caption: 画面、リング、基板、バッテリー室が重なる分解図
credit: VIEWE 公式GitHubリポジトリ
sources:
  - title: VIEWE DeskNob – A $50 ESP32-S31 smart rotary knob with a 2.1-inch touchscreen, Wi-Fi 6, Zigbee and Thread
    url: https://www.cnx-software.com/2026/12/26/viewe-desknob-a-50-esp32-s31-smart-rotary-knob-with-a-2-1-inch-touchscreen-wi-fi-6-zigbee-and-thread/
    publisher: CNX Software
  - title: VIEWE-DesKnob（VIEWE 公式GitHub）
    url: https://github.com/VIEWESMART/VIEWE-DesKnob
    publisher: VIEWE
  - title: Desknob（VIEWE 公式製品ページ）
    url: https://viewedisplay.com/product/desknob/
    publisher: VIEWE
faq:
  - q: DeskNobはいくらですか
    a: VIEWEの公式ページでは49.99〜58.99ドルの幅で表示されています。どの構成がどの価格かは確認できていません。掲載時点（2026年12月27日）の値です。
  - q: 何ができますか
    a: 2.1インチの丸型タッチ画面とノブ操作、マイク、スピーカー、RGB LEDを備え、スマートホーム操作や音量調整、音声アシスタント、独自のHMI開発に使えると公式は説明しています。ESP-IDFとLVGLで開発します。
  - q: 技適は取得していますか
    a: 総務省のデータベースでVIEWE名義の登録は見つかりませんでした。Wi-Fi 6とBluetooth 5.4を内蔵するため、国内で無線を使うなら確認が必要です。
---

中国のディスプレイメーカー VIEWE が、プログラムで中身を作れるスマートノブ「DeskNob」を出しました。公式ストアの価格は 49.99〜58.99 ドルで、CNX Software は「50ドル」と紹介しています。掲載時点（2026年12月27日）の情報です。

## どんな製品か

直径 68mm、重さ約160gの円柱形で、上面が 2.1 インチ・360×360 の丸型IPSタッチ画面です。本体を回すと回転入力になり、画面のタッチと組み合わせて操作します。チップは Espressif の ESP32-S31 で、CNX は VIEWE が出した2つ目の S31 搭載ボードだと書いています。

| 項目 | 内容 |
|---|---|
| チップ | ESP32-S31（RISC-Vデュアルコア最大320MHz） |
| メモリ | PSRAM 16MB、フラッシュ 16MB、microSDスロット |
| 無線 | Wi-Fi 6（2.4GHz）、Bluetooth 5.4、802.15.4（Zigbee 3.0 / Thread 1.4） |
| 画面 | 2.1インチ丸型IPS、360×360、静電容量タッチ |
| 音声 | マイク、スピーカー |
| その他 | RGB LED 12個、750mAhバッテリー、USB-C |
| 筐体 | 黒または銀、樹脂または金属のドック |

CNX によれば、基板は本体側のコアボードとドック側の2枚構成です。ドック基板を自作の基板に置き換えて、独自用途に使うこともできます。USB-C は差す向きで機能が変わり、片側はプログラミングとデバッグ、反対側は USB オーディオ・ストレージ・HID に対応します。

## 開発環境

ESP-IDF と LVGL で開発します。回路図、設計図、データシート、ピン割り当て、サンプルコードが公開されています。CNX は、ESP32-S31 が Espressif のドキュメント上でまだ「プレビュー」扱いであること、ただしこれは近く「サポート対象」に変わる見込みであることも伝えています。

## 日本で買える？使える？

**今は国内の販売元がなく、入手は個人輸入になります。技適が確認できれば、日本でも使いやすくなります。**

入手先は VIEWE の公式ストアか、AliExpress などです。Wi-Fi 6、Bluetooth 5.4、Zigbee/Thread を内蔵する製品ですが、総務省のデータベースで VIEWE 名義の登録は見つかりませんでした。海外メーカーが日本向けに技適を取ることはよくあります。

日本上陸を待つうえで、まだ分かっていないことは次のとおりです。

- 技適を取るか
- 国内で正規に売られるか

今日から ESP32 系の試作を始めたい人には、国内で在庫のある M5Stack の開発キットが近い選択肢です。個人輸入で手に入れる場合は、技適つきの製品で代替するか、屋内の試作にとどめるかを、使う前に判断してください。日本向けが出たら追記します。
