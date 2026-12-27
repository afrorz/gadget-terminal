---
title: TypixDeck Pro、61キーとラズパイCMを積む手のひらサイズのLinux PC。Kickstarterは359ドルから、調達額は5万ドル超
slug: typixdeck-pro-palm-linux-pc-kickstarter
seo_title: TypixDeck Proは359ドルから、日本で使える？
x_hook: |
  スマホより小さいのに、中身はちゃんとLinux PC。
  「TypixDeck Pro」は61キーの物理キーボードと3.2インチのタッチ画面を、アルミ削り出しの筐体に収めた。中身はラズパイのCM4/CM5を差し替えられる。
  ・Kickstarterは目標の10倍超
keyword: TypixDeck Pro
category: pc
date: 2026-12-05
modified: 2026-12-27
kicker: 米国のTypixNodeが、61キーの物理キーボードと3.2インチのタッチ画面を備えた手のひらサイズのLinux PC「TypixDeck Pro」をKickstarterで募集している。Raspberry Pi Compute Module（CM0/CM4/CM5）を差し替えて使い、本体のみのリターンは359ドルから。
tags:
  - TypixDeck Pro
  - TypixNode
  - Raspberry Pi
  - サイバーデッキ
  - Kickstarter
deadline: 2026-12-24
origin: CPR ワイオミング
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-05
  radio: Wi-Fi（CM4/CM5構成。Bluetoothの記載は確認できていない）
  note: TypixDeck Pro本体の型番での登録は確認できない。Compute Module 5（020-250058）とCM0（020-260249）はモジュール単体で総務省DBに登録がある
alternatives:
  - name: Raspberry Pi 5 8GB
    why: 本体のRaspberry Pi 5は総務省DBに技適の登録（020-230329）がある。キーボードも画面も別だが、同じArm Linux環境を国内の店で今日から組める。
    url: https://item.rakuten.co.jp/marutsuelec/2782704/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/marutsuelec/cabinet/04881820/230620/2782704_2.jpg"
faq:
  - q: TypixDeck Proはいくらですか
    a: Kickstarterの早期リターンは、Compute Moduleもストレージも付かない本体のみが359ドル、通常枠が389ドルです。CM4（1GB RAM）と32GBのmicroSDが付く構成は439ドルです。2026年12月5日時点の値です。
  - q: 技適は取得していますか
    a: TypixDeck Pro本体の型番での登録は確認できていません。載せるCompute Module 5とCM0は、それぞれ総務省の登録情報に載っています。ただし本体として届いた製品の扱いは、届いてから確かめる必要があります。
  - q: 日本で買えますか
    a: Kickstarterは世界中への発送をうたっていますが、日本向けの送料と関税は掲載時点で確認できていません。出資は購入ではありません。
  - q: いつ届きますか
    a: キャンペーンは2026年12月24日まで。お届け予定は、今回取得できた情報では確認できていません。
embeds:
  - type: youtube
    id: wawcijWPnX0
    caption: "メーカー公式の紹介動画（Typixnode）"
images:
  - url: "https://typixnode.com/assets/cyberdeck.png"
    caption: 左に61キーのキーボード、右に3.2インチの画面。本体は削り出しのアルミ。手前の側面にUSB-Cと3.5mmの音声端子が見える（設計データのレンダリング）
  - url: "https://typixnode.com/assets/cyberdeck-open.png"
    caption: 上から見た図。画面の下側の側面にUSB-Aなどのポートが並ぶ（設計データのレンダリング）
credit: TypixNode 公式製品ページ
clips:
- file: typixdeck-pro-palm-linux-pc-kickstarter/type.mp4
  caption: "親指で打てる61キー（3.2インチのタッチ画面）"
  credit: "TypixNode 公式 YouTube"
  source: "https://www.youtube.com/watch?v=wawcijWPnX0"
- file: typixdeck-pro-palm-linux-pc-kickstarter/inside.mp4
  caption: "中身はラズパイ（CM4／CM5を差し替え）"
  credit: "TypixNode 公式 YouTube"
  source: "https://www.youtube.com/watch?v=wawcijWPnX0"
- file: typixdeck-pro-palm-linux-pc-kickstarter/battery.mp4
  caption: "起動の前から電池残量（ESP32-S3が電源を管理）"
  credit: "TypixNode 公式 YouTube"
  source: "https://www.youtube.com/watch?v=wawcijWPnX0"
