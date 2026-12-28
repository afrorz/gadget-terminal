---
title: Ubiquiti「UniFi Remote KVM」が199ドルで登場、PoE給電で4K映像とBIOS操作に対応する小型KVM
seo_title: UniFi Remote KVMは199ドル、日本で買える？
slug: ubiquiti-unifi-remote-kvm
x_hook: |
  ネットワーク機器の会社が、PCのBIOS画面まで遠隔操作できる箱を出した。
  Ubiquitiの「UniFi Remote KVM」は199ドル（約3万円）。LANケーブル1本のPoEで給電でき、4K映像に対応する。
  ・本体に64GBのストレージ
  ・小型の前面ディスプレイ付き
keyword: UniFi Remote KVM
category: pc
date: 2026-12-19
modified: 2026-12-27
kicker: Ubiquitiが、ハードウェアKVM「UniFi Remote KVM」を発表した。PoEで給電する小型機で、4K映像とBIOSレベルのキーボード・マウス操作に対応し、米国ストアでは199ドル（サーチャージ込み219ドル）、出荷は2027年1月の予定。
tags:
- Ubiquiti
- UniFi
- KVM over IP
- PoE
- リモート管理
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-19
  radio: ""
  note: 公式ページに無線機能の記載が無く、技適は確認できていない
embeds:
  - type: youtube
    id: u35SYpK-NOU
    caption: "メーカー公式の紹介動画（Ubiquiti・英語）"
images:
- url: "https://cdn.blog.svc.ui.com/large_Remote_KVM_03_a5e5329c52.jpg"
  caption: UniFi Remote KVMの外観。前面の小型ディスプレイにオフィス名とIPアドレス、操作中のユーザーが表示される。右の硬貨との比較で小ささが分かる
- url: "https://cdn.blog.svc.ui.com/large_Remote_KVM_02_426cb359d5.jpg"
  caption: Site Managerからの遠隔操作画面。左上のパネルに解像度（2560x1440 30Hz）、遅延、ビットレートが出る
credit: Ubiquiti 公式ブログ（blog.ui.com）
buy:
- name: UniFi Remote KVM（UR）
  url: https://store.ui.com/us/en/products/ur
  price: 199ドル（サーチャージ込み219ドル、掲載時点。2027年1月出荷予定）
  ships_jp: false
  giteki: 未取得
  note: 米国ストアの予約（購入権の確保）形式で、日本向けストアでは掲載時点で取り扱いが始まっていない。
alternatives:
- name: "GL.iNet Comet（GL-RM1V2）リモートKVM"
  why: "HDMI入力とEthernetを備え、4K@30HzとTailscaleに対応するリモートKVM。メーカーのGL.iNetがAmazon.co.jpで販売していて、今日から買える。"
  url: https://www.amazon.co.jp/dp/B0G8XVFP8T
  merchant: amazon
  image: "https://thumbnail.image.rakuten.co.jp/@0_mall/pio-market/cabinet/z20261216091948/b0g8xvfp8t-1.jpg"
  picked: 2026-12-28
faq:
- q: 日本で買えますか
  a: 掲載時点では日本向けのストアでの取り扱いは始まっておらず、米国ストアの予約が先に開いています。出荷は2027年1月の予定です。
- q: いくらですか
  a: 米国ストアで199ドル、サーチャージ込みで219ドルです（掲載時点）。ラックマウントキットは59ドル、ATX電源制御の部品は49ドルで、いずれも近日発売と表示されています。
- q: 技適は取得していますか
  a: 確認できていません。公式ページには無線機能の記載が無く、PoE給電の有線機器と読めますが、無線の有無は仕様表で確かめられていません。
- q: JetKVMなど安価なKVMとの違いは何ですか
  a: Ubiquiti製品らしく、UniFiのSite Managerから複数拠点・複数ユーザーで管理できる点が違いです。ライセンス料は不要とうたっています。
clips:
- file: ubiquiti-unifi-remote-kvm/hero.mp4
  caption: "起動しないPCも遠くから操作（UniFi Remote KVM）"
  credit: "Ubiquiti 公式 YouTube"
  source: "https://www.youtube.com/watch?v=u35SYpK-NOU"
