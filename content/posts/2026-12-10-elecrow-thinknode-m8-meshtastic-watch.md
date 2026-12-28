---
title: Elecrow ThinkNode M8 — 携帯圏外でも文字が届く、E-Ink画面のMeshtastic腕時計が53ドル
seo_title: "ThinkNode M8は53ドル、日本で使える？"
slug: elecrow-thinknode-m8-meshtastic-watch
keyword: ThinkNode M8
category: smartphone
date: 2026-12-10
kicker: Elecrowが、LoRa無線とGPSを積んだMeshtastic対応の腕時計「ThinkNode M8」を出した。1.54インチのE-Ink画面と900mAhのバッテリーを備え、直販価格は53.01ドル。
x_hook: |
  タッチ操作ができない腕時計。
  Elecrowの「ThinkNode M8」は、側面のダイヤルで定型文を選び、基地局なしで仲間に送るLoRa端末。1.54インチのE-Inkと900mAhを積み、53ドル（約8,000円）。
tags:
- Elecrow
- ThinkNode M8
- Meshtastic
- LoRa
- スマートウォッチ
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-10
  radio: "LoRa 868/915MHz / Bluetooth 5.4 / GPS"
  note: "総務省DBで事業者名「Elecrow」と型式「ThinkNode」を引いて該当なし（2026-12-10）"
images:
- url: "https://elecrow.com/wiki/assets/images/ThinkNode_M8_Meshtastic_Wearable_Watch_with_1.54inch_E-Ink_Display/ThinkNode-M8.webp"
  caption: 本体の斜め前。四角い画面にMeshtasticの起動画面を表示し、右側面にダイヤル、四隅に赤い目印がある
- url: "https://elecrow.com/wiki/assets/images/ThinkNode_M8_Meshtastic_Wearable_Watch_with_1.54inch_E-Ink_Display/ThinkNode-M8-controls.webp"
  caption: 各部の名称。1.54インチE-Ink、ブザー、回転ダイヤル、リセットボタン、ファンクションボタン、シリコンバンド
credit: Elecrow 公式ウィキ（ThinkNode M8）
faq:
- q: 日本で買えますか
  a: Elecrowの直販サイトや海外の販売店で買えますが、掲載時点で日本の国内販売は確認できていません。売られているのは868MHz（欧州）と915MHz（米国）向けです。
- q: 技適は取得していますか
  a: 2026年12月10日に総務省の技適データベースを事業者名「Elecrow」と型式「ThinkNode」で引きましたが、見つかりませんでした。
- q: いくらですか
  a: Elecrowの直販サイトで53.01ドルです（CNX Softwareの報道による、2026年12月10日時点）。AliExpressの一部の販売者は60ドル台からです。
- q: バッテリーはどのくらい持ちますか
  a: 900mAhのバッテリーを積んでいますが、Elecrowは詳しい持続時間を示していません。
clips:
- file: elecrow-thinknode-m8-meshtastic-watch/spin.mp4
  caption: "圏外の腕時計に文字が届く（ThinkNode M8）"
  credit: "Elecrow 公式 YouTube"
  source: "https://www.youtube.com/watch?v=Rz5i1q_si2w"
- file: elecrow-thinknode-m8-meshtastic-watch/wrist.mp4
  caption: "ダイヤルで定型文を送る（1.54インチE-Ink）"
  credit: "Elecrow 公式 YouTube"
  source: "https://www.youtube.com/watch?v=Rz5i1q_si2w"
sources:
- title: "Elecrow ThinkNode M8 – An nRF52840 LoRa/Meshtastic smartwatch with a 1.54-inch E-Ink display and GPS"
  url: https://www.cnx-software.com/2026/12/10/elecrow-thinknode-m8-an-nrf52840-lora-meshtastic-smartwatch-with-a-1-54-inch-e-ink-display-and-gps/
  publisher: CNX Software
- title: "ThinkNode M8 Meshtastic Wearable Watch with 1.54inch E-Ink Display"
  url: https://www.elecrow.com/wiki/ThinkNode_M8_Meshtastic_Wearable_Watch_with_1.54inch_E-Ink_Display.html
  publisher: Elecrow
