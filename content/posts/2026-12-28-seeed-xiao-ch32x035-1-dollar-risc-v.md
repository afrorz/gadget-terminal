---
title: Seeed XIAO CH32X035、1ドルのUSB-C RISC-Vボード。初回1,000個は完売、バックオーダー受付中
slug: seeed-xiao-ch32x035-1-dollar-risc-v
seo_title: XIAO CH32X035は1ドル、RISC-Vの小型ボード
x_hook: |
  マイコンボードが、1ドルで買える。
  Seeed「XIAO CH32X035」は48MHzのRISC-VとUSB-Cを載せた切手大の基板。初回1,000個は完売した。
  ・18GPIO、RGB LED、電池電圧の検出つき
  ・回路図とKiCadの設計ファイルを公開
keyword: XIAO CH32X035
category: pc
date: 2026-12-28
kicker: Seeed Studioが、XIAOシリーズで最安の「XIAO CH32X035」を出した。48MHzのWCH製RISC-Vマイコン、18本のGPIO、USB-Cを載せ、価格は1ドル。初回の1,000個は完売し、バックオーダーを受け付けている。
tags:
  - Seeed Studio
  - XIAO
  - RISC-V
  - CH32X035
  - 自作
giteki:
  status: 対象外
  number: []
  checked: 2026-12-28
  radio:
  note: 無線機能は無い（Wi-Fi・Bluetoothなし）
origin: SZX 深圳
alternatives:
  - name: Seeed Studio XIAO RP2040
    why: 同じXIAOの21×17.8mmの形で、国内の電子部品店（マルツ）が在庫を持つ。Arduino・MicroPythonで同じように試作でき、今日から届く。
    url: https://item.rakuten.co.jp/marutsuelec/2229736/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2229736_2.jpg"
images:
  - url: "https://files.seeedstudio.com/wiki/XIAO-CH32X035/getting-started/gs-00-pinout-front.png"
    caption: 公式wikiのピン配置図。USB-Cを上に、左右に各7本の端子、下にリセットとブートの2ボタンとRGB LEDが並ぶ
credit: Seeed Studio 公式wiki
sources:
  - title: XIAO CH32X035 – A tiny, one-dollar USB-C RISC-V development board
    url: https://www.cnx-software.com/2026/12/27/xiao-ch32x035-a-tiny-one-dollar-usb-c-risc-v-development-board/
    publisher: CNX Software
  - title: Seeed Studio XIAO CH32X035 入門ガイド（公式wiki）
    url: https://wiki.seeedstudio.com/ja/xiao-ch32x035-getting-started/
    publisher: Seeed Studio
  - title: Seeed Studio XIAO CH32X035（公式製品ページ）
    url: https://www.seeedstudio.com/Seeed-Studio-XIAO-CH32X035-p-7083.html
    publisher: Seeed Studio
faq:
  - q: XIAO CH32X035はいくらですか
    a: CNX Softwareによると1.00ドルです。初回の1,000個は完売し、掲載時点（2026年12月28日）はバックオーダーで受け付けています。送料と税は別です。
  - q: 日本で買えますか
    a: 日本向けの販売は確認できていません。Seeed Studioの公式ストアでの注文と、今後のAliExpress出店が見込まれます。国内では同じXIAOシリーズのRP2040などを電子部品店が扱っています。
  - q: 技適は必要ですか
    a: このボードにWi-FiとBluetoothは無いため、技適の対象外です。
  - q: 何で開発しますか
    a: Arduino IDEを推奨しています。PlatformIOにも対応し、書き込みはTinyUF2経由です。公式wikiに日本語版があります。
---

Seeed Studioが、XIAOシリーズで最も安い「XIAO CH32X035」を出しました。価格は1ドルです。初回の1,000個は完売し、掲載時点（2026年12月28日）はバックオーダーで受け付けています。

## どんなボードか

中身は、WCHのRISC-Vマイコン CH32X035（48MHz）です。GPIOは18本で、USB-Cとアドレス指定できるRGB LED、電池電圧の監視回路を載せています。

| 項目 | 内容 |
|---|---|
| マイコン | WCH CH32X035、48MHz、RISC-V |
| メモリ | SRAM 20KB、フラッシュ62KB（既定のTinyUF2配置でアプリは46KB） |
| 端子 | GPIO 18本、USB-C |
| 無線 | なし |
| 開発環境 | Arduino IDE（推奨）、PlatformIO |
| 公開物 | 回路図PDFとKiCad設計ファイル（オープンソースハードウェア） |

ESP32やnRF52系のXIAOと違い、Wi-FiもBluetoothもありません。メモリも小さいので、用途はUSB HIDキーボードやマクロパッド、USBシリアルツール、センサーノード、小さな操作盤の試作など、軽い制御が中心です。CNX Softwareは、同じチップの小型ボードは以前にも出ており、WeAct製が1個2.17ドルで売られていると指摘しています。1ドルの安さが、この製品の売りです。

## 日本で買える？使える？

日本向けの販売は、掲載時点で確認できていません。購入はSeeed Studio公式ストアのバックオーダーで、CNX Softwareは今後AliExpressにも出るとしています。送料・関税は別になるため、1個だけ頼むと本体より送料のほうが高くなります。

無線を持たないボードなので、技適の問題はありません。USB-Cの給電で動かす限り、国内で使うのに特別な手続きは要りません。公式wikiには日本語版があり、開発の入り口で言葉に困ることはなさそうです。

すぐ触りたい人は、同じXIAOの形で国内在庫のあるボードがあります。下のXIAO RP2040は、同じ基板サイズ・同じ書き方で試せます。1ドルのボードを何個か試したい人は、バックオーダーの入荷を待つとよいでしょう。