- file: ubiquiti-unifi-remote-kvm/rack.mp4
  caption: "8台まとめてラックに入る"
  credit: "Ubiquiti 公式 YouTube"
  source: "https://www.youtube.com/watch?v=u35SYpK-NOU"
sources:
- title: Introducing UniFi Remote
  url: https://blog.ui.com/article/introducing-unifi-remote
  publisher: Ubiquiti
- title: UniFi Remote KVM - Ubiquiti Store United States
  url: https://store.ui.com/us/en/products/ur
  publisher: Ubiquiti
- title: Ubiquiti UniFi Remote KVM Launched
  url: https://www.servethehome.com/ubiquiti-unifi-remote-kvm-launched/
  publisher: ServeTheHome
videos_after:
  - id: AsIF_mx8834
    title: "Ubiquiti Made a KVM. I Tested It on My Mac Studio"
    channel: "InsideWire"
    published: 2026-12-15
    added: 2026-12-27
    note: "Mac Studioにつなぎ、スリープからの復帰やログインを試した実機レビュー（英語）"
---

Ubiquitiが、UniFiの管理画面から使えるハードウェアKVM「UniFi Remote KVM」を発表した。対象のPCにHDMIとUSB-Cで接続すると、OSが起動しない状態やBIOS画面でも、ネットワーク越しにキーボードとマウスを操作できる。米国ストアの価格は**199ドル**（サーチャージ込み219ドル）、出荷は**2027年1月**の予定だ（価格・時期は掲載時点）。

KVM over IPは、サーバーや自作PCのトラブル対応でよく使う道具だ。このジャンルでは安価な単体機が先行していたが、UbiquitiはUniFiのネットワーク管理に組み込む形で出してきた。

## 仕様と特徴

| 項目 | 内容 |
|---|---|
| 価格 | 199ドル（サーチャージ込み219ドル） |
| 出荷 | 2027年1月予定 |
| 映像 | 4K。公式は「超低遅延」とうたう |
| 給電 | PoE |
| 端子 | HDMI、USB-C 4基（電源・ホスト接続・アクセサリー用2基） |
| 本体ストレージ | 64GB（ISOイメージを仮想USBドライブとして提供） |
| 前面 | 小型ディスプレイ。接続先のIP、操作中のユーザーなどを表示 |
| 拡張 | 8台入りのラックマウント（59ドル、近日発売）、ATX電源制御（49ドル、近日発売）、RS232ケーブル |

ServeTheHomeによれば、本体は細長く、JetKVM Mini Wよりかなり大きい。パススルー用のポートは無い。ATX電源制御やシリアルコンソールは別売のアクセサリーで足す形で、ここは掲載時点で「近日発売」の表示だ。

## UniFi Remoteの一部として使う

Ubiquitiはこの機器を、画面共有（UniFi Endpoint）とMac・Windows向けのリモートデスクトップ（UniFi Remote Agent）と並ぶ3本柱の1つとして出している。Site Managerから複数拠点の機器を1か所で扱え、グループ単位でアクセス権を設定でき、ライセンス料は不要とされる。リモートデスクトップは掲載時点でアーリーアクセスで、Site Manager 5.13.1以降が必要だ。

## 日本で買える？使える？

**掲載時点では、日本向けのUbiquiti公式ストアでの取り扱いは始まっていない。** 先に開いているのは米国ストアの予約で、出荷は2027年1月からだ。日本語の紹介記事は1本確認できたが、国内の価格や発売日は見つかっていない。

技適については確認できていない。公式ページとブログの範囲では、PoE給電の有線機器で、Wi-FiやBluetoothの記載は見当たらない。ただし仕様表で無線の有無まで確かめられていないため、「対象外」とは言い切れない。国内の取り扱いが決まれば、販売元が型番の技適を案内するはずだ。

日本上陸を待つうえで、まだ分かっていないのは次の3つ。

- 日本向けUbiquiti公式ストアで取り扱われるか
- 国内の価格と発売日
- 型番ごとの技適の扱い

UniFiで既にネットワークを組んでいる人は、国内の取り扱いを待つのが無理がない。今すぐ必要なら、Amazon.co.jpで買えるGL.iNet Comet（4K@30HzとTailscale対応）が同じ用途を埋める。技適の取得状況は、購入前に販売店ページで確かめたい。国内の取り扱いが始まったら、この記事に追記する。
