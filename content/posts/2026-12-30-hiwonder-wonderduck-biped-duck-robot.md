---
title: Hiwonder WonderDuck、強化学習で歩き方を覚えるアヒル型二足歩行ロボット。RK3566搭載で599.99ドル
slug: hiwonder-wonderduck-biped-duck-robot
seo_title: WonderDuckは599.99ドル、アヒル型ロボット
x_hook: |
  このアヒルは、歩き方を自分で学ぶ。
  Hiwonderの「WonderDuck」は15自由度の二足歩行ロボット。シミュレーションで強化学習をさせ、学習済みモデルを実機で50Hz動かす。
  ・Rockchip RK3566、8MPカメラ搭載
  ・599.99ドル（約9万2千円）
keyword: WonderDuck
category: weird
date: 2026-12-30
kicker: Hiwonder の WonderDuck は、Rockchip RK3566と15自由度のサーボを備えたアヒル型の二足歩行ロボットです。MuJoCoのシミュレーションで強化学習をさせ、学習済みモデルをONNX形式で実機に載せられます。公式ストアの価格は599.99ドルからです。
tags:
  - WonderDuck
  - Hiwonder
  - 二足歩行ロボット
  - 強化学習
  - RK3566
giteki:
  status: 確認できない
  number: []
  checked: 2026-12-30
  radio: Wi-Fi / Bluetooth LE
  note: 型番が非公開で特定できない
origin: SZX 深圳
alternatives:
  - name: 近藤科学 KHR-3HV 二足歩行ロボット組立キット
    why: 国内メーカーの二足歩行ロボットキット。国内の販売店で買え、サポートも日本語で受けられる。強化学習ではなく、モーションを自分で組む方向の製品で、価格は WonderDuck より高い。
    url: https://item.rakuten.co.jp/grass-road/ko-3210/
    merchant: rakuten
    image: "https://thumbnail.image.rakuten.co.jp/@0_mall/grass-road/cabinet/robot/01557354/03210.jpg"
embeds:
  - type: youtube
    id: Jdku5EaHrXU
    caption: メーカー公式の紹介動画。歩く、座る、起き上がる、布を拾う様子を続けて見られる（Hiwonder、36秒）
images:
  - url: "https://cdn.shopify.com/s/files/1/0084/2799/5187/files/WonderDuck-1.jpg?v=1796196576"
    caption: 白と黄色の2体。首の先にカメラ付きの頭、黒いサーボの脚。公式製品ページの画像
  - url: "https://cdn.shopify.com/s/files/1/0084/2799/5187/files/WonderDuck-2-1.jpg?v=1795436098"
    caption: 頭部に収まるRK3566の制御基板。32GBのTFカード、1GB RAM、クアッドコアCortex-A55と記載。公式製品ページの画像
  - url: "https://cdn.shopify.com/s/files/1/0084/2799/5187/files/WonderDuck-3-1.jpg?v=1795512639"
    caption: シミュレーションの学習から50Hzのエッジ実行までの4段階。公式製品ページの画像
credit: Hiwonder 公式製品ページ
clips:
- file: hiwonder-wonderduck-biped-duck-robot/yt-getup.mp4
  caption: "床に倒れた状態から、頭を支えにして立ち上がる"
  credit: "Hiwonder 公式 YouTube"
  source: "https://www.youtube.com/watch?v=Jdku5EaHrXU"
- file: hiwonder-wonderduck-biped-duck-robot/yt-cloth.mp4
  caption: "しゃがんで床の布をくちばしでくわえ、持ち上げる"
  credit: "Hiwonder 公式 YouTube"
  source: "https://www.youtube.com/watch?v=Jdku5EaHrXU"
- file: hiwonder-wonderduck-biped-duck-robot/yt-kick.mp4
  caption: "小さなサッカーボールに歩み寄って蹴る"
  credit: "Hiwonder 公式 YouTube"
  source: "https://www.youtube.com/watch?v=tiY8MkiwefY"
sources:
  - title: "Hiwonder WonderDuck: Open-Source Embodied AI Bipedal Robot（Hiwonder 公式）"
    url: https://www.hiwonder.com/products/wonderduck
    publisher: Hiwonder
  - title: "Hiwonder WonderDuck – A Rockchip RK3566-powered duck-like bipedal robot designed for reinforcement learning（CNX Software）"
    url: https://www.cnx-software.com/2026/12/29/hiwonder-wonderduck-a-rockchip-rk3566-powered-duck-like-bipedal-robot-designed-for-reinforcement-learning/
    publisher: CNX Software
