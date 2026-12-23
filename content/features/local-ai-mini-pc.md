---
title: 家でAIをガンガン動かしたい人のミニPC、メモリの大きさで選ぶ7台
seo_title: ローカルAI向けミニPCの選び方、日本で買える7台
slug: local-ai-mini-pc
eyebrow: FEATURE / LOCAL AI
description: 手元のパソコンで大きな言語モデル（ローカルLLM）を動かしたい人向けに、日本で正規に買える小型PCを7台選びました。決め手はAIに使えるメモリの大きさです。Mac mini、GEEKOM、GMKtec、MINISFORUM、NVIDIA DGX Sparkを、技適まで確かめて並べています。
lede: クラウドのAIに頼らず、自分の机の上で大きなAIを動かしたい。そう考える人が増え、メモリを64GBから192GBまで積んだ小さな箱が次々に出ています。どこまでの大きさのAIを動かしたいかで、選ぶべき箱は変わります。日本で正規に買える7台を、メモリの小さい順に並べました。
updated: 2026-12-23
japan_hint: 家で大きなAIを動かせる小型PCは、日本の公式ストアでも買えます。Mac mini、GEEKOM、GMKtec、MINISFORUM、NVIDIA DGX Sparkの7台を、技適まで確かめてまとめました。
photo_bg: white
compare:
  heading: 7台を比べる
  columns: [AIに使えるメモリ, チップ, 値段（掲載時点）, 大きさ, 技適]
  note: メモリはどの機種も基板に付いたもので、あとから増やせません。最初の構成選びがすべてです。名前を押すと、その機種の説明に戻ります。
