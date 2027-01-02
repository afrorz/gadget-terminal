---
title: Near Field Supply Logic Boole 16、AIエージェントから操作できる16ch・200MS/sのオープンソース・ロジックアナライザ
slug: near-field-supply-logic-boole-16-logic-analyzer
seo_title: Logic Boole 16は114ドルの16chロジアナ
x_hook: |
  ロジックアナライザが、AIエージェントに操作される時代になった。
  Near Field Supplyの「Logic Boole 16」は16chを200MS/sで取り込み、MCPサーバー経由でキャプチャと計測を任せられる。
  ・基板から回路図までオープンソース
  ・114ドル（約1万7千円）
keyword: Logic Boole 16
category: pc
date: 2027-01-02
kicker: 米テキサス州の Near Field Supply が、16チャンネルを200MS/sで取り込めるUSB 3.0のロジックアナライザ「Logic Boole 16」を出しました。FPGAによるトリガーと±25Vの入力を備え、ハードウェアからソフトまで全てオープンソースで、価格は公式サイトで114ドルです。
tags:
  - Near Field Supply
  - ロジックアナライザ
  - オープンソースハードウェア
  - Raspberry Pi
  - MCP
giteki:
  status: 対象外
  number: []
  checked: 2027-01-02
  radio:
  note: USB接続の計測機器で、無線機能の記載は確認できない
origin: DFW 米国（テキサス州）
alternatives:
  - name: ZEROPLUS ロジックアナライザ Logic Cube LAP-C(16032)
    why: 国内の電子部品通販で買えるUSB接続のロジックアナライザ。売り切れの海外製を待たず、今日から使える。
    url: https://item.rakuten.co.jp/marutsuelec/99620/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/85_1/99620.jpg"
images:
  - url: "https://raw.githubusercontent.com/mgwalkerjr95/logic-boole-16/a1fc79b170237d13c41d6b19ef0239f46b548336/boards/v1.0.1/docs/datasheet/img/hero.jpg"
    caption: 基板の全体像（公式のレンダリング）。手前に16チャンネルを2つに分けたコネクター、中央にFPGA、右にUSB-C、奥にRaspberry Pi用のピン
  - url: "https://raw.githubusercontent.com/mgwalkerjr95/logic-boole-16/a1fc79b170237d13c41d6b19ef0239f46b548336/docs/images/board_photo.jpg"
    caption: 実物の基板を真上から撮った写真。A0〜A7とB0〜B7の入力、「INPUTS ±25 V MAX・NOT ISOLATED」の表記が読める
  - url: "https://raw.githubusercontent.com/mgwalkerjr95/logic-boole-16/a1fc79b170237d13c41d6b19ef0239f46b548336/docs/images/on_pi_photo.jpg"
    caption: Raspberry Pi に載せた実物。手のひらに収まる大きさ
credit: Near Field Supply 公式 GitHub
sources:
  - title: "Logic Boole 16（Near Field Supply 公式）"
    url: https://nearfieldsupply.com/boards/logic-boole-16/
    publisher: Near Field Supply
  - title: "Shipping & returns（Near Field Supply 公式）"
    url: https://nearfieldsupply.com/shipping/
    publisher: Near Field Supply
  - title: "$99 16-channel USB 3.0 open-source hardware logic analyzer can work with AI agents (through an MCP server)（CNX Software）"
    url: https://www.cnx-software.com/2026/12/29/99-16-channel-usb-3-0-open-source-hardware-logic-analyzer-can-work-with-ai-agents-through-an-mcp-server/
    publisher: CNX Software
faq:
  - q: Logic Boole 16 はいくらですか
    a: 公式サイトの価格は114ドルです（2027年1月2日時点）。CNX Software が報じた年末の特価99ドルは2026年12月31日まででした。
  - q: 日本で買えますか
    a: 公式の配送ページは、日本向けの新規注文を現在止めているとしています。販売ページも2027年1月2日時点で売り切れです。国内の販売元は確認できていません。
  - q: 技適は必要ですか
    a: 公式の仕様に無線機能の記載はなく、USB接続の計測機器です。技適の対象外と判断できます。
  - q: どのOSで使えますか
    a: 公式ページは Windows 10・11、macOS、Linux、Raspberry Pi OS を挙げています。
---

Logic Boole 16 は、米テキサス州の Near Field Supply が設計・販売している16チャンネルのロジックアナライザです。USB 3.0で接続し、16チャンネルを200MS/s、トリガーなしなら4チャンネルを750MS/sで取り込めます。2027年1月2日時点の公式サイトの価格は114ドルです。CNX Software が報じた99ドルは、12月31日までの年末価格でした。

## 何ができるか

- **FPGAによるトリガー**: 立ち上がり・立ち下がり、論理レベル、パルス幅で取り込みを始められます
- **入力**: 8チャンネルずつの2つのポッドにそれぞれしきい値を設定でき、1.8Vのセンサーと3.3V・5Vのマイコンを同時に観測できます。入力は±25Vまでで、絶縁はされていません
- **ソフト**: ブラウザのアプリ、コマンドライン、Pythonパッケージがあり、I²C・SPI・シリアルのデコーダーを備えます。そのほかのプロトコルは sigrok のデコーダーで扱います
- **Raspberry Pi**: 付属のヘッダーをはんだ付けすれば、Raspberry Pi 4または5のHAT+として載せられます

| 項目 | 内容（公式ページ・CNX Softwareの記載） |
|---|---|
| FPGA | AMD/Xilinx Spartan-6 XC6SLX9 |
| USBコントローラー | Infineon EZ-USB FX3 |
| サンプリング | 16ch 200MS/s（トリガー付き）、4ch 750MS/s（トリガーなし）、連続ストリーミングは16chで100MS/s |
| 入力 | ±25V、絶縁なし |
| 接続 | USB-C（USB 3.0）。ケーブルとリード線は別に用意 |
| ライセンス | CERN-OHL-S v2（基板・FPGA設計・ファームウェア・ソフト） |

## AIエージェントと使う

付属のMCPサーバーを入れると、Claude Code や Claude Desktop から、キャプチャ、バスの解読、タイミングの測定を実行できます。公式は、Raspberry Pi 5 のI²C通信を取り込み、デバイスが応答していないことをエージェントが読み取った例を載せています。実機がなくても、模擬信号でMCPサーバーを試せます。計測結果を人が確認する前提で使うものです。

## 日本で買える？使える？

**公式の配送ページは、日本向けの新規注文を現在止めているとしています。** 発送元はテキサスで、通常の配送先は米国です。販売ページ自体も2027年1月2日時点で売り切れで、再入荷の通知を受け付けています。国内の販売元は確認できていません。

日本に出荷していた時期の条件は、配送ページに残っています。USPSの国際郵便で送り、消費税と関税は価格に含まれません。日本郵便の手数料200円とあわせて、配達時に支払う形です。

技適は、USB接続の計測機器で無線機能の記載がないため、対象外と判断できます。

再開を待つあいだに使う場合は、国内で買えるUSB接続のロジックアナライザが選択肢です。ZEROPLUS の Logic Cube は、国内の電子部品通販で取り扱いがあります。ただし、16チャンネルを200MS/sで取り込めるかなど、性能の比較は仕様表で確かめてください。オープンソースである点とAIエージェントから操作できる点は、Logic Boole 16 の特徴です。

同じ16チャンネルで比べるなら、公式ページは Sipeed の SLogic16U3 を69ドル、DSLogic U3Pro16 を299ドル、Saleae Logic Pro 16 を1,499ドルと紹介しています（公式の読み取りは2026年11月〜12月）。各社の値は変わるため、購入前に確認してください。
