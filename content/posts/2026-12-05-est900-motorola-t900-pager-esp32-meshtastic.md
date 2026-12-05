---
title: EST900、Motorola T900ポケベルの基板をESP32-S3に載せ替え、Meshtasticと携帯のSMSに対応。基板99ドル、完成品229ドル
slug: est900-motorola-t900-pager-esp32-meshtastic
seo_title: EST900は99ドルから、T900ポケベルが復活
x_hook: |
  2000年のポケベルが、LoRaメッシュ網のノードになった。
  「EST900」はMotorola T900の基板をESP32-S3に載せ替え、元の液晶とキーボードをそのまま使う。基板だけなら99ドル。
  ・Meshtasticに対応
  ・AndroidのSMSも読み書きできる
keyword: EST900 T900
category: weird
date: 2026-12-05
kicker: 個人開発者が、2000年ごろのMotorola Talkabout T900の基板をESP32-S3の新基板に載せ替える「EST900」を予約受付中だ。元の液晶・キーボード・筐体はそのままで、Bluetooth、Wi-Fi、Meshtastic（LoRa）に対応する。基板のみ99ドル、完成品229ドル。
tags:
  - EST900
  - Motorola T900
  - Meshtastic
  - ポケベル
  - LoRa
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-05
  radio: Bluetooth LE / Wi-Fi / LoRa（Meshtastic）
  note: 製品は個人開発の予約段階で、型番・LoRaの周波数帯・認証の情報が公式ページに見当たらない
alternatives:
  - name: M5Stack Unit C6L（Meshtasticユニット）
    why: LoRa（868〜923MHz）とMeshtasticに対応するM5Stack製のユニットで、技適の登録（211-250603）がある。国内の電子部品店で買え、Meshtasticを国内で試す入口になる。
    url: https://item.rakuten.co.jp/marutsuelec/3725780/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/3725780_2.jpg"
faq:
  - q: EST900はいくらですか
    a: Hackadayの記事によると、完全に実装された基板が99ドル、ポケベルとして組み上げた完成品が229ドルです。基板のみの予約は2027年3月の出荷予定とされています。2026年12月5日時点の情報です。
  - q: 何ができますか
    a: 公式ページによると、AndroidのBluetooth LE経由でSMSの読み書き、通話の通知、Google Calendar、Meshtasticのメッセージ送受信ができます。EST900同士のメッセージ機能「ESTnet」も用意されます。
  - q: 技適は取得していますか
    a: 公式ページには、型番・LoRaの周波数帯・認証についての記載が見当たりません。日本で電波を出す場合は技適が必要ですが、掲載時点で確認できていません。
  - q: 日本で買えますか
    a: 国内の販売元は見つかっていません。海外のストアで予約を受け付けていますが、日本への発送は今回確認できていません。
images:
  - url: "https://est900.com/assets/prototype-batch-2026-11/three-installed-units-800.jpg"
    caption: 新基板を組み込んだ試作機3台。赤・青・黒の透明筐体で、液晶に「Send Message」などのメニューが出ている
  - url: "https://est900.com/assets/est900-pcb-angle.png"
    caption: EST900の基板を斜めから見たレンダリング
credit: EST900 公式サイト
sources:
  - title: EST900 — A new message from the past.（公式）
    url: https://est900.com/
    publisher: EST900（公式）
  - title: The EST900 write-up（公式の開発記）
    url: https://est900.com/writeup
    publisher: EST900（公式）
  - title: Meshtastic Pager Rebuild Gets Phone Pairing, Product Launch
    url: https://hackaday.com/2026/12/04/meshtastic-pager-rebuild-gets-phone-paring-product-launch/
    publisher: Hackaday
---

個人開発者が、Motorola「Talkabout T900」の中身を新しい基板に入れ替える「EST900」を予約受付している。T900は2000年ごろの両方向ポケベルで、QWERTYキーボードと小さな液晶を持つ。EST900は、その元の筐体・液晶・キーボード・バイブレーターを残し、論理基板だけをESP32-S3のものに替える。個人の開発で、会社が量産する製品ではない点は押さえておきたい。

## 何が変わるか

公式の説明では、基板はESP32-S3-WROOM-1-N16R8（フラッシュ16MB、PSRAM 8MB）を使う。足される機能は次のとおり。

- **携帯との連携**: AndroidとBluetooth LEで接続し、携帯のSMSの読み書き、着信の通知、Google Calendarの予定表示ができる（Androidのみ）
- **Meshtastic（LoRa）**: LoRaによるメッシュ網Meshtasticのメッセージ、チャンネル、ノード表示に対応
- **ESTnet**: EST900同士のメッセージ。近くならそのまま、離れていればWi-Fi経由
- **そのほか**: ゲーム（Snake）、電卓、天気、メモ。電池は3.7Vのリチウムイオンを元の電池室に入れ、複数日の持ちを設計目標としている（実測値ではない）

作り手は、元の基板の外形と接点位置に合わせて作り、約5分で載せ替えられることを目指している。ただし電池の収まりやUSB-Cの位置は、公式ページ自体が「ハードウェアの検証が必要」としている段階だ。OTA更新も、計画はあるが未テストとされる。2026年11月24日に試作基板の第1ロットが届き、複数のT900に組み込んだと報告している。

## 価格と条件

| 内容 | 価格 | 備考 |
|---|---|---|
| 基板のみ | 99ドル | 元のT900本体が別に必要。予約は2027年3月の出荷予定 |
| 完成品（ポケベルとして組み上げ） | 229ドル | 未使用のT900筐体部品を使う |

価格はHackadayの記事による2026年12月5日時点の値で、完成品の出荷時期は今回確認できていない。ファームウェアのソースは公開する予定で、基板設計の公開は予定されていないとHackadayは伝えている。

## 日本で買える？使える？

**国内の販売元は見つかっておらず、日本への発送も今回確認できていない。日本で使うには、920MHz帯と技適に対応した版が要る。**

無線は、Bluetooth LE、Wi-Fi、LoRaを使う。公式ページには型番、LoRaの周波数帯、認証の記載が見当たらず、技適は確認できなかった。日本でLoRaを使うには、国内の周波数帯（920MHz帯）に対応し、技適を取得した機器を選ぶ必要がある。海外向けの周波数設定のまま出荷される場合は、そのままでは国内で使えない。

海外メーカーが日本発売に合わせて国内向けの周波数と技適を整えるのはよくあることで、この製品も国内向けの案内が出れば状況は変わる。日本上陸を待つうえで、まだ分かっていないのは、国内の販売元、日本向けの周波数設定、技適の取得の3つだ。

Meshtasticを国内で試したいだけなら、技適の登録があるM5Stack Unit C6Lのような機器が先に選べる。ポケベルの外見と打ち心地が目的なら、国内向けの案内（周波数帯と技適）が出るのを待つことになる。日本向けが出たら追記する。

## 注意点

- 個人開発の予約段階で、公式ページに「開発中」の記載が多い
- 価格は2026年12月5日時点のHackadayの記事による
- ベースになるT900を別に用意する場合、本体の入手は自分で行う
