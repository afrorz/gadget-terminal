---
title: HeyPCBがOura Ring 4に着想したオープンソースのスマートリング「Aura」を公開、基板もCADも編集できる
slug: heypcb-aura-open-source-smart-ring
seo_title: オープンソースのスマートリングAuraとは
x_hook: |
  スマートリングの設計図が、そのまま配られている。
  HeyPCBの「Aura」は、リングと充電ケースの基板・CAD・組み立てデータを公開。ブラウザ上で改造もできる。
  ・Nordic nRF54L15搭載
  ・心拍・動き・温度センサー
keyword: Aura Ring
category: smartphone
date: 2026-12-23
modified: 2026-12-25
kicker: HeyPCBが、Oura Ring 4に着想したスマートリングと充電ケースを一から作り直し、基板・CAD・組み立てデータをオープンソースで公開した。ただし12月25日の時点で、公式の公開ページは見られなくなっている。
tags:
- HeyPCB
- Aura Ring
- スマートリング
- オープンソース
- ウェアラブル
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-23
  radio: Bluetooth
  note: 製品として販売されておらず、型番も無い
embeds:
- type: youtube
  id: k22PUHbrJWQ
  caption: 公開時の公式写真で、リングと充電ケースの中身を紹介した動画（Gadget Terminal）
sources:
- title: This open-source smart ring is inspired by the Oura Ring 4
  url: https://www.gsmarena.com/this_opensource_smart_ring_is_inspired_by_the_oura_ring_4-news-76011.php
  publisher: GSMArena
alternatives:
- name: RingConn スマートリング Gen2
  why: 国内の公式ストアで売られている完成品のスマートリング。月額無料で、睡眠・心拍・血中酸素・体温を測れる。Auraのように改造はできないが、今日から使える。
  url: https://item.rakuten.co.jp/ringconn/gen2/
  merchant: rakuten
  image: "https://thumbnail.image.rakuten.co.jp/@0_mall/ringconn/cabinet/12664059/021401.jpg"
faq:
- q: 日本で買えますか
  a: Auraは完成品として売られていません。公開されたのは設計データで、その公式ページも2026年12月25日の時点では見られません。
- q: 何が公開されていましたか
  a: GSMArenaによると、リングと充電ドックの編集できる基板、CAD、組み立てデータです。公式ページ(heypcb.ai/ring)は2026年12月25日の時点で「ページが見つかりません」と表示され、今は手に入れられません。
- q: 技適はどうなりますか
  a: 確認できていません。製品として売られておらず、型番もありません。
---

**2026年12月25日の追記:** HeyPCBの公開ページ（heypcb.ai/ring）と、告知のX投稿が見られなくなっている。理由の説明は見つかっていない。公式の写真も表示できなくなったため、この記事から外した。以下は、公開されていた12月23日時点の内容。

HeyPCBが、スマートリングと無線充電ケースを一から作り直し、設計データごと公開した。名前は「Aura」。GSMArenaによると、Oura Ring 4に着想した設計で、HeyPCBはOuraとは無関係だと断っている。

## 公開されていたもの

編集できる基板、CAD、組み立てデータが、リングと充電ドックの両方分ある。heypcb.ai/ringでブラウザ上でフォークして編集できる。3Dビューアで部品や配線を見られ、AIアシスタントに振動モーターの追加、電池の大型化、ジェスチャーコントローラー化のような改造を頼める。

| 項目 | 内容 |
|---|---|
| チップ | Nordic nRF54L15（処理とBluetooth） |
| センサー | 心拍、動き、温度（柔軟基板がリングの内側に沿う） |
| 電池 | 曲面の電池。リング内部の半分近くを占める |
| 充電 | ケース内の支柱にリングを差し込み、無線で充電。ケースはUSB-C |
| 寸法 | センサー用の柔軟基板は33.8×6.5mm、チタンバンドは7.98mm（公式ページの説明） |

電池容量、価格、販売の予定は、GSMArenaの記事にも公式ページの説明にも書かれていない。クラウドファンディングの告知もない。完成品として買えるものではなく、作りたい人に向けた設計の公開だ。

## 日本で買える？使える？

**Auraは完成品として販売されておらず、手に入れる方法は自作になる。**

自分で作る場合は、基板の製造と実装、電池と筐体の調達が要る。Bluetoothを使うので、作ったものを日本で使うときは、無線部分の技適の扱いを先に確かめておきたい。部品モジュールの認証の有無は、掲載時点で確認できていない。

日本上陸を待つうえで、まだ分かっていないのは次の2つ。

- 完成品として販売されるか
- 使う無線モジュールの認証がどうなっているか

今日から測りたい人は、国内の公式ストアで買えるRingConnのような完成品が現実的だ（下の代替品）。Auraは、スマートリングの中身を見たい人向けの資料として読むのがよい。完成品や日本向けの情報が出たら、この記事に追記する。
