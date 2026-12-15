---
title: Pironman 5 Ultraは、UPSを内蔵したラズパイ5用ケース。NVMe 2基と3連ファンで119.20ドル
slug: pironman-5-ultra-raspberry-pi-5-ups-case
seo_title: Pironman 5 Ultra、UPS内蔵ケースは119ドル
x_hook: |
  ラズパイ5のケースが、停電に耐えるようになった。
  SunFounderの「Pironman 5 Ultra」は、7.4V/2000mAhの電池をケース内に収めたUPS内蔵モデル。NVMe SSDを2基載せられ、ファンは3基。
  ・価格は119.20ドル（約1.9万円）
keyword: Pironman 5 Ultra
category: pc
date: 2026-12-15
kicker: SunFounderが、UPS（無停電電源）をケース内に収めたラズベリーパイ5用ケース「Pironman 5 Ultra」を出した。14.8Whの電池とM.2 NVMe 2基、PWMファン3基、OLED、ステレオスピーカーを備え、公式ストアの価格は119.20ドル。
origin: SZX 深圳
tags:
- SunFounder
- Raspberry Pi 5
- UPS
- NAS
- NVMe
giteki:
  status: 対象外
  number: []
  checked: 2026-12-15
  radio: ""
  note: ケース自体に無線機能なし。Wi-FiとBluetoothはラズパイ5側
images:
- url: "https://cdn.shopify.com/s/files/1/0474/7729/3217/files/Pironman-5-Ultra_-1.png?v=1796292156&width=800"
  caption: 組み立てた状態。半透明の側面から基板と青く光るファン、OLEDが見える
- url: "https://cdn.shopify.com/s/files/1/0474/7729/3217/files/Pironman-5-Ultra_-3.png?v=1796292156&width=800"
  caption: 各部の名称。OLED、TFカードスロット、RGBファン2基、安全シャットダウン用ボタン、電池パック
- url: "https://cdn.shopify.com/s/files/1/0474/7729/3217/files/Pironman-5-Ultra_-2_244f8e82-726c-4395-9cd4-d60eec051191.jpg?v=1796292156&width=800"
  caption: 机に置いた状態。内蔵UPS、デュアルNVMe、デュアルHDMIなどの特徴
credit: SunFounder 公式ストア
sources:
- title: Pironman 5 Ultra（SunFounder公式ストア）
  url: https://www.sunfounder.com/products/pironman-5-ultra
  publisher: SunFounder（公式）
- title: Pironman 5 Ultra - A Raspberry Pi 5 enclosure with built-in UPS, two M.2 PCIe sockets
  url: https://www.cnx-software.com/2026/12/14/pironman-5-ultra-a-raspberry-pi-5-enclosure-with-built-in-ups-two-m-2-pcie-sockets/
  publisher: CNX Software
alternatives:
  - name: GeeekPi N20 デュアルM.2 NVMe拡張ボード（Raspberry Pi 5用）
    why: ラズパイ5にNVMe SSDを2基載せる拡張ボード。ケース一体ではないが、2基のNVMeという部分を国内の楽天店から今買える。
    url: https://item.rakuten.co.jp/colorsstorenigoten/65074942185/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/colorsstorenigoten/cabinet/item/186/65074942185_1.jpg"
faq:
- q: Pironman 5 Ultraはいくらですか
  a: SunFounder公式ストアの表示価格は119.20ドルで、通常価格は149ドルと表示されています（2026年12月15日時点）。ラズベリーパイ5本体、SSD、SDカードは含まれません。
- q: 日本で買えますか
  a: 日本向けの国内販売元は確認できていません。公式ストアの日本向け配送と送料は、注文画面で確かめる必要があります。
- q: 技適は必要ですか
  a: ケース自体に無線機能はなく、技適の対象外です。Wi-FiとBluetoothはラズパイ5本体の機能です。
- q: UPSはどのくらい持ちますか
  a: 電池は7.4V・2000mAh（14.8Wh）です。持続時間の実測は見つかっておらず、メーカーは電池残量が少なくなると自動でシャットダウンできると案内しています。
---

SunFounderの「Pironman 5 Ultra」は、ラズベリーパイ5用ケースにUPSを組み込んだモデルだ。電池と電源管理基板をケースの中に収める。これまでのPironman 5は、UPS基板をGPIOにつなぎ、電池をケースの外に置く形だった。公式ストアの価格は119.20ドル（2026年12月15日時点、通常価格は149ドルと表示）。

## 主な仕様

| 項目 | 内容 |
|---|---|
| 対応 | ラズベリーパイ5（本体は別売） |
| UPS | PiPower 5、7.4V・2000mAh（14.8Wh）の電池 |
| ストレージ | M.2 NVMe 2基（2230/2242/2260/2280、PCIe 2.0 x1、RAID 0/1） |
| 冷却 | 前面PWM RGBファン2基＋ラズパイ5用アクティブクーラー |
| 映像 | フルサイズHDMI×2 |
| 表示・音 | 0.96インチOLED、3Wステレオスピーカー、3.5mmジャック |
| 本体 | アルミ合金、半透明の黒いアクリルの側面 |
| 電源 | 5V/5A（USB-C、公式27W電源を推奨） |

OLEDにCPU使用率・温度・ディスク使用率・IPアドレスを出し、金属製のボタンで安全にシャットダウンできる。

## 前モデルとの違い

CNX Softwareによると、上位のPro Maxにあった大型の塔型クーラー、4.3インチのタッチ画面、USBマイク、カメラは無い。外に出ていた40ピンのGPIOも内部だけになり、薄いHAT（AI HAT+ 2など）を内側に付ける作りだ。常時稼働のサーバー、NAS、Home Assistantなど、止まると困る用途を想定している。

## 日本で買える？使える？

**今は国内の販売元が見つからず、買うなら公式ストアからの海外購入になる。国内の取り扱いが出れば、送料や関税の心配も減る。**

公式ストアの日本向け送料・関税は注文画面で確かめることになる。ケース自体に無線機能はなく、技適は論点にならない。Wi-FiとBluetoothはラズパイ5側の技適に従う。内蔵電池は日本国内での扱い（PSEなど）の情報が見つかっておらず、確認できていない。

日本語のドキュメントはSunFounderの公式サイトにあるが、Ultra専用の資料はCNXの記事時点で未掲載とされている。今すぐNVMeを2基使いたい人は、国内で買える拡張ボードという選択肢がある。UPSまで一体にしたい人は、国内の取り扱いが出るかを待つのが無難だ。国内向けの情報が出たら追記する。

---