products:
  - name: Mac mini（M5 Pro）
    hook: "いちばん小さく、Macのまま始められる"
    brand: Apple
    spec:
      AIに使えるメモリ: "最大64GB"
      チップ: "Apple M5 Pro"
      値段（掲載時点）: "299,800円から（24GB）"
      大きさ: "12.7cm角・高さ5.0cm"
      技適: "型式を照合できず"
    specs:
      チップ: "Apple M5 Pro（15コアCPU、16コアGPU、メモリ帯域307GB/s）"
      メモリ: "ユニファイドメモリ 24GB（48GB・64GBに変更可）"
      映像出力・端子: "Thunderbolt 5"
      Wi-Fi: "Wi-Fi 7（Apple N1）・Bluetooth 6"
      有線LAN: "2.5ギガ（10ギガに変更可）"
      大きさ・重さ: "12.7×12.7×5.0cm・0.73kg"
    image: "https://www.apple.com/v/mac-mini/ab/images/overview/highlights/highlights_design__b5v3zy2alo5e_large.jpg"
    credit: Apple（日本）
    images:
      - url: "https://www.apple.com/v/mac-mini/ab/images/overview/welcome/welcome_hero__ckmy0qsqi8ia_large.jpg"
        credit: Apple（日本）
      - url: "https://www.apple.com/v/mac-mini/ab/images/overview/design/design_pb__cxvqbmm5dfcm_large.jpg"
        credit: Apple（日本）
    price: 299,800円から（Apple公式サイト、M5 Pro・24GB＋512GB、掲載時点）
    where: Appleの公式サイトとApple Store。メモリを48GB・64GBにした構成の値段は、注文の画面で選んで確かめてください
    giteki: Appleの日本の直販だが、新しい型の型式番号（Aで始まる番号）が公開のページに無く、総務省のデータベースと照らし合わせられなかった。前の型（M4）の型式 A3238・A3239 は登録あり（003-240214、003-240215）
    note: |
      7台の中でいちばん小さく、いちばん安く始められる1台です。Appleのチップは、CPUとグラフィックが同じメモリを分け合う作りで、**メモリの多くをAIのモデルに回せます**。M5 Proを選ぶと、メモリを最大64GBまで積めます。

      Appleは製品ページで、OllamaやLM StudioといったAIを動かすアプリが使えること、自分の言語モデルの調整（ファインチューニング）にも使えることを書いています。普段使っているMacの延長で、家のAIを始めたい人に向きます。

      気をつけたいのは上限です。メモリは64GBまでで、128GB以上を積める下の機種と比べると、動かせるモデルの大きさに差が出ます。技適は、新しい型の型式番号が公開されておらず、このページでは確かめきれませんでした。そのため「条件つき」にしています。
    url: https://www.apple.com/jp/shop/buy-mac/mac-mini
    buy_label: Appleの公式サイトで見る
    source: https://www.apple.com/jp/mac-mini/
    availability: caution
  - name: A9 Mega
    hook: "日本の会社が売る、3年保証の128GB機"
    brand: GEEKOM
    spec:
      AIに使えるメモリ: "64GB / 128GB"
      チップ: "Ryzen AI Max+ 388 / 395"
      値段（掲載時点）: "399,900円 / 599,900円"
      大きさ: "171×171×70.9mm"
      技適: "仕様表にTELEC"
    specs:
      チップ: "Ryzen AI Max+ 395（128GB版）、Ryzen AI Max+ 388（64GB版）"
      グラフィック: "Radeon 8060S"
      AI性能: "最大126TOPS（395）、118TOPS（388）"
      メモリ: "LPDDR5 128GB / 64GB（基板に固定、**増やせない**）"
      ストレージ: "M.2 2280 PCIe 4.0（差し込み口2つ、最大4TB）"
      映像出力: "HDMI 2.1×2・USB4×2"
      Wi-Fi: "Wi-Fi 7・Bluetooth 5.4"
      大きさ・重さ: "171×171×70.9mm・1.9kg（電源アダプター込み）"
    image: "https://cdn.shopify.com/s/files/1/0812/8377/6796/files/a9mega_395.jpg"
    credit: GEEKOM 公式ストア（日本）
    images:
      - url: "https://cdn.shopify.com/s/files/1/0812/8377/6796/files/a9mega_388.jpg"
        credit: GEEKOM 公式ストア（日本）
      - url: "https://cdn.shopify.com/s/files/1/0812/8377/6796/files/a9_mega_7.png"
        credit: GEEKOM 公式ストア（日本）
    price: 599,900円（GEEKOM公式ストア、395・128GB＋2TB、掲載時点）
    where: GEEKOMの日本公式ストア（ギコム株式会社）。388・64GB＋2TBは399,900円。どちらも3年保証が付く（掲載時点）
    giteki: 公式の仕様表の「認証」にTELEC（技適）を記載。総務省のデータベースでは、A9 Megaの名前の登録は見つからなかった
    note: |
      AMDのRyzen AI Max+を積んだ、GEEKOMのAI向けの最上位です。128GBの395版と、64GBの388版の2つがあります。どちらもCPUとグラフィックが同じメモリを分け合う作りで、**大きなメモリをAIのモデルに回せます**。

      GEEKOMは製品ページで、最大1,800億パラメータの量子化したモデルまで、128GB版と64GB版それぞれの速さの表を出しています。自分の動かしたいモデルがどのくらいの速さで動くのか、買う前に目安をつけやすい機種です。

      売っているのは日本の法人のギコム株式会社で、公式ストアで買うと**3年の保証**が付きます。今回の7台で保証がいちばん長い機種です。有線LANは、ページの上の紹介と仕様表で数字が食い違っていたため、このページでは書いていません。
    url: https://www.geekom.jp/products/geekom-ai-minipc-a9-mega
    source: https://www.geekom.jp/products/geekom-ai-minipc-a9-mega
    availability: verified
  - name: EVO-X2
    hook: "技適の確認がいちばん手厚い、64GBから選べる定番"
    brand: GMKtec
    spec:
      AIに使えるメモリ: "64GB / 128GB"
      チップ: "Ryzen AI Max+ 395"
      値段（掲載時点）: "347,999円 / 566,999円"
      大きさ: "193×186×77mm"
      技適: "証明書を公開・総務省に登録"
    specs:
      チップ: "Ryzen AI Max+ 395（16コア32スレッド、最大5.1GHz）"
      グラフィック: "Radeon 8060S"
      メモリ: "LPDDR5X-8000 64GB / 128GB（基板に固定、**増やせない**）"
      ストレージ: "PCIe 4.0 M.2 2280 SSD 1TB（差し込み口2つ）"
      映像出力: "HDMI 2.1・DisplayPort 1.4・USB4（最大4画面）"
      Wi-Fi: "Wi-Fi 7・Bluetooth 5.4"
      有線LAN: "2.5ギガ"
      大きさ: "193×185.8×77mm"
    image: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/X2_1.png"
    credit: GMKtec 公式ストア（日本）
    images:
      - url: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/X2_2_f3ad07bb-a32e-48c8-a2b8-756b10689113.png"
        credit: GMKtec 公式ストア（日本）
      - url: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/X2_5_db2fd67f-323a-4c94-8a4a-689c93cb8d63.png"
        credit: GMKtec 公式ストア（日本）
    price: 347,999円（GMKtec公式ストア、64GB＋1TB、掲載時点）
    where: GMKtecの日本向け公式ストア。128GB＋1TBは566,999円、128GB＋2TBは583,000円（掲載時点）
    giteki: 公式の製品ページで技適の証明書を公開（2026年8月21日付）。総務省のデータベースにも、GMKtec名義で「EVO-X2」を含む登録（210-252443、210-267989）を確認
    note: |
      Ryzen AI Max+ 395の小型PCとして、日本でいちばん早くから売られている定番です。64GBと128GBを選べ、**64GBなら30万円台**で始められます。

      AMDは、このチップで128GBを積んだ機種なら、Windowsで最大96GBをグラフィックに割り当て、LM Studioで**最大1,280億パラメータ**の言語モデルを動かせるとしています。大きなモデルまで見据えるなら128GB、まず試したいなら64GB、という選び方になります。

      技適は、公式の製品ページが証明書を公開し、総務省のデータベースにも機種名で載っています。今回の7台で、確認がいちばん手厚い機種です。
    url: https://jp.gmktec.com/products/gmktec-evo-x2-amd-ryzen%E2%84%A2-ai-max-395-mini-pc
    rakuten:
      url: https://item.rakuten.co.jp/gmktecdirect/evo-x2/
      shop: GMKtecDirect
    source: https://jp.gmktec.com/products/gmktec-evo-x2-amd-ryzen%E2%84%A2-ai-max-395-mini-pc
    availability: official
  - name: EVO-X3
    hook: "128GBだけに絞った、EVO-X2の次の1台"
    brand: GMKtec
    spec:
      AIに使えるメモリ: "128GB（うち最大96GBをグラフィックに）"
      チップ: "Ryzen AI Max+ 395"
      値段（掲載時点）: "607,999円"
      大きさ: "公式の本文に記載なし"
      技適: "総務省に登録"
    specs:
      チップ: "Ryzen AI Max+ 395（16コア32スレッド、最大5.1GHz）"
      グラフィック: "Radeon 8060S（40CU）"
      AI性能: "最大126TOPS"
      メモリ: "LPDDR5X 128GB（最大8000MT/s、基板に固定、**増やせない**）"
      ストレージ: "M.2 PCIe 4.0×4（差し込み口2つ、合計最大16TB）"
      拡張: "OCuLink（PCIe Gen4×4）"
    image: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/EVOX3_3_3.jpg"
    credit: GMKtec 公式ストア（日本）
    images:
      - url: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/18EVOX3_1080x1080_e86e8982-10fd-4bfa-a927-555380f0f49c.jpg"
        credit: GMKtec 公式ストア（日本）
    price: 607,999円（GMKtec公式ストア、128GB＋2TB、掲載時点）
    where: GMKtecの日本向け公式ストア。128GB＋4TBは649,100円（掲載時点）
    giteki: 総務省のデータベースで、GMKtec名義の登録（210-252443、210-267989）の型式の一覧に「EVO-X3」を確認
    note: |
      EVO-X2と同じRyzen AI Max+ 395を積み、メモリを**128GBだけ**にした機種です。公式は、128GBのうち最大96GBをグラフィックの専用メモリとして割り当てられるとしています。

      GMKtecは製品ページで、**2,350億パラメータ**の大規模言語モデルに対応するとうたっています。同じチップでAMDが言っている「最大1,280億」より大きな数字で、量子化の度合いなど条件の違いがありそうです。外付けのグラフィックや機器をつなげるOCuLinkの端子もあります。

      技適は、総務省のデータベースのGMKtec名義の登録に、型式としてEVO-X3の名前が入っています。大きさと重さは、公式ページの本文では確かめられませんでした。
    url: https://jp.gmktec.com/products/gmktec-evo-x3-amd-ryzen%E2%84%A2-ai-max-395-%E3%83%9F%E3%83%8Bpc
    rakuten:
      url: https://item.rakuten.co.jp/gmktecdirect/evo-x3/
      shop: GMKtecDirect
    source: https://jp.gmktec.com/products/gmktec-evo-x3-amd-ryzen%E2%84%A2-ai-max-395-%E3%83%9F%E3%83%8Bpc
    availability: official
  - name: MS-S1 MAX
    hook: "電源を内蔵し、拡張スロットまで持つ大きめの箱"
    brand: MINISFORUM
    spec:
      AIに使えるメモリ: "64GB / 128GB / 192GB"
      チップ: "Ryzen AI Max+ 395 / 495"
      値段（掲載時点）: "460,799円から"
      大きさ: "222×206×77mm"
      技適: "記載なし"
    specs:
      チップ: "Ryzen AI Max+ 395（64GB・128GB版）、Ryzen AI Max+ 495（192GB版）"
      AI性能: "最大126TOPS（395）、131TOPS（495）"
      メモリ: "LPDDR5x 64GB / 128GB / 192GB（基板に固定、**増やせない**）"
      ストレージ: "M.2 2280 PCIe 4.0（差し込み口2つ、最大16TB）"
      拡張: "PCIe x16スロット"
      映像出力: "HDMI・USB4 V2×2・USB4×2"
      Wi-Fi: "Wi-Fi 7・Bluetooth 5.4"
      有線LAN: "10ギガ×2"
      大きさ・重さ: "222×206×77mm・2.8kg（電源内蔵）"
    image: "https://cdn.shopify.com/s/files/1/0498/1296/3494/files/MS-S1MAX01.png"
    credit: MINISFORUM 公式ストア（日本）
    images:
      - url: "https://cdn.shopify.com/s/files/1/0498/1296/3494/files/MS-S1MAX02.png"
        credit: MINISFORUM 公式ストア（日本）
      - url: "https://cdn.shopify.com/s/files/1/0498/1296/3494/files/MS-S1MAX03.png"
        credit: MINISFORUM 公式ストア（日本）
    price: 460,799円（税込、MINISFORUM公式ストア、395・64GB＋2TB、掲載時点）
    where: MINISFORUMの日本向け公式ストア。395・128GB＋2TBは691,999円、495・192GB＋2TBは1,167,999円（掲載時点は品切れ）
    giteki: 本体の登録は総務省のデータベースで見つからず、公式ストアにも技適の記載はない。無線は差し替え式の部品で、型番が公表されていない
    note: |
      7台の中で、いちばん「小さなワークステーション」に近い機種です。**電源を本体に内蔵**していて大きな電源アダプターが要らず、グラフィックボードなどを挿せる**PCIe x16のスロット**まで持っています。有線LANは10ギガが2つです。

      メモリは64GB、128GB、それに新しいRyzen AI Max+ 495を積んだ192GBの3つから選べます。公式は、Llama・Qwen・DeepSeekなど主な言語モデルに対応し、2台をつなげば2,350億パラメータのモデルを動かせるとしています。

      気をつけたいのは技適です。MINISFORUMの日本向けの製品は、今回も製品ページに技適の記載がなく、総務省のデータベースにも本体の登録が見つかりませんでした。そのため「条件つき」にしています。
    url: https://www.minisforum.jp/products/minisforum-ms-s1-max-64gb
    source: https://www.minisforum.jp/products/ms-s1-max
    availability: caution
  - name: DGX Spark
    hook: "NVIDIAのCUDAがそのまま使える、128GBの小箱"
    brand: NVIDIA
    spec:
      AIに使えるメモリ: "128GB"
      チップ: "NVIDIA GB10 Grace Blackwell"
      値段（掲載時点）: "見積もり"
      大きさ: "150×150×50.5mm"
      技適: "NVIDIAの規制情報に記載"
    specs:
      チップ: "NVIDIA GB10 Grace Blackwell（20コアのArm CPU、FP4で最大1PFLOP）"
      メモリ: "LPDDR5x 128GB（CPUとGPUで共有）"
      ストレージ: "4TB NVMe（自己暗号化）"
      ネットワーク: "10ギガの有線LAN・ConnectX-7"
      Wi-Fi: "Wi-Fi 7・Bluetooth 5.3"
      映像出力・端子: "HDMI 2.1a・USB-C×4"
      OS: "DGX OS（Linux）"
      大きさ・重さ: "150×150×50.5mm・1.2kg"
    image: "https://marketplace.nvidia.com/developer/_next/static/media/dgx-spark.b8400a71.jpg"
    credit: NVIDIA
    price: オープン価格（正規代理店のリョーサン菱洋エレクトロで見積もり、掲載時点）
    where: NVIDIAの正規代理店リョーサン菱洋エレクトロ（見積もり）。ツクモでは1,189,980円で売られていたが、掲載時点で販売終了
    giteki: NVIDIA公式の規制情報（DGX Spark User Guide）の日本の項に「技術基準適合証明等を受けた特定無線設備を装着している」と記載。中の無線部品 MediaTek MT7925B14L は、総務省のデータベースに MediaTek名義で登録あり（020-240073）
    note: |
      今回の7台で、ただ1つNVIDIAのチップを積んだ機種です。AIの開発でいちばん広く使われているNVIDIAの**CUDAがそのまま使える**のが、ほかの6台との大きな違いです。中身はArmのCPUとBlackwell世代のGPUを1つにしたGB10で、128GBのメモリを両方で分け合います。

      NVIDIAは、128GBで**最大2,000億パラメータ**のモデルの推論、最大700億パラメータのモデルの調整（ファインチューニング）ができるとしています。2台をつなげば、最大4,000億パラメータまで広がります。

      気をつけたいのは買いやすさです。日本では、正規代理店のリョーサン菱洋エレクトロが見積もりで売っていて、ツクモでは掲載時点で販売が終わっていました。OSはLinuxのDGX OSで、WindowsやMacのようには使えません。そのため「条件つき」にしています。
    url: https://ryoyo-gpu.jp/product/dgx/spark/
    buy_label: 正規代理店のページで見る
    source: https://docs.nvidia.com/dgx/dgx-spark/compliance.html
    availability: caution
  - name: EVO-X5 Pro
    hook: "192GBを積む、1台で最大級の箱"
    brand: GMKtec
    spec:
      AIに使えるメモリ: "192GB（うち最大160GBをグラフィックに）"
      チップ: "Ryzen AI Max+ PRO 495"
      値段（掲載時点）: "1,074,998円"
      大きさ: "公式の本文に記載なし"
      技適: "「EVO-X5」の名前だけ登録"
    specs:
      チップ: "Ryzen AI Max+ PRO 495（16コア32スレッド、最大5.2GHz）"
      グラフィック: "Radeon 8065S（40CU）"
      メモリ: "LPDDR5X-8533 192GB（基板に固定、**増やせない**）"
      ストレージ: "M.2 2280（差し込み口3つ、合計最大24TB）"
      映像出力: "HDMI 2.1・USB4 / USB4 V2×4（最大4画面）"
      Wi-Fi: "Wi-Fi 7・Bluetooth 5.4"
      有線LAN: "10ギガ×2"
    image: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/800_800.jpg"
    credit: GMKtec 公式ストア（日本）
    images:
      - url: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/EVO-X5PRO_ja_800x800_8681bcdd-f95c-4203-aa51-65dd91fc49a8.jpg"
        credit: GMKtec 公式ストア（日本）
      - url: "https://cdn.shopify.com/s/files/1/0718/4518/3540/files/224b433d5a72e77ec118819f37dd613e.jpg"
        credit: GMKtec 公式ストア（日本）
    price: 1,074,998円（GMKtec公式ストア、192GB＋2TB、掲載時点）
    where: GMKtecの日本向け公式ストア。192GB＋4TBは1,125,998円（掲載時点）
    giteki: 総務省のデータベースのGMKtec名義の登録（210-252443）に「EVO-X5」の名前はあるが、「EVO-X5 Pro」の名前は見当たらない。製品ページにも技適の記載はない
    note: |
      今回の7台で、1台に積めるメモリがいちばん多い機種です。新しいRyzen AI Max+ PRO 495に**192GB**を組み合わせ、公式はそのうち最大160GBをグラフィックの専用メモリに割り当てられるとしています。

      GMKtecは製品ページで、**3,200億パラメータ**の大規模言語モデルを手元で動かせるとうたっています。128GBの機種では収まらない大きなモデルを、1台で試したい人のための箱です。有線LANは10ギガが2つ、SSDの差し込み口は3つあります。

      気をつけたいのは値段と技適です。100万円を超え、Mac miniが3台以上買えます。技適は、総務省のデータベースに「EVO-X5」の名前はあるものの、「EVO-X5 Pro」の名前は見つからず、同じ製品と言い切れませんでした。そのため「条件つき」にしています。
    url: https://jp.gmktec.com/products/gmktec-evo-x5-pro-amd-ryzen%E2%84%A2ai-max-pro-495-%E3%83%9F%E3%83%8Bpc
    rakuten:
      url: https://item.rakuten.co.jp/gmktecdirect/evo-x5pro/
      shop: GMKtecDirect
    source: https://jp.gmktec.com/products/gmktec-evo-x5-pro-amd-ryzen%E2%84%A2ai-max-pro-495-%E3%83%9F%E3%83%8Bpc
    availability: caution