faq:
  - q: WonderDuck はいくらですか
    a: Hiwonder公式ストアでは本体のみが599.99ドル、PS3コントローラー付きが619.99ドル、コントローラーと翼付きが639.99ドルです。2026年12月30日時点の値です。
  - q: 日本へ送ってもらえますか
    a: 公式ストアの配送案内では、日本は499ドル以上の注文で送料無料の対象地域に含まれています。関税や税の扱いは、注文時に確認が必要です。
  - q: 技適は取得していますか
    a: 確認できていません。Wi-FiとBluetooth LEを備えますが、型番が特定できず、総務省のデータベースでの確認はできていません。
---

WonderDuck は、Hiwonder が公式ストアで販売しているアヒル型の二足歩行ロボットです。公式ページでは掲載時点で在庫ありで、「世界中に出荷中」と案内されています。価格は本体のみで599.99ドルです。CNX Software が2026年12月29日に紹介しました。

## どんな製品か

Rockchip RK3566（クアッドコアCortex-A55）を頭部に積み、サーボの低レベル制御はAT32マイコンが受け持ちます。サーボは15自由度（モーター付きの翼を足すと17）で、くちばしも動いて小物をつかめます。

| 項目 | 内容 |
|---|---|
| SoC・メモリ | Rockchip RK3566、1GB LPDDR4、32GB microSD |
| カメラ | 800万画素 Sony IMX219、画角160度 |
| センサー | 6軸IMU 2個、ToF距離センサー（最大2m）、マイク、スピーカー |
| 無線 | Wi-Fi、Bluetooth LE |
| 電源 | 7.4V／2,200mAh リチウム電池、8.4V／2A 充電器 |
| 寸法・重量 | 285.8×158.6×143.9mm、815g |
| OS | Ubuntu |

特徴は学習の流れです。デスクトップアプリ「WonderRL」では、MuJoCoの物理シミュレーションでPPO（強化学習の手法）を回せます。ただしアプリは用意された課題と報酬関数に限られ、独自の動きを学ばせるにはPythonの学習フレームワークを使います。推奨はRTX 3060以上のGPUです。学習済みモデルはONNXで書き出し、実機で50Hzで動かします。基本の歩行・座る・立つ・バランスの回復は最初から入っています。

物体検出と人の追従は、量子化したYOLO26nがRK3566のNPUで処理します。操作はスマホアプリ、PS3コントローラー、Webの「WonderDuck Studio」から行えます。基板と部品の設計ファイルは公開されていますが、ライセンスはCC BY-NC-SA 4.0で、商用利用はできません。

## 近い製品と価格

CNX Software は、Pollen RoboticsとHugging Faceの「Microduck」と構成が近いと指摘しています。共通点はRK3566、15自由度、2つのIMU、くちばしです。Microduckは32GBのeMMCと8×8のToFセンサーで、WonderDuckはmicroSDと単一ゾーンのToFセンサーです。

価格は色（黄・青・黒・白）を問わず、本体のみ599.99ドル、PS3コントローラー付き619.99ドル、コントローラーと翼付き639.99ドルです。教育・研究向けの組み立て済みロボットとして考えると、おもちゃの価格帯ではありません。

## 日本で買える？使える？

**日本の販売元はまだ確認できていませんが、公式ストアは日本を送料無料（499ドル以上）の対象地域に入れています。技適の確認が取れれば、国内で使える見込みはあります。**

注文する場合の確認事項は2つです。1つは、Wi-FiとBluetooth LEを内蔵するため、技適です。型番が特定できず、総務省のデータベースでの確認はできていません。無線を使う前に、型番を公式に確かめる必要があります。もう1つは、付属の8.4V／2A充電器のプラグ形状と入力電圧、電気用品安全法（PSE）の扱いで、いずれも確認できていません。

関税と消費税は別にかかる場合があります。海外メーカーが日本向けの販売に合わせて技適を取るのはよくあることです。

日本上陸を待つうえで、まだ分かっていないことは次のとおりです。

- 技適の型番と取得状況
- 充電器のプラグ形状とPSEの扱い
- 国内の販売元

強化学習そのものを試したいだけなら、公式のブラウザ版シミュレーターを実機なしで動かせます。国内で買える二足歩行ロボットなら、近藤科学のキットが選択肢になりますが、価格は高く、学習の仕組みも別です。日本向けの動きがあれば追記します。
