---
title: Sipeed「SLogic32U3」、10Gbps USB 3.2接続で32チャンネル・最大1400MS/sのロジックアナライザがクラウドファンディングに
slug: sipeed-slogic32u3-logic-analyzer
seo_title: Sipeed SLogic32U3、32chで1400MS/sの仕様
x_hook: |
  59×51×13mmのアルミ筐体で、32chのロジックアナライザが1400MS/sまで出る。Sipeedの「SLogic32U3」は、USB 3.2 Gen2接続で波形をPCのメモリやディスクにそのまま流し込む。
  ・ブラウザだけで動くWebアプリ付き
  ・オプションでオシロスコープにもなる
keyword: SLogic32U3
category: pc
date: 2026-10-09
origin: HKG 香港
deadline: 2026-11-07
kicker: Sipeedが、USB 3.2 Gen2（10Gbps）で接続する32チャンネルのロジックアナライザ「SLogic32U3」をKickstarterで募集している。4チャンネルなら1400MS/s、32チャンネル同時でも200MS/sで、波形はPCのメモリやディスクにストリーミングする。
tags:
- Sipeed
- SLogic32U3
- ロジックアナライザ
- Kickstarter
- 電子工作
giteki:
  status: 対象外
  number: []
  checked: 2026-10-09
  radio: ""
  note: USB-C給電の有線計測機器
images:
- url: "https://wiki.sipeed.com/hardware/zh/logic_analyzer/slogic32u3/assets/DCIM/SLogic32U3-hero.jpg"
  caption: Raspberry Pi系のボードにプローブをつなぎ、USB-CでノートPCに接続した使用例。画面にはデコード結果が並ぶ
- url: "https://wiki.sipeed.com/hardware/zh/logic_analyzer/slogic32u3/assets/MISC/view-front-mini-hdmi.jpg"
  caption: 前面のMini-HDMI端子が4つ。1端子あたり8チャンネルを束ねる
credit: Sipeed 公式Wiki
sources:
- title: SLogic32U3 Introduction
  url: https://wiki.sipeed.com/hardware/en/logic_analyzer/slogic32u3/Introduction
  publisher: Sipeed（公式Wiki）
- title: "SLogic32U3: The World's First 10Gbps USB3.2 Logic Analyzer"
  url: https://www.kickstarter.com/projects/sipeed/slogic32u3-the-worlds-first-10gbps-usb32-logic-analyzer
  publisher: Kickstarter
- title: SLogic32U3 Quick Start
  url: https://wiki.sipeed.com/hardware/en/logic_analyzer/slogic32u3/Quick_Start.html
  publisher: Sipeed（公式Wiki）
- title: Sipeed SLogic32U3 - A high-speed 10 Gbps USB 3.2 logic analyzer (Crowdfunding)
  url: https://www.cnx-software.com/2026/10/09/sipeed-slogic32u3-high-speed-10-gbps-usb-3-2-logic-analyzer/
  publisher: CNX Software
buy:
- name: Kickstarter（Sipeed）
  url: https://www.kickstarter.com/projects/sipeed/slogic32u3-the-worlds-first-10gbps-usb32-logic-analyzer
  price: HK$1,169（1台、掲載時点）
  ships_jp: true
  giteki: 対象外
  note: リワードの発送先は「世界のどこでも」。日本向けの送料は支援時に表示される。お届けは2026年11月の予定で、出資は購入ではない。
alternatives:
- name: ZEROPLUS ロジックアナライザ Logic Cube LAP-C(16032)
  why: 国内の電子部品通販で買えるUSB接続のロジックアナライザ。クラファンの完成を待たず、今日から使える
  url: https://item.rakuten.co.jp/marutsuelec/99620/
  merchant: rakuten
  image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/85_1/99620.jpg"
gear:
- name: "UGREEN USB-C ケーブル 240W USB 3.2 Gen2 10Gbps 1m"
  why: "公式クイックスタートは、5Gbps以下の接続では速度が大きく落ちるとしている。PCがType-C端子なら、10Gbps対応のケーブルで接続を揃えられる"
  url: https://item.rakuten.co.jp/ugreen-gear/80150/
  merchant: rakuten
  image: "https://thumbnail.image.rakuten.co.jp/@0_mall/ugreen-gear/cabinet/10122288/80150.jpg"
faq:
- q: SLogic32U3は何チャンネルで、どこまで速いですか
  a: 32チャンネルです。サンプリングレートは4チャンネルで1400MS/s、8チャンネルで800MS/s、16チャンネルで400MS/s、32チャンネルで200MS/sです。
- q: 10Gbpsは実際に出ますか
  a: 10GbpsはUSBの回線速度です。Sipeedは実効の連続ストリームを800MB/s（6.4Gbps）としています。この速度が出るのはUSB 3.2 Gen2（10Gbps）の端子につないだときだけで、5Gbpsの端子では大きく落ち、USB 2.0の端子ではキャプチャできません。
- q: いくらですか
  a: Kickstarterで今選べる1台のリワードはHK$1,169（米ドル換算で約150ドル）です。HK$777・1,012・1,090の早割枠は締め切られています（2026年10月10日時点）。
- q: どのソフトで使えますか
  a: 公式にはSLogicView、ngscopeclient、sigrok-cliに対応し、インストール不要のWebアプリ「SLogicWeb」もあります。
- q: 技適は必要ですか
  a: 公式仕様に無線機能の記載はなく、USB-Cのバスパワーで動く有線の計測機器です。技適の対象外と判断できます。