excluded:
  - name: ASUS Ascent GX10
    why: DGX Sparkと同じNVIDIAのGB10を積んだASUSの機種で、ASUSの日本の公式ストアで1,610,820円（128GB＋1TB、掲載時点）で売っています。ただ、取得している認証の欄に技適（TELEC）の記載がなく、総務省のデータベースでも登録が見つかりませんでした。確認が取れたら載せます。
  - name: HP Z2 Mini G1a
    why: Ryzen AI Max+ PRO 395を積んだHPの小型ワークステーションで、日本HPの直販で買えます。ただ、128GB＋2TBの構成が2,854,500円（掲載時点）と、同じチップのほかの機種の4〜5倍の値段でした。
  - name: MSI EdgeXpert
    why: NVIDIAのGB10を積んだMSIの機種で、ビックカメラで1,108,900円（64GB＋2TB、掲載時点）で売っています。同じ値段の帯のほかの機種よりメモリが少なく、技適も確かめられませんでした。
  - name: Beelink GTR9 Pro
    why: Ryzen AI Max+ 395を積んだBeelinkの機種です。日本語のページはありますが、売っているのは海外の公式ストアからのドル建ての予約で、日本の法人・代理店・量販店での正規の販売が見つかりませんでした。
  - name: Dell Pro Precision with GB10
    why: NVIDIAのGB10を積んだDellの機種で、Dellの日本のサイトに載っていますが、掲載時点ではどの構成も品切れでした。