alternatives:
- name: "GARMIN Instinct 3 Dual Power 45mm"
  why: "GPSを積んだ屋外向けの腕時計で、国内の家電量販店が扱っている。ソーラー充電とSuicaに対応する。圏外で仲間に文字を送る機能は無いが、位置の記録と軌跡の確認は今日から使える。"
  url: https://item.rakuten.co.jp/jism/0753759345624-51-58596-n/
  merchant: rakuten
  image: "https://thumbnail.image.rakuten.co.jp/@0_mall/jism/cabinet/0462/0753759345624.jpg"
  picked: 2026-12-28
---

**ThinkNode M8** は、携帯電話の電波が届かない場所でも、LoRa無線でメッセージと位置を仲間に送れる腕時計だ。Elecrowが発売し、Meshtasticのファームウェアを書き込んだ状態で届く。報じたのは CNX Software で、このほかの報道は確認できていない。

## 何ができるか

通信には Semtech SX1262 の LoRa 送受信機を使う。対応する周波数は868MHz（欧州）と915MHz（米国）で、送信出力は最大22dBm。スマホとはBluetooth 5.4で接続し、公式のMeshtasticアプリ（Android・iOS）で設定やメッセージの送受信、位置の共有ができる。

画面は200×200の1.54インチE-Inkで、タッチには対応しない。操作は回転ダイヤルと物理ボタンで行い、腕時計だけでも届いたメッセージを読み、定型文を選んで送れる。バックライトの明るさは調整できる。

LoRaスマートウォッチとしては、LILYGO の T-Watch S3 Plus や T-Watch Ultra が先にあるが、あちらはESP32-S3とカラータッチ画面だ。M8はnRF52840とE-Inkの組み合わせで、CNX Softwareは消費電力を抑えやすいと見ている。ただし Elecrow は電池持ちの数字を出していない。

## スペック

| 項目 | 内容 |
|---|---|
| SoC | Nordic nRF52840（Arm Cortex-M4F、64MHz） |
| LoRa | Semtech SX1262、868MHz / 915MHz |
| 測位 | GPS内蔵 |
| 画面 | 1.54インチ E-Ink、200×200、タッチなし、バックライトあり |
| 接続 | Bluetooth 5.4 LE、USB（4ピンのマグネット式、USB-Cケーブルで充電・書き込み） |
| センサー | 3軸加速度、RTC |
| バッテリー | 900mAh |
| 本体 | 60.3×44.3×15.5mm、80g、亜鉛合金とプラスチック、シリコンバンド |
| 防水 | 日常防水（IPの等級は非公開） |
| 価格 | 53.01ドル（Elecrow直販、掲載時点） |

CNX Softwareによると、寸法と動作温度はユーザーマニュアルと製品ページで数字が食い違っていて、上の表は製品ページの値だ。付属品はシリコンバンド、マグネット式の充電ケーブル、クイックスタートカード。

## 日本で買える？使える？

**今の海外版は、日本ではそのまま使えません。920MHz帯の版と技適が出るかどうかが鍵になります。**

掲載時点で、日本の国内販売は確認できていません。売られている版は868MHzと915MHzで、日本で免許不要のLoRaに使う920MHz帯とは周波数が違います。技適も、2026年12月10日に総務省のデータベースを「Elecrow」と型式「ThinkNode」で引いて見つかりませんでした。海外メーカーが日本発売に合わせて技適を取るのはよくあることですが、M8について日本向けの予定は出ていません。

日本上陸を待つうえで、まだ分かっていないことは次のとおりです。

- 日本向けの920MHz帯の版が出るか
- 技適を取るか
- 国内で正規に売られるか

仲間と圏外で連絡を取りたいなら、いま手に入るのは国内の特定小電力トランシーバーのような技適取得済みの無線機です。文字ではなく声のやりとりになりますが、そのまま使えます。位置の記録だけなら、下のGPS腕時計が代わりになります。Meshtastic端末は2台以上で成り立つので、買うなら仲間の分も要ることは覚えておいてください。M8のような日本向けの版が出たら、このページで追記します。
