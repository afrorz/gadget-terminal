---
title: Radxa「CM-A7」はRaspberry Pi CM5用の土台に載るコンピュートモジュール、NPU搭載のAllwinner A733で75ドルから
slug: radxa-cm-a7-allwinner-a733-compute-module
seo_title: Radxa CM-A7はCM5互換で75ドルから
x_hook: |
  Raspberry Pi CM5の土台に、Pi以外のモジュールを挿せる。
  Radxaの「CM-A7」はAllwinner A733搭載で、CM5に無いNPU（3 TOPS）とWi-Fi 6を持つ。55×40mm。
  ・CM5用IOボードがそのまま使える
  ・6GBモデルは75ドルから
keyword: Radxa CM-A7
category: pc
date: 2026-12-08
kicker: RadxaがRaspberry Pi Compute Module 5用のキャリアボードにそのまま挿せるコンピュートモジュール「CM-A7」を出した。Allwinner A733（Cortex-A76×2＋A55×6、NPU 3 TOPS）、最大16GBのLPDDR5、Wi-Fi 6を載せ、6GBモデルは75ドルから。
tags:
- Radxa
- コンピュートモジュール
- Allwinner A733
- Raspberry Pi CM5
images:
- url: "https://radxa.com/cm/cm-a7/overview/hero.webp"
  caption: CM-A7の表側。左にチップが2つ、右下に無線モジュールとアンテナ用コネクターが載り、四隅に固定穴がある
- url: "https://radxa.com/cm/cm-a7/spec_radxa_cm_a7_01.webp"
  caption: 表側を縦に置いた写真。四隅に固定穴がある
- url: "https://radxa.com/cm/cm-a7/spec_radxa_cm_a7_02.webp"
  caption: 裏側。100ピンの基板間コネクターが3か所並び、中央にメモリチップが載る
credit: Radxa 公式製品ページ
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-08
  radio: Wi-Fi 6 / Bluetooth 5.4
  note: 型番CM-A7は総務省DBで見つからなかった
sources:
- title: Radxa CM-A7 – An Allwinner A733 Compute Module compatible with Raspberry Pi CM5 carrier boards（CNX Software）
  url: https://www.cnx-software.com/2026/12/06/radxa-cm-a7-an-allwinner-a733-compute-module-compatible-with-raspberry-pi-cm5-carrier-boards/
  publisher: CNX Software
- title: CM-A7（Radxa 公式製品ページ）
  url: https://radxa.com/products/cm/cm-a7/
  publisher: Radxa（公式）
- title: Radxa CM-A7（Radxa 公式ドキュメント）
  url: https://docs.radxa.com/en/som/cm/cm-a7
  publisher: Radxa（公式）
alternatives:
  - name: Raspberry Pi 5（8GB）
    why: CM5と同じ系統の標準ボードで、国内の販売店（マルツ）が在庫を持つ。モジュールではなく単体ボードだが、まず国内で入手できる環境で試せる。
    url: https://item.rakuten.co.jp/marutsuelec/2782704/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2782704_2.jpg"
faq:
- q: Radxa CM-A7はいくらですか
  a: CNX Softwareによると、AliExpressで6GB・eMMC 16GB版が85.19ドル、32GB版が89.69ドルです。6GB・16GB版はArace TechとAmazonで75ドルの掲載がありますが、記事の時点ではどちらも在庫なしでした（2026年12月6日付の記事の値）。
- q: 日本で買えますか
  a: 国内の販売店での取り扱いは確認できていません。AliExpressなど海外の店から取り寄せる形になります。
- q: 技適は取得していますか
  a: 確認できていません。型番CM-A7は総務省のデータベースで見つかりませんでした。Wi-Fi 6とBluetooth 5.4を内蔵しています。
- q: Raspberry Pi CM5と何が違いますか
  a: CNX Softwareによると、CM-A7はNPU、LPDDR5メモリ、Wi-Fi 6、PCIe Gen 3を備えます。一方、2系統目のHDMIと2つ目のUSB 3.0は使えません。
---

Radxaが、コンピュートモジュール「CM-A7」を出した。Raspberry Pi Compute Module 5（CM5）のIOボードや、CM5用のキャリアボードにそのまま挿せる互換形状で、CNX Softwareが2026年12月6日に伝えた。Radxaにとって初のシステムオンモジュールである。完成品ではなく、自分でキャリアボードや筐体と組み合わせて使う部品だ。

## 何が載っているか

中身はAllwinner A733。Cortex-A76を2基、Cortex-A55を6基の8コア構成で、3 TOPSのNPUを内蔵する。大きさは55×40mmで、基板間コネクターは100ピンのものが3本。

| 項目 | 内容 |
|---|---|
| SoC | Allwinner A733（A76×2、A55×6）、NPU 3 TOPS |
| メモリ | 最大16GBのLPDDR5 |
| ストレージ | eMMCは任意搭載、UFS 3.0に対応 |
| 映像 | 8K動画のデコード、HDMI 2.0、DisplayPort 1.4、MIPI DSI・CSI |
| 通信 | ギガビットEthernet（PHY内蔵）、Wi-Fi 6、Bluetooth 5.4、USB 3.1 Gen 2、PCIe Gen 3 |
| OS | Android、Debian、Buildroot（Radxaによる） |

OSについては、公式ドキュメントにあるのは現状、Debian 13ベースのRadxa OS（KDEデスクトップ版）のイメージのみとCNX Softwareは書いている。NPU用の開発環境はONNX、TensorFlow、PyTorchなどのモデルを変換でき、YOLOv8やWhisperなどに対応するとRadxaは説明する。

制約もある。2つ目のHDMIは使えず、2つあるUSB Type-AはUSB 2.0と5Gbpsに限られる。CM5互換のキャリアボードとして、Radxaは自社のTacoや、Raspberry Piのタッチディスプレイなどとの組み合わせを挙げている。

## CM5との違い

CNX Softwareの比較では、CM5に対してCM-A7はNPU、LPDDR5、Wi-Fi 6、PCIe Gen 3が加わった。反対に、2系統のHDMIと2つのUSB 3.0は無い。

## 価格

| 購入先 | 構成 | 価格（2026年12月6日付のCNX Software記事） |
|---|---|---|
| AliExpress | 6GB・eMMC 16GB | 85.19ドル |
| AliExpress | eMMC 32GB | 89.69ドル |
| Arace Tech、Amazon | 6GB・eMMC 16GB | 75ドル（どちらも記事の時点で在庫なし） |

最大16GBのメモリ構成の価格は、取得した資料に載っていない。

## 日本で買える？使える？

**国内の販売店での取り扱いは、掲載時点で確認できていない。** 日本語でRadxa CM-A7を扱った記事も見つからなかった。AliExpressなど海外の店から取り寄せる形になる。

Wi-Fi 6とBluetooth 5.4を内蔵しているので、国内で電波を出す使い方では技適が論点になる。型番CM-A7は総務省のデータベースで見つからなかった。無線を使わず有線のEthernetだけで組み込む用途なら、この点は気にしなくて済む。

NPU付きのモジュールを今すぐ試したい人は、国内の販売店が在庫を持つRaspberry Pi 5で、同じキャリアボード周りの作り方を先に学べる。CM-A7でしか手に入らないものはNPUと大容量のLPDDR5なので、そこが必要かどうかが取り寄せるかどうかの分かれ目になる。