related:
  - gmktec-evo-x5-pro-192gb
  - onexplayer-super-x-pro
  - asus-ascent-qn10-snapdragon-x2-elite
  - gpd-win-max-3-indiegogo
---

自分のパソコンの中で、ChatGPTのような言語モデルを動かす。ネットに文章を送らずに済み、使った分だけお金がかかることもありません。こうした使い方は「ローカルLLM」と呼ばれ、OllamaやLM Studioといった無料のアプリで、誰でも始められるようになりました。

そこで問題になるのが、**メモリの大きさ**です。言語モデルの大きさはパラメータの数で表し、大きなモデルほど賢くなりやすい代わりに、たくさんのメモリを使います。ふつうのパソコンのグラフィックボードは、AIに使えるメモリが8〜24GBほどしかありません。

このページで選んだ7台は、どれも**CPUとグラフィックが同じ大きなメモリを分け合う**作りです。64GBから192GBのメモリの多くを、AIのモデルに回せます。メーカーはそれぞれ、どこまでの大きさが動くかを次のように言っています。

- **AMD:** Ryzen AI Max+ 395で128GBを積んだ機種なら、最大1,280億パラメータ
- **NVIDIA:** DGX Sparkの128GBで、推論は最大2,000億パラメータ
- **GMKtec:** EVO-X3（128GB）は2,350億パラメータ、EVO-X5 Pro（192GB）は3,200億パラメータに対応とうたう