- q: 日本で買えますか
  a: 国内の取扱いは掲載時点で確認できていません。Kickstarterのリワードは発送先が「世界のどこでも」で、日本からも支援できます。募集は日本時間2026年11月7日22時3分まで、お届けは2026年11月の予定です。日本向けの送料は支援時に表示されます。
modified: 2026-12-13
videos_after:
  - id: LKLH_HEQKxA
    title: "SLogic32U3 ADC Module Oscilloscope Function Demonstration"
    channel: "Sipeed Lab"
    published: 2026-10-19
    added: 2026-11-01
    note: "メーカー公開。別売りの ADC モジュールを付けて、オシロスコープとして使う動作の実演（英語）"
  - id: mQzbYntvUjY
    title: "Sipeed SLogic32U3 Review — A Powerful 32-Channel Logic Analyzer"
    channel: "Kerry Wong"
    published: 2026-12-05
    added: 2026-12-13
    note: "SLogic32U3 の実機レビュー動画（英語）"
---

Sipeedが、世界初のUSB 3.2 Gen2対応ロジックアナライザとうたう「SLogic32U3」のクラウドファンディングを始めた。2025年に出た3.2Gbps接続の「SLogic16U3」の後継機で、32チャンネル、最大1400MS/s、デジタル信号帯域350MHzという仕様だ。クラウドファンディングは製品の購入ではなく、出資である。

## 価格と募集状況（10月10日追記）

公開時に確認できていなかった価格と締切を、Sipeedからの連絡を受けてKickstarterのプロジェクトページで確かめ、追記した。

| 項目 | 内容（2026年10月10日時点） |
|---|---|
| 1台のリワード | HK$1,169（米ドル換算で約150ドル）。HK$777・1,012・1,090の早割枠は終了 |
| 複数台 | 3台セット HK$3,256、5台セット HK$5,060 |
| 支援額 | HK$1,056,160（目標HK$50,000の約21倍）、支援者684人 |
| 募集期限 | 日本時間2026年11月7日22時3分 |
| お届け予定 | 2026年11月 |
| 発送先 | 世界のどこでも（日本向けの送料は支援時に表示） |

支援額と支援者数は取得時点の値で、毎日動く。

## 何が速いのか

波形を本体に溜めずに、PCへそのまま流し込む設計になっている。本体には2GbitのDDR3があり、これを弾力的なバッファにして、実効800MB/s（6.4Gbps）でPCのメモリやディスクへストリーミングする。USBの回線速度は10Gbpsだが、実効値はそれより低い。この速度を出すにはPC側にUSB 3.2 Gen2（10Gbps）の端子が要る。公式のクイックスタートは、5Gbpsの端子では期待より明らかに遅くなり、USB 2.0の端子ではキャプチャできないとしている。青い端子でも5Gbpsのことが多いので、手持ちのPCの仕様を確かめておきたい。キャプチャできる長さは本体のメモリではなく、PC側の空きで決まる。

| 項目 | 仕様（Sipeed公式Wikiの記載） |
|---|---|
| チャンネル | 32（Mini-HDMI端子4つ、各8チャンネル） |
| サンプリングレート | 1400MS/s（4ch）、800MS/s（8ch）、400MS/s（16ch）、200MS/s（32ch） |
| デジタル信号帯域 | 350MHz |
| 入力電圧 | 0〜10V、しきい値は0〜6Vで0.1V刻み |
| 入力インピーダンス | 100kΩ |
| 接続 | USB-C。USB 3.2 Gen2（10Gbps）が前提。Gen1（5Gbps）では速度が大きく落ち、USB 2.0ではキャプチャできない（公式クイックスタート） |
| 筐体 | CNCアルミ、59×51×13mm |
| 電源 | USBバスパワー、定格5V 65mA |
| オプション | 4チャンネルADCモジュール（8ビット、100MS/s、アナログ帯域10MHz、安全入力±15V） |

Wikiは、SD UHS-I、eMMC HS200、Octal-SPIなどの高速バスの観測に足りる帯域だと説明している。プローブは15cmの同軸シールドケーブルで、Mini-HDMI端子の1つが8チャンネルを束ねる。ADCモジュールを足すと、同じ本体がサンプリングオシロスコープになる。

## ソフトウェア

標準はSLogicViewで、ngscopeclientとsigrok-cliも使える。Webアプリ「SLogicWeb」はインストール不要で、ブラウザからキャプチャでき、Android端末でも動くとされている。ファームウェアは無線ではなく、オンラインで更新できる。

## 日本で買える？使える？

技適：SLogic32U3は有線のUSB機器で、公式仕様に無線機能の記載はない。技適の対象外と判断してよい。

入手：「SLogic32U3 国内 発売」で検索したが、国内の販売や取扱店は見つからなかった。Kickstarterのリワードは発送先が「世界のどこでも」で、日本からも支援できる。1台はHK$1,169で、募集は日本時間11月7日22時3分まで。日本向けの送料は支援時に表示される。クラウドファンディングの出資は、遅延・仕様変更・未達のリスクがあり、納期は予定にすぎない。

代替：すぐ使いたいなら、国内の通販で買えるUSB接続のロジックアナライザがある。ただし、SLogic32U3のように32チャンネルを200MS/s以上で連続ストリーミングできる製品ではない。

向いている人：組み込み機器のバスを高速に観測したい電子工作・開発の人。数MHzのI2CやUARTを見る程度なら、ここまでの性能は要らない。支援する前に、使うPCにUSB 3.2 Gen2（10Gbps）の端子があるかを確かめておくこと。