sources:
  - title: "TypixDeck Pro: A Palm-Sized Linux PC with a 61-Key Keyboard（Kickstarter。金額・支援者数は2026年12月5日時点）"
    url: https://www.kickstarter.com/projects/typixnode/typixdeck-a-palm-sized-linux-computer
    publisher: Kickstarter（公式）
  - title: TypixDeck — A fanless Linux computer
    url: https://typixnode.com/typixdeck
    publisher: TypixNode（公式）
  - title: Palm-sized Linux PC puts Pi-powered computing in your pocket
    url: https://newatlas.com/computers/typixdeck-pro-pocket-linux-computer/
    publisher: New Atlas
  - title: TypixDeck（作り手のプロジェクトログ）
    url: https://hackaday.io/project/206588-typixdeck
    publisher: Hackaday.io
---

米国ワイオミング州を拠点とするTypixNodeが、物理キーボード付きの手のひらサイズLinux PC「TypixDeck Pro」をKickstarterで募集している。2026年11月24日に始まり、締め切りは12月24日。これは**まだ製品ではなく、出資の募集**で、納期の遅れや仕様の変更がありうる。

2026年12月5日時点で、調達額は50,555ドル、支援者は132人。目標の5,000ドルに対して約1,011%に達している。通貨は米ドル建て。

## どんな製品か

本体の前面は、3.2インチ・1024×768の静電容量式タッチ画面と、バックライト付きの61キーのキーボードで構成される。キー入力にはオープンソースのQMKファームウェアを使い、Shift・Fn・Symの各レイヤーで記号や機能を呼び出す。筐体は6061-T6アルミの削り出しで、CM0とCM4の構成はファンなしで動く、とされている。

中身は、Raspberry Pi Compute Module（CM4/CM5）を差し替える方式だ。CM0はアダプター経由で載せる。補助にESP32-S3を持ち、電源管理を受け持つほか、Linuxが起動する前から電池残量を画面に出せる。CM5向けの専用ケースと冷却ファンは開発中で、掲載時点では未完成。

| 項目 | 内容 |
|---|---|
| 画面 | 3.2インチ、1024×768、静電容量式タッチ |
| キーボード | 61キー、バックライト付き、QMK |
| 対応モジュール | Raspberry Pi CM4 / CM5（CM0はアダプター経由） |
| ポート | Micro-HDMI、USB-A×2、USB-C×3、3.5mm音声、microSD |
| 拡張 | 内部にM.2 2230 NVMeスロット、CSIカメラ用コネクタ |

作り手は回路図・設計データ・ファームウェアの公開を予定しているが、実際の公開内容は届く前には確かめられない。

## 価格と条件（Kickstarter、掲載時点）

| リターン | 価格 | 内容 |
|---|---|---|
| 早期割引 | 359ドル | 本体のみ（Compute Moduleとストレージは含まない） |
| 通常 | 389ドル | 本体のみ |
| CM4構成 | 439ドル | CM4（RAM 1GB）と32GBのmicroSD |

本体のみのリターンには、Compute Moduleもストレージも含まれない。実際に動かすには、別にCMを用意する必要がある。TypixNodeにとっては初のKickstarterで、試作品は動いているが、量産の実績はまだない。この点は支援前に見ておきたい。

## 日本で買える？使える？

**日本から支援はできるが、国内の販売元はまだ見つかっていない。技適は、載せるモジュール側には登録がある。**

Kickstarterのリターンは世界中に発送とされるが、日本向けの送料と関税は掲載時点で確認できていない。国内の販売元は見つかっていない。

無線は、CM4/CM5の構成でWi-Fiを使う。総務省の登録情報では、TypixDeck Pro本体の型番での技適は確認できなかった。一方で、載せるCompute Module 5（Raspberry Pi RM0, Compute Module 5 又は Raspberry Pi 500、020-250058）とCM0（020-260249）は、それぞれモジュールとして登録がある。本体として届く製品の扱いは、届いてから確かめたい。国内で使うなら、技適の表示のある構成を選ぶのが安全だ。

キーボード付きのArm Linux環境が今日から必要なら、国内で売られているRaspberry Pi 5（技適の登録は020-230329）に、キーボードと画面を足して組める。TypixDeckのような一体型の携帯性は無いが、国内保証と入手性がある。一体型が目的なら、国内向けの案内を待つか、届いてから技適の表示を確かめる前提で支援するかを選ぶことになる。日本向けの案内が出たら追記する。

## 注意点

- 金額と支援者数は、2026年12月5日時点のKickstarterの値
- 納期は予定で、クラウドファンディングでは遅れるほうが多い
- 本体のみのリターンにはCompute Moduleが含まれない