同じチップと同じメモリでも、メーカーによって数字が違います。量子化（モデルを軽くする処理）の度合いなどの条件が、それぞれ違うためと考えられます。このページでは、AMDとNVIDIAの言い方を目安にしています。

並べ方は、AIに使えるメモリの小さい順です。

| AIに使えるメモリ | 値段の目安（掲載時点） | 機種 |
|---|---|---|
| 64GBまで | 約30万〜46万円 | Mac mini<br>A9 Mega（388）<br>EVO-X2（64GB）<br>MS-S1 MAX（64GB） |
| 128GB | 約57万〜69万円 | A9 Mega（395）<br>EVO-X2（128GB）<br>EVO-X3<br>MS-S1 MAX（128GB） |
| 128GB＋CUDA | 見積もりで決まる | DGX Spark |
| 192GB | 100万円以上 | MS-S1 MAX（495）<br>EVO-X5 Pro |

技適を一次の情報で確かめられた機種は「買える」「公式直販で買える」、確かめきれなかった機種や買いにくい機種は「条件つき」にしています。

## 選ぶ前に見たい2つのこと

**メモリは、あとから増やせません。** 7台とも、メモリは基板に付いたものです。動かしたいモデルの大きさを先に決めて、それに合う量を最初に選ぶ必要があります。迷ったら、1段上を選ぶほうが後悔しにくいです。

**OSが違います。** Mac miniはmacOS、DGX SparkはLinuxのDGX OS、そのほかの5台はWindowsで届きます。使いたいアプリが、そのOSで動くかを確かめてください。

価格と在庫は掲載時点のものです。どの公式ストアもセールで値段がよく変わるので、購入前に販売ページで確かめてください。
