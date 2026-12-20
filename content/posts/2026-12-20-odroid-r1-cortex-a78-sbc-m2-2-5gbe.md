---
title: Hardkernel「ODROID-R1」、Cortex-A78の4コアにM.2 NVMeと2.5GbEを載せたシングルボードPC。2GB版は85ドル
seo_title: ODROID-R1は85ドル、A78機の技適は？
slug: odroid-r1-cortex-a78-sbc-m2-2-5gbe
x_hook: |
  ラズパイ代替の新顔に、microSDスロットが無い。
  Hardkernelの「ODROID-R1」は、M.2 NVMeとeMMCで起動するCortex-A78の4コア機。2GB版は85ドル（約1.3万円）。
  ・2.5GbEと4K60のHDMI
  ・USBメモリからも起動可
keyword: ODROID-R1
category: pc
date: 2026-12-20
kicker: 韓国Hardkernelが、Realtek RTD1501（Cortex-A78 4コア・2.0GHz）を積んだシングルボードPC「ODROID-R1」を発売した。M.2 2280のNVMeスロット、2.5GbE、4K60のHDMI 2.0を備え、2GB版が85ドル、4GB版が125ドル。
tags:
- ODROID-R1
- Hardkernel
- シングルボードコンピュータ
- ラズベリーパイ代替
- Cortex-A78
giteki:
  status: 対象外
  number: []
  checked: 2026-12-20
  radio: ""
  note: Wi-Fi・Bluetoothの記載が無く、有線LAN（2.5GbE）のみのボード
images:
- url: "https://cdn.hardkernel.com/wp-content/uploads/2026/12/odroid-r1a.jpg"
  caption: 基板の上面。透明ファン付きヒートシンク、USB 3.0×2とUSB 2.0×2、RJ45、HDMI、DCジャックが並ぶ
- url: "https://cdn.hardkernel.com/wp-content/uploads/2026/12/odroid-r1b.jpg"
  caption: 背面側から見た外部端子。HDMI・2.5GbE LAN・USBが一辺にまとまっている
- url: "https://cdn.hardkernel.com/wp-content/uploads/2026/12/ODROID-R12.jpg"
  caption: 裏面にM.2 2280のNVMe SSDを直接載せたところ
credit: Hardkernel 公式製品ページ
origin: ICN ソウル
sources:
- title: ODROID-R1（メーカー公式）
  url: https://www.hardkernel.com/shop/odroid-r1/
  publisher: Hardkernel（公式）
- title: New Raspberry Pi alternative launches with M.2 SSD slot and 2.5 Gbps Ethernet
  url: https://www.notebookcheck.net/New-Raspberry-Pi-alternative-launches-with-M-2-SSD-slot-and-2-5-Gbps-Ethernet.1483452.0.html
  publisher: Notebookcheck
alternatives:
- name: Raspberry Pi 5 8GB
  why: 国内の正規取扱店で買えるラズパイの現行上位機。Wi-Fi・Bluetooth内蔵で、日本向けの技適対応品として流通している。
  url: https://item.rakuten.co.jp/marutsuelec/2782704/
  merchant: rakuten
  image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2782704_2.jpg"
faq:
- q: 日本で買えますか
  a: 国内の販売代理店は確認できていません。Hardkernel公式ストアは海外からの注文を受け付けており、2GB版が85ドルです（掲載時点）。税・関税・送料は別で、価格には含まれません。
- q: 技適は必要ですか
  a: Wi-Fi・Bluetoothを持たず、ネットワークは有線LANのみです。無線機能が無いため技適の対象外です。
- q: いくらですか
  a: 2GB版が85ドル、4GB版が125ドルです（掲載時点、公式ストアの表示）。ACアダプターは選択式のオプションです。
- q: microSDで起動できますか
  a: できません。microSDスロットが無く、eMMCモジュール、またはUSBストレージ、M.2のNVMe SSDから起動します。
---

Hardkernelの公式ページによると、ODROID-R1はRealtek RTD1501を搭載した同社初のCortex-A78機です。4コアで2.0GHz、設定でオーバークロックすると2.3GHzまで上がります。GPUはMali-G310 V5で、4KのAV1・HEVC・VP9のハードウェアデコードと、H.265・H.264のエンコードに対応します。メモリはLPDDR5で、2GB版と4GB版があります。

価格は2GB版が85ドル、4GB版が125ドル（掲載時点の公式ストア）です。基板は90×71mmで、前作のODROID-M1Sよりわずかに大きい程度とされています。

## 主なスペック

| 項目 | 内容 |
|---|---|
| SoC | Realtek RTD1501（Cortex-A78 4コア、2.0GHz） |
| メモリ | LPDDR5 2GB / 4GB |
| ストレージ | eMMC 5.1ソケット、M.2 M-key 2280（PCIe 3.0 x1）、SPIフラッシュ8MB。microSDスロットなし |
| 映像出力 | HDMI 2.0（4K60） |
| 有線LAN | 2.5GbE |
| USB | USB 3.0×2、USB 2.0×2 |
| 拡張 | 40ピン＋14ピンGPIO |
| 電源 | DCジャック（7.5〜15.5V、12V/2A推奨） |
| 対応OS | Ubuntu 26.04.1（デスクトップ・サーバー）、Android 16 |
| 価格 | 2GB版 85ドル / 4GB版 125ドル（掲載時点） |

## 見どころと注意点

起動の自由度が上がった点が大きな変更です。Hardkernelによれば、従来のODROIDが苦手だったUSBストレージからの起動に対応します。M.2 SSDやUSB 3.0のストレージからは、SPIフラッシュ経由の2段階ブートで立ち上がります。切り替えはDIPスイッチ2個です。

一方で、M.2は1レーンのPCIe 3.0なので、NVMe SSDの速度を使い切れる構成ではありません。microSDスロットが無いため、手元のmicroSDで気軽に試す使い方もできません。アイドル時の消費電力は約3.1W、CPU全負荷で約10.3Wと公式ページにあります。

販売元はHardkernelの1社で、性能の数字はメーカー公表の値です。第三者のベンチマークは、掲載時点では確認できていません。

## 日本で買える？使える？

**技適の心配は要りません。あとは日本でどう買うかです。** 国内の販売代理店は確認できておらず、Hardkernel公式ストアで注文する形になります。85ドルなどの表示価格に税・関税・送料は含まれません（同社が明記しています）。

このボードはWi-Fi・Bluetoothを持たず、ネットワークは有線LANだけです。無線機能が無いので、技適の対象外として手元で使えます。電源は12V/2Aの汎用ACアダプターで、DCジャックは外径5.5mm・内径2.1mmの一般的な規格です。付属のアダプターは国別プラグから選ぶ形で、日本ではAsia/Korea用の丸型かUS用が合います。

日本上陸を待つうえで、まだ分かっていないこと。

- 国内の販売代理店が付くか

すぐ使えるものが欲しい人は、国内で流通しているラズパイ5が選択肢です。Wi-Fi・Bluetoothを内蔵するため技適対応品を選ぶ必要があり、8GB版の国内の取扱店価格は掲載時点で4万円台です。M.2、2.5GbE、USB起動を重視するなら、R1の値段は魅力があります。動作確認の情報が出そろうまでは、2GB版で試すか、レビューを待つかが現実的な判断です。国内の取り扱いが出たら追記します。
