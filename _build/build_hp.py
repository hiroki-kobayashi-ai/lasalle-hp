# -*- coding: utf-8 -*-
"""ラサール＆パートナーズ株式会社 会社ホームページ（lasalle2023.com の作り直し）
2026-11-30 小林さん依頼：今のHPをそっくり作り直し、書類は最新（保険LPの記載に準じる）、電話は050、FAX削除、
工藤副社長の資金繰り・融資相談の枠を新設。まず hoken.lasalle2023.com/hp/ で確認用に公開し、OK後に lasalle2023.com へ切替。
画像は今のHP（WordPress）のものを .github/workflows/fetch-hp-assets.yml が hp/img/ に取り込む。
"""
import os, re, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.makedirs(ROOT, exist_ok=True)
TEL = "050-3696-4531"
TELH = "tel:05036964531"
MAIL = "info@lasalle2023.com"
LINE = "https://lin.ee/5gJWVqG"
HOKEN = "https://hoken.lasalle2023.com/ninchisho/?src=lsp_hp#soudan"
CYBER = "https://hoken.lasalle2023.com/cyber/?src=lsp_hp"
KJ = "https://kobayashijuku.co.jp/?src=lsp_hp"
GA = "G-ERPXVZ39RD"
COLS = []
I = "img/"

def ga():
    return f'''<script>(function(){{var q=new URLSearchParams(location.search),n=q.get("nostat");try{{if(n==="1")localStorage.setItem("lp_nostat","1");if(n==="0")localStorage.removeItem("lp_nostat");if(localStorage.getItem("lp_nostat")==="1")return;}}catch(e){{}}
var s=document.createElement("script");s.async=1;s.src="https://www.googletagmanager.com/gtag/js?id={GA}";document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments)}};gtag("js",new Date());gtag("config","{GA}",{{page_group:"lasalle_hp",src:q.get("src")||undefined}});}})();</script>'''

def page(fn, title, desc, body, robots="index,follow"):
    h = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="{robots}"><link rel="canonical" href="https://lasalle2023.com/{"" if fn=="index.html" else fn}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:image" content="{I}MV.png">
<link rel="icon" href="{I}logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600&family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=4">{ga()}
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"ラサール＆パートナーズ株式会社","url":"https://lasalle2023.com/","telephone":"{TEL}","email":"{MAIL}","address":{{"@type":"PostalAddress","postalCode":"062-0932","addressRegion":"北海道","addressLocality":"札幌市豊平区","streetAddress":"平岸2条5丁目2番19号"}}}}</script>
</head><body>
<header class="hd"><a class="logo" href="index.html"><img src="{I}logo-header.png" alt="La Salle &amp; Partners　ラサール＆パートナーズ株式会社"></a>
<input type="checkbox" id="mn"><label for="mn" class="mnb" aria-label="メニュー"><i></i></label>
<nav class="nv"><a href="index.html#work">業務</a><a href="index.html#finance">資金繰り・融資</a><a href="index.html#insurance">保険</a><a href="index.html#case-ai">AI導入</a><a href="column/index.html">コラム</a><a href="index.html#case">ケース</a><a href="index.html#company">会社概要</a><a href="policy.html">勧誘方針等</a><a href="https://kobayashijuku.co.jp/tools/?src=lsp_hp" target="_blank" rel="noopener">無料ツール集</a></nav>
<a class="tl" href="{TELH}" data-ev="tel">TEL:{TEL}</a><a class="ct" href="contact.html">CONTACT</a></header>
<main>{body}</main>
<footer class="ft"><div class="w">
<div class="fl"><img src="{I}logo-footer.png" alt="" onerror="this.style.display='none'"><b>ラサール＆パートナーズ株式会社</b>〒062-0932<br>北海道札幌市豊平区平岸2条5丁目2番19号<br>TEL：<a href="{TELH}">{TEL}</a><br>MAIL：<a href="mailto:{MAIL}">{MAIL}</a></div>
<div class="fn"><a href="index.html#work">業務について</a><a href="index.html#finance">資金繰り・融資相談</a><a href="index.html#insurance">保険のご相談</a><a href="index.html#case">ケーススタディ</a><a href="index.html#company">会社概要</a><a href="contact.html">お問い合わせ</a></div>
<div class="fn"><a href="policy.html">勧誘方針・お客さま本位の業務運営</a><a href="policy.html#privacy">個人情報の取り扱い</a><a href="policy.html#companies">取扱保険会社</a><a href="policy.pdf" target="_blank" rel="noopener">勧誘方針等（PDF）</a><a href="{KJ}" target="_blank" rel="noopener">グループ会社：有限会社小林塾</a><a href="https://kobayashijuku.co.jp/tools/?src=lsp_hp" target="_blank" rel="noopener">無料ツール集（小林塾）</a></div>
</div><p class="cp">©La Salle ＆ Partners All Rights Reserved.</p></footer>
<a class="fx" href="{LINE}" target="_blank" rel="noopener" data-ev="line">LINEで相談</a>
<script>document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest("[data-ev]");if(a&&window.gtag)gtag("event",a.getAttribute("data-ev"),{{transport_type:"beacon",page:"lasalle_hp"}});}},true);
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}})}},{{rootMargin:"0px 0px -8% 0px"}});document.querySelectorAll(".rv").forEach(function(e){{io.observe(e)}});</script>
</body></html>'''
    _publish_page(os.path.join(ROOT, fn), h)

def ttl(en, ja, light=False):
    return f'<div class="tt{" lt" if light else ""} rv"><h2>{en}</h2><p>{ja}</p></div>'

WORK = [
 ("1", "top-work-photo.png", "財務・経理コンサルティング", "財務面では、業務プロセスの改善、資金調達、投資戦略の策定、M＆Aに関する助言などが中心です。会計面では、会計業務フローの見直しによる最適化支援や、法規制の変化に対応するためのサポートなどを行います。", ""),
 ("2", "top-work-photo2.png", "事業承継コンサルティング", "事業承継は、現在運営している事業を他者に引き継ぐ過程を指します。専門的な視点から、事業の承継が円滑に進むように、手続きに関するあらゆるアドバイスとサポートを提供します。相続対策・不動産の活用（宅地建物取引士が対応）もご相談いただけます。", ""),
 ("3", "top-work-photo3.png", "営業コンサルティング", "営業戦略の策定、営業プロセスやノウハウの可視化・標準化、研修プログラムの提供、人脈の紹介、リードの獲得、資料作成など、広範で包括的な営業に関連する支援を行います。", ""),
 ("4", "top-work-photo4.png", "WEB制作（求人・集客支援）", "ホームページ・LP・求人ページ・動画の制作は、グループ会社の有限会社小林塾がお引き受けしています。デザインだけでなく、集客・採用につながる仕組みづくりまでご相談ください。", f'<a class="lk" href="{KJ}" target="_blank" rel="noopener">有限会社小林塾のサイトへ</a>'),
 ("6", "gallery2.jpg", "中小企業へのAI導入支援", "ChatGPT・Claudeなどの生成AIを、見積・メール・議事録・SNS投稿・営業リスト・経理の下ごしらえといった日々の仕事に組み込む支援は、グループ会社の有限会社小林塾がお引き受けします（社長向けの実務講座「AI社長塾」もあります）。財務や営業のご相談と合わせて、当社が窓口になってご紹介します。", f'<a class="lk" href="#case-ai">ケーススタディを見る</a>　<a class="lk" href="{KJ}" target="_blank" rel="noopener">有限会社小林塾のサイトへ</a>'),
 ("5", "top-work-photo5.png", "保険代理店", "時代の変化に伴い、企業、経営者、従業員を脅かすリスクが日々変化しています。現在ご加入の保険で企業に致命傷を与えうるリスクを回避できるのか、企業経営者ならではの目線で企業保険、経営者保険などをご提案させていただきます。個人の保険のご相談も承ります。", '<a class="lk" href="policy.html">勧誘方針・個人情報に関して</a>'),
]

def build_index():
    WK = sorted(WORK, key=lambda x: {"1":1,"2":2,"3":3,"6":4,"4":5,"5":6}[x[0]])
    WK = [(str(i+1),)+tuple(w[1:]) for i, w in enumerate(WK)]
    work = "".join(f'''<article class="wk rv"><div class="ph"><img loading="lazy" src="{I}{img}" alt=""><span class="no">0{n}</span></div><div class="tx"><h3>{t}</h3><p>{d}</p>{x}</div></article>''' for n, img, t, d, x in WK)
    case = [
     ("case-cf", "case_1.jpg", "資金繰り・融資", "銀行に相談する前に、資金繰り表を1枚つくる",
      "<p>「来月の支払いが厳しいので、銀行に相談したい」。このときに金融機関が最初に見たいのは、決算書よりも<b>この先数か月のお金の出入り</b>です。</p><p>当社では、まず直近の決算書と借入れの一覧をお預かりし、月ごとの入金・支払い・返済を並べた資金繰り表を一緒に作ります。足りなくなる月と金額が見えると、「いつ・いくら・何に使うお金を借りたいのか」を銀行に説明できるようになります。あわせて「融資3点セット（実態BS・資金繰表・銀行別借入残高表）」をそろえておくと、継続的な取引の信用づくりにもつながります。</p>"),
     ("case-bank", "case2.jpg", "資金繰り・融資", "創業・事業拡大の融資は、どこに相談するか",
      "<p>メガバンク・地方銀行・信用金庫・日本政策金融公庫は、得意な融資の規模や地域、創業期への姿勢がそれぞれ違います。事業の規模に合わない金融機関に申し込むと、手続きが長引いたり、希望額に届かなかったりします。</p><p>創業期であれば、日本政策金融公庫の「新規開業・スタートアップ支援資金」（融資限度額7,200万円、うち運転資金4,800万円）のような制度もあります。ただし限度額まで誰でも借りられるわけではなく、事業計画や自己資金に応じた「借入れできる枠」の中で申し込むことが大切です。元・信用金庫支店長の目線で、どこに・いくら相談するのがよいかを一緒に整理します。</p><p class=\"nt\">※制度の内容は2026年11月に確認したものです。最新の内容は<a href=\"https://www.jfc.go.jp/\" target=\"_blank\" rel=\"noopener\">日本政策金融公庫</a>でご確認ください。融資の可否・条件は各金融機関が判断します。</p>"),
     ("case-hosho", "case3.jpg", "財務", "経営者保証を外すために、今からできること",
      "<p>会社の借入れに社長個人が保証人になっていると、事業承継や新しい挑戦の足かせになることがあります。「経営者保証に関するガイドライン」では、保証に頼らない融資の目安として、<b>法人と経営者個人の資産・お金の区分</b>、<b>財務基盤の強化</b>、<b>金融機関への適時・適切な情報開示</b>が挙げられています。</p><p>当社では、役員との貸し借りの整理や試算表の定期提出など、金融機関から見て「保証がなくても貸せる会社」に近づくための準備を、決算書を見ながら一緒に進めます。</p>"),
     ("case-ai", "gallery2.jpg", "AI導入支援", "社員を増やす前に、AIに任せられる仕事を探す",
      "<p>「人が足りない」と感じたとき、すぐに採用する前に、毎日くり返している仕事の中にAIに任せられるものがないかを見直します。たとえば、見積書やメールの下書き、会議メモのまとめ、SNSの投稿文、営業先リストの整理、経理の仕訳の下ごしらえなどです。</p><p>当グループ自身も少人数で、AIを使って動画・ホームページ・営業・経理を回しています。導入では「お客さまの個人情報はAIに入れない」といった社内ルールづくりから始め、効果が出た仕事から順に広げます。AI導入のお手伝いは、グループ会社の有限会社小林塾がお引き受けします（社長向けの実務講座「AI社長塾」もあります）。</p>"),
    ]
    cases = "".join(f'<article class="cs rv" id="{cid}"><img loading="lazy" src="{I}{im}" alt=""><span class="ctg">{tg}</span><h3>{t}</h3>{b}</article>' for cid, im, tg, t, b in case)
    gal = "".join(f'<img loading="lazy" src="{I}{g}" alt="">' for g in ["gallery1.jpg", "gallery.jpg", "gallery2.jpg", "gallery3.jpg"])
    body = f'''
<section class="mv" style="background-image:url({I}MV.png)"><div class="mvi"><img class="mk" src="{I}logo.png" alt=""><h1 class="vh">ラサール＆パートナーズ株式会社｜全国の経営者へ。会社のお金と保険、AI導入、どれも相談できます。</h1>
<p class="mvh">全国の経営者へ。<br>会社のお金と保険、AI導入、どれも相談できます。</p><p class="mvs">銀行に相談する前の資金繰り整理から、休業・賠償・情報漏えいへの備え、AIで仕事を軽くするところまで。今、気になっていることからお選びください。</p><div class="mvb"><a class="ent" href="{CYBER}" target="_blank" rel="noopener" data-ev="mv_houjin"><small>休業・賠償・情報漏えい</small>法人・お店の保険</a><a class="ent" href="#finance" data-ev="mv_finance"><small>銀行に相談する前の整理</small>資金繰り・銀行融資</a><a class="ent" href="{HOKEN}" target="_blank" rel="noopener" data-ev="mv_kojin"><small>医療・がん・認知症・車・家</small>個人・ご家族の保険</a><a class="ent" href="#case-ai" data-ev="mv_ai"><small>人を増やす前に、AIに任せる</small>AI導入のご相談</a></div><p class="mvn">ご相談は無料です。LINE・お電話・メールでどうぞ。</p></div></section>

<section class="sec gy" id="work"><div class="w">{ttl("WORK","業務について")}<div class="wks">{work}</div></div></section>

<section class="sec fin" id="finance"><div class="w">{ttl("FINANCE","資金繰り・融資のご相談")}
<div class="fbox rv"><div class="fl1"><span class="bd">元・信用金庫支店長が対応</span><h3>「銀行に、何をどう出せばいいか」から<br>一緒に整えます。</h3>
<p>融資の申し込み、借り換え、資金繰りの立て直し。銀行で融資の現場に立ってきた当社副社長が、金融機関から見た「貸せる会社・貸しにくい会社」の目線で、決算書と資金繰りを一緒に確認します。</p>
<ul class="ck"><li>決算書・試算表を見ながら、いまの資金繰りの状態を確認</li><li>融資3点セット（実態BS・資金繰表・銀行別借入残高表）づくりのお手伝い</li><li>メガバンク・地方銀行・信用金庫・日本政策金融公庫、どこに相談するのがよいかの整理</li><li>決算報告の準備と、金融機関との付き合い方のアドバイス</li><li>経営者保証の取り外しや、財務体質の改善のご相談</li></ul>
<p class="nt">※融資の可否・条件は各金融機関が判断します。当社は申し込みの準備と考え方の整理をお手伝いします。料金はご相談内容をうかがってからご案内します。</p>
<div class="bts"><a class="bt" href="contact.html?type=finance">資金繰り・融資の相談をする</a><a class="bt ln" href="{LINE}" target="_blank" rel="noopener" data-ev="line_finance">LINEで相談</a></div></div>
<div class="fl2"><div class="fm1"><b>初回のご相談で一緒に確認するもの</b><ul><li>直近2〜3期の決算書（個人事業主は確定申告書）</li><li>今の借入れの一覧（どこから・いくら・毎月の返済）</li><li>この先の売上・支払いの見通し</li></ul><p>手元にそろっていなくても大丈夫です。お話を聞きながら、何を用意すればよいかから整理します。</p></div><div class="pf"><span>担当</span><b>取締役副社長　工藤 克俊</b><p>元・信用金庫支店長</p><p class="s">金融機関での融資・取引先支援の経験を生かし、中小企業・個人事業主の資金繰りと金融機関との関係づくりをサポートします。</p></div></div></div>
</div></section>

<section class="sec" id="insurance"><div class="w">{ttl("INSURANCE","保険のご相談")}
<p class="ld rv">複数の保険会社を取り扱う乗合代理店です。個人の保険から、個人事業主・法人のリスク対策まで、ご相談は無料です。</p>
<div class="ins">
<a class="ic rv" href="{HOKEN}" target="_blank" rel="noopener" data-ev="to_hoken"><span>個人のお客さま</span><b>あらゆる保険の相談</b><p>医療・がん・認知症・介護・死亡保障・車・家。今の保険の見直しや、保険証券のチェックも。</p><i>相談ページを見る →</i></a>
<a class="ic rv" href="{CYBER}" target="_blank" rel="noopener" data-ev="to_cyber"><span>個人事業主・法人のお客さま</span><b>事業のリスク対策</b><p>サイバー・情報漏えい対策、賠償、休業、役員・従業員の保障など、事業を守る備え。</p><i>相談ページを見る →</i></a>
</div><p class="pl rv"><a href="policy.html">勧誘方針・お客さま本位の業務運営・取扱保険会社はこちら</a></p></div></section>

<section class="sec cse" id="case"><div class="w">{ttl("CASE","ケーススタディ｜よくあるご相談と考え方", True)}<div class="css">{cases}</div></div></section>

<section class="msg" style="background-image:url({I}message-bg-img.jpg)"><div class="w"><div class="mb rv"><h2><span>MESSAGE</span>専門知識と革新的なアプローチでビジネスをサポート</h2>
<p>私たちは、お客様の成功を共に築くため、確かな専門知識と革新的なアプローチでビジネスをサポートします。</p>
<p>お客様の成長と繁栄を支えるために、財務・資金繰り、事業承継、営業、AI導入、保険の分野で包括的なコンサルティングとサービスをご提供します。WEB制作はグループ会社の有限会社小林塾と連携してお引き受けします。</p>
<p>当社はクライアントのニーズを理解し、柔軟で効果的なソリューションを提供します。業界の最新動向を把握し、お客様のビジネスに合わせた戦略的なサポートをして、お客様の成功のパートナーとして、信頼性と専門性を追求し続けます。</p></div></div></section>

<section class="sec bl" id="gallery"><div class="w">{ttl("GALLERY","働く自分をイメージ", True)}</div><div class="gl rv">{gal}</div></section>

<section class="sec" id="column"><div class="w">{ttl("COLUMN","コラム｜会社のお金と保険")}<h3 class="chd rv">副社長コラム<small>資金繰り・銀行融資・補助金・業務改善｜元・信用金庫支店長 工藤 克俊</small></h3>{col_cards(COLS[:3])}<h3 class="chd rv">社長の保険コラム「プロは保険のここを見る」<small>代表取締役 小林 弘毅（FP）</small></h3>{ins_cards(load_ins()[:3])}<p class="pl rv"><a href="column/index.html">コラム一覧を見る →</a></p></div></section>

<section class="sec gy" id="company"><div class="w">{ttl("COMPANY","会社概要")}
<table class="co rv">
<tr><th>会社名</th><td>ラサール＆パートナーズ株式会社</td></tr>
<tr><th>代表取締役</th><td>小林 弘毅</td></tr>
<tr><th>取締役副社長</th><td>工藤 克俊（元・信用金庫支店長）</td></tr>
<tr><th>所在地</th><td>〒062-0932 北海道札幌市豊平区平岸2条5丁目2番19号</td></tr>
<tr><th>TEL</th><td><a href="{TELH}">{TEL}</a>（平日10時〜16時。土日・祝日を除く）</td></tr>
<tr><th>MAIL</th><td><a href="mailto:{MAIL}">{MAIL}</a></td></tr>
<tr><th>業務内容</th><td>財務・経理コンサルティング（資金調達支援、資金繰り・融資相談、経営者保証の取り外し、財務体質改善、記帳代行）<br>事業承継コンサルティング（M&amp;A、相続対策、不動産活用）<br>営業コンサルティング（営業力アップ、業務改善）<br>中小企業へのAI導入支援（グループ会社 有限会社小林塾がお引き受け）<br>保険代理店（生命保険・損害保険）<br>WEB制作（求人・集客支援）：グループ会社 有限会社小林塾と連携</td></tr>
<tr><th>取扱保険会社</th><td>生命保険：エヌエヌ生命保険／オリックス生命保険／アクサ生命保険／マニュライフ生命保険／第一ネオ生命／メットライフ生命保険／日本生命保険／はなさく生命保険<br>損害保険：損害保険ジャパン／あいおいニッセイ同和損害保険<br><a href="policy.html#companies">比較推奨販売の方針はこちら</a></td></tr>
<tr><th>設立</th><td>2023年12月</td></tr>
<tr><th>法人番号</th><td>1430001090582</td></tr>
<tr><th>グループ会社</th><td><a href="{KJ}" target="_blank" rel="noopener">有限会社小林塾</a>（AI動画・ホームページ制作・営業支援）</td></tr>
</table><div class="cta rv"><a class="bt" href="contact.html">お問い合わせはこちら</a></div></div></section>
'''
    page("index.html", "ラサール＆パートナーズ株式会社｜札幌の資金繰り・融資相談、事業承継、保険代理店", "札幌市豊平区のラサール＆パートナーズ株式会社。元信用金庫支店長による資金繰り・融資相談、財務・事業承継・営業コンサルティング、中小企業へのAI導入支援、保険代理店（生命保険・損害保険）。", body)

POL = None
def policy_html():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ninchisho", "index.html"), encoding="utf-8").read()
    return src

def build_policy():
    body = f'''
<section class="sub"><div class="w"><p class="en">POLICY</p><h1>勧誘方針・お客さま本位の業務運営・個人情報の取り扱い</h1></div></section>
<section class="sec doc"><div class="w">
<p class="dl"><a class="bt" href="policy.pdf" target="_blank" rel="noopener">このページの内容をPDFで見る</a></p>
<h2 id="kanyu">勧誘方針</h2>
<ol>
<li><b>コンプライアンスの徹底</b><br>法令等を遵守するとともに、社会一般の倫理・常識に従って勧誘・販売を行います。コンプライアンスの徹底のための態勢の維持・強化に努め、適切な勧誘・販売を行うための研修等を実施し、お客さまから信頼される人材の育成に努めます。</li>
<li><b>お客さまの情報の保護</b><br>お客さまの情報については、当社のプライバシーポリシーに則り、適正に取得し、厳重に管理します。</li>
<li><b>お客さま本位の勧誘・販売</b><br>お客さまのご意向、生命保険に関する知識、ご加入の状況、資産・収入等の状況に十分に配慮して勧誘・販売を行います。外貨建ての保険等、市場リスクを有する商品は、投資経験や知識、受け入れられるリスクの程度にも配慮し、十分にご説明します。未成年のお客さまを被保険者とする場合は、ご契約内容が適正か特に慎重に確認します。ご高齢のお客さまには、より丁寧に勧誘・販売を行います。お客さまにご迷惑をおかけする時間帯や場所、方法で勧誘・販売を行いません。</li>
<li><b>重要事項についての説明</b><br>商品の仕組みや特徴等、ご判断に影響を与える重要事項を、正しくご理解いただけるようにご説明します。正しく告知いただけなかった場合には保険金・給付金等をお受け取りいただけない場合があることを十分にご説明します。説明には「契約概要」「注意喚起情報」等、法令・取扱保険会社および当社の規程に則った募集文書を使用します。</li>
<li><b>誤解の防止</b><br>お客さまに誤解を与えないように、生命保険とその他の商品を明確に区別して取り扱います。</li>
<li><b>アフターフォロー</b><br>ご契約後もご安心いただくため、適切なアフターフォローに努めます。</li>
<li><b>相談窓口</b><br>ご意見・ご要望がございましたら、当社担当者または下記の窓口までご連絡ください。</li>
<li><b>インターネット上の募集について</b><br>インターネット上の非対面による募集については、インターネット申込のシステム提供がある保険会社の商品をご案内しております。該当の保険会社は第一ネオ生命保険会社です。</li>
</ol>

<h2 id="fd">お客さま本位の業務運営に関する宣言</h2>
<p>当社は、金融庁「顧客本位の業務運営に関する原則」を採択し、お客さまの「最善の利益」を提供するべく、以下のとおり取り組むことを宣言します。</p>
<ol>
<li><b>お客さま本位の業務運営を社内外に周知し、着実に実行するための取組み</b><br>お客さまの信頼を得るための営業活動・保全活動を行います。</li>
<li><b>お客さまに最適な商品・サービスをご提供するための取組み</b><br>お客さまの環境や属性を踏まえてニーズを注意深くヒアリングし、意向把握シートを用いて合致した商品をご提案します。パンフレットなどを用いて分かりやすい説明に努め、情報提供を行います。<br>適合性の原則に沿った高齢のお客さま、特定保険契約販売への対応（リスクの適切な説明）については、各保険会社の基準に従い、ご家族同席のうえで面談・ご提案を進めます。</li>
<li><b>お客さまへのアフターフォローを適切に行うための取組み</b><br>保険金・給付金の早急な支払いのため、保全手続きのweb給付請求の推進に努めます。<br>年に一度、お客さまへの訪問・コール等を行い、ご契約内容についてのご案内を行い、定期的にお客さまフォローを行います。</li>
<li><b>お客さまから寄せられた声を業務運営に生かすための取組み</b><br>苦情については保険会社へ即日報告・指示を受けつつ、対応は速やかに行います。苦情管理表にて対応進捗管理を行い、お客さまからご納得をいただけるよう優先してフォローを行います。<br>代理店内で速やかに再発防止策を検討し、保険会社へ報告を行います。</li>
<li><b>お客さま本位を推進するための社員教育、業績評価に関する取組み</b><br>高度なサービスを提供できる専門的な知識習得のための教育・研修、資格取得に努めます。</li>
</ol>
<h3>お客さま本位の業務運営のための成果指標（KPI）</h3>
<ul><li>早期脱落・失効契約：お客さまへの定期フォローを推進し、早期脱落・失効を防ぐ（目標 1.0%）</li><li>37か月継続率：お客さまサービスに努め、末永く生命保険を継続いただく（目標 95%）</li></ul>
<p class="r">2024年2月　ラサール＆パートナーズ株式会社</p>

<h2 id="companies">取扱保険会社・比較推奨販売の方針</h2>
<p>当社は複数の保険会社を取り扱う乗合代理店です。</p>
<table class="co"><tr><th>生命保険</th><td>エヌエヌ生命保険／オリックス生命保険／アクサ生命保険／マニュライフ生命保険／第一ネオ生命／メットライフ生命保険／日本生命保険／はなさく生命保険</td></tr><tr><th>損害保険</th><td>損害保険ジャパン／あいおいニッセイ同和損害保険</td></tr></table>
<p>取扱保険会社の商品でも、お取り扱いできない場合があります。</p>
<h3>保険商品のご案内にあたって（比較推奨販売の方針）</h3>
<p>当社は、保障分野ごとに、推奨する保険会社を定めています。推奨保険会社以外の商品をご希望の場合は、担当者または下記までお問い合わせください。</p>
<table class="co">
<tr><th>生命保険・法人第一分野</th><td>エヌエヌ生命保険／オリックス生命保険／メットライフ生命保険／日本生命保険</td></tr>
<tr><th>生命保険・法人第三分野</th><td>オリックス生命保険／メットライフ生命保険</td></tr>
<tr><th>生命保険・個人第一分野</th><td>アクサ生命保険／オリックス生命保険／マニュライフ生命保険／メットライフ生命保険／日本生命保険／はなさく生命保険</td></tr>
<tr><th>生命保険・個人第三分野</th><td>オリックス生命保険／第一ネオ生命／メットライフ生命保険／日本生命保険／はなさく生命保険</td></tr>
<tr><th>損害保険</th><td>損害保険ジャパン／あいおいニッセイ同和損害保険</td></tr></table>
<p class="s">第一分野：死亡保険など　第三分野：医療保険・がん保険など</p>
<p><b>推奨理由</b>　保険料水準・商品特性・お客さまサポート体制の充実等を鑑み、上記の推奨保険会社を分野ごとに選定しています。</p>
<h3>インターネット上の募集について</h3>
<p>インターネット上の非対面による募集については、インターネット申込のシステム提供がある保険会社の商品をご案内しております。該当の保険会社と商品は以下となります。</p>
<p>【生命保険】第一ネオ生命保険会社<br>＜取扱商品＞（1）ネオdeいりょう（2）ネオdeいりょう健康プロモート（3）ネオdeからだエール（4）認知症保険toスマイル（5）ネオdeがんちりょう（6）ネオde定期（7）ネオde３疾病サポート</p>
<h3>募集人の権限について</h3>
<p><b>生命保険</b>　当社および当社の募集人は、お客さまと引受保険会社の保険契約締結の媒介を行います。告知受領権および保険契約締結の代理権はありません。</p>
<p><b>損害保険</b>　当社は引受保険会社との委託契約に基づき、保険契約の締結、保険料の領収、保険料領収証の交付、契約の管理業務等の代理業務を行っております。当社とご締結いただいて有効に成立したご契約は、引受保険会社と直接契約されたものとなります。</p>

<h2 id="privacy">個人情報の取り扱い（プライバシーポリシー）</h2>
<p>当社は、個人情報の保護に関する法律その他の関連法令・ガイドライン等を遵守して、個人情報を適正に取り扱い、安全管理について適切な措置を講じます。</p>
<h3>取得と利用目的</h3><p>業務上必要な範囲で、適法で公正な手段により個人情報を取得し、保険会社から委託を受けた保険募集業務（各種商品やサービスの案内・提供・維持管理と、これに付随する業務）および当社の各コンサルティング業務の遂行に必要な範囲で利用します。各保険会社の利用目的は、それぞれのホームページに記載されています。</p>
<h3>取得する情報</h3><p>氏名・生年月日・住所・性別・電話番号・職業・健康状態等を、ご記入いただいた書面のほか、電話・メール・LINE等の通信手段を通じて取得します。健康状態などの配慮が必要な情報は、保険募集業務に必要な範囲に限って取り扱います。</p>
<h3>安全管理</h3><p>個人データの漏えい・滅失・毀損を防ぐため、取扱規程や実施体制を整え、十分なセキュリティ対策を講じます。</p>
<h3>第三者への提供</h3><p>法令に基づく場合など法令で認められた場合を除き、ご本人の同意なく第三者に個人データを提供しません。</p>
<h3>取り扱いの委託</h3><p>個人情報の取り扱いを外部に委託する場合は、委託先の管理体制を確認し、適切に監督します。</p>
<h3>保存期間</h3><p>利用目的の達成に必要な期間、または法令で定められた期間保存し、不要になった情報は速やかに削除します。</p>
<h3>アクセス解析について</h3><p>当サイトでは、サービス向上のため Google アナリティクスを利用しています。Cookie を使って匿名のアクセス情報を集めており、個人を特定する情報は含まれません。Cookie はお使いのブラウザの設定で無効にできます。</p>
<h3>開示・訂正・利用停止等のご請求、お問い合わせ</h3><p>ご本人であることを確認したうえで対応します。下記の窓口までご連絡ください。<br>ラサール＆パートナーズ株式会社　代表取締役 小林弘毅<br>北海道札幌市豊平区平岸2条5丁目2番19号</p>

<h2 id="antisocial">反社会的勢力に対する基本方針</h2>
<p>当社は、反社会的勢力とは一切の関係を持たず、不当な要求には毅然として対応し、これを拒絶します。必要に応じて警察や弁護士等の外部専門機関と連携し、組織として対応します。</p>

<h2 id="madoguchi">ご意見・ご相談・苦情の窓口</h2>
<p><b>当社の窓口</b><br>ラサール＆パートナーズ株式会社<br>電話 {TEL}（平日10時〜16時。土日・祝日を除く）<br>メール {MAIL}<br>LINEでも受け付けています。<br>ご契約内容や保険金・給付金のお支払いについては、ご契約の保険会社の窓口にもご相談いただけます。</p>
<p><b>保険業界の相談窓口（指定紛争解決機関）</b><br>保険会社との間で問題が解決しない場合は、次の窓口をご利用いただけます。<br>生命保険：一般社団法人 生命保険協会「生命保険相談所」　電話 03-3286-2648（月曜日〜金曜日 9時〜17時、祝日・年末年始を除く）<br>損害保険：一般社団法人 日本損害保険協会「そんぽADRセンター」　電話 03-4332-5241（月曜日〜金曜日 9時15分〜17時、祝日・休日・年末年始を除く）</p>
</div></section>'''
    page("policy.html", "勧誘方針・お客さま本位の業務運営・個人情報の取り扱い｜ラサール＆パートナーズ株式会社", "ラサール＆パートナーズ株式会社の勧誘方針、お客さま本位の業務運営に関する宣言、取扱保険会社・比較推奨販売の方針、プライバシーポリシー、苦情窓口。", body)

def build_contact():
    body = f'''
<section class="sub"><div class="w"><p class="en">CONTACT</p><h1>お問い合わせ</h1><p>ご相談は無料です。いちばん気軽なLINE、またはお電話・メールでどうぞ。</p></div></section>
<section class="sec"><div class="w"><div class="cts">
<div class="cc ln rv"><h3>LINE</h3><p>友だち追加して、ひとことメッセージを送ってください。保険・資金繰り、どちらのご相談も受け付けています。</p><a class="bt ln" href="{LINE}" target="_blank" rel="noopener" data-ev="line">LINEで相談する</a></div>
<div class="cc rv"><h3>お電話</h3><p>平日10時〜16時（土日・祝日を除く）。出られないときは折り返しご連絡します。</p><a class="big" href="{TELH}" data-ev="tel">{TEL}</a></div>
<div class="cc rv"><h3>メール</h3><p>下のフォームに入力すると、メールソフトが開いて内容が入った状態になります。</p><a class="big s" href="mailto:{MAIL}">{MAIL}</a></div>
</div>
<form class="fm rv" id="fm"><h3>メールでのお問い合わせ</h3>
<label>お名前（必須）<input name="nm" required></label>
<label>会社名・屋号<input name="co"></label>
<label>ご希望の返信方法（必須）<select name="via" required><option>メール</option><option>電話</option></select></label>
<label>電話番号（電話をご希望の方）<input name="tel" type="tel"></label>
<label>お問い合わせ項目（必須）<select name="type" required><option value="">選択してください</option><option value="finance">資金繰り・融資関係</option><option>財務・経理関係</option><option>事業承継関係</option><option>営業関係</option><option value="ins_p">保険関係（個人）</option><option value="ins_b">保険関係（個人事業主・法人）</option><option>WEB制作関係</option><option>その他</option></select></label>
<label>お問い合わせ内容（必須）<textarea name="msg" rows="6" required></textarea></label>
<p class="s">2営業日以内にお返事します（お急ぎの方はLINE・お電話で）。送信の前に<a href="policy.html#privacy">個人情報の取り扱い</a>をご確認ください。</p>
<button class="bt" type="submit">メールソフトを開いて送る</button></form>
</div></section>
<script>(function(){{var f=document.getElementById("fm"),q=new URLSearchParams(location.search).get("type");if(q){{var s=f.type;for(var i=0;i<s.options.length;i++)if(s.options[i].value===q)s.selectedIndex=i;}}
f.addEventListener("submit",function(e){{e.preventDefault();var t=f.type.options[f.type.selectedIndex].text;var b="お名前："+f.nm.value+"\\n会社名・屋号："+f.co.value+"\\nご希望の返信方法："+f.via.value+"\\n電話番号："+f.tel.value+"\\nお問い合わせ項目："+t+"\\n\\n"+f.msg.value;try{{if(window.gtag)gtag("event","mail_form",{{type:t}});}}catch(_){{}}location.href="mailto:{MAIL}?subject="+encodeURIComponent("【HPお問い合わせ】"+t)+"&body="+encodeURIComponent(b);}});}})();</script>'''
    page("contact.html", "お問い合わせ｜ラサール＆パートナーズ株式会社", "ラサール＆パートナーズ株式会社へのお問い合わせ。LINE・電話 050-3696-4531・メール。", body)

import glob
COLDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "columns")
COLUMN_BY = "文：取締役副社長 工藤 克俊（元・信用金庫支店長）"

def md2html(t):
    out, ul = [], False
    for line in t.strip().split("\n"):
        l = line.rstrip()
        if l.startswith("- "):
            if not ul: out.append("<ul>"); ul = True
            out.append("<li>" + html.escape(l[2:]) + "</li>"); continue
        if ul: out.append("</ul>"); ul = False
        if not l: continue
        if l.startswith("## "): out.append("<h2>" + html.escape(l[3:]) + "</h2>")
        else: out.append("<p>" + html.escape(l) + "</p>")
    if ul: out.append("</ul>")
    return "\n".join(out)

def load_cols():
    cols = []
    for f in sorted(glob.glob(os.path.join(COLDIR, "*.md")), reverse=True):
        raw = open(f, encoding="utf-8").read()
        _, fm, body = raw.split("---", 2)
        meta = dict(l.split(": ", 1) for l in fm.strip().split("\n") if ": " in l)
        meta["slug"] = os.path.basename(f)[:-3]; meta["body"] = body
        cols.append(meta)
    return cols

import json
def load_ins():
    try:
        return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ins_columns.json"), encoding="utf-8"))
    except Exception:
        return []

def ins_cards(items):
    return '<div class="cls">' + "".join(f'<a class="cl ins rv" href="{html.escape(c["url"])}" target="_blank" rel="noopener"><span class="ctg">{html.escape(c["tag"])}</span><b>{html.escape(c["title"])}</b><time>{c["date"].replace("-", ".")}</time><small>文責：FP 小林 弘毅</small></a>' for c in items) + '</div>'

def col_cards(cols, pre=""):
    return '<div class="cls">' + "".join(f'<a class="cl rv" href="{pre}column/{c["slug"]}.html"><span class="ctg">{html.escape(c["tag"])}</span><b>{html.escape(c["title"])}</b><time>{c["date"].replace("-", ".")}</time></a>' for c in cols) + '</div>'

def build_columns():
    cols = load_cols()
    os.makedirs(os.path.join(ROOT, "column"), exist_ok=True)
    for c in cols:
        body = f'''<section class="sub"><div class="w"><p class="en">COLUMN</p><p class="bc"><a href="../index.html">トップ</a> ／ <a href="index.html">副社長コラム</a></p><h1>{html.escape(c["title"])}</h1><p class="meta"><time>{c["date"].replace("-", ".")}</time>　{html.escape(c["tag"])}　{COLUMN_BY}</p></div></section>
<section class="sec doc art"><div class="w">{md2html(c["body"])}
<div class="cbox"><b>資金繰り・融資のご相談</b><p>元・信用金庫支店長の副社長が、決算書と資金繰りを一緒に確認します。最初のご相談は無料です。</p><a class="bt" href="../contact.html?type=finance">資金繰り・融資の相談をする</a><a class="bt ln" href="{LINE}" target="_blank" rel="noopener" data-ev="line_column">LINEで相談</a></div>
<h2>ほかのコラム</h2>{col_cards([x for x in cols if x["slug"]!=c["slug"]][:4], "../")}</div></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{c["title"]}","datePublished":"{c["date"]}","author":{{"@type":"Person","name":"工藤 克俊"}},"publisher":{{"@type":"Organization","name":"ラサール＆パートナーズ株式会社"}}}}</script>'''
        page_sub(f"column/{c['slug']}.html", f"{c['title']}｜副社長コラム｜ラサール＆パートナーズ株式会社", c["desc"], body)
    idx = f'''<section class="sub"><div class="w"><p class="en">COLUMN</p><h1>コラム｜会社のお金と保険</h1><p>元・信用金庫支店長の副社長が書く「資金繰り・融資・業務改善」のコラムと、代表（FP）が書く「保険の仕組み」のコラムです。</p></div></section>
<section class="sec"><div class="w"><h2 class="chd">副社長コラム<small>資金繰り・銀行融資・補助金・業務改善｜取締役副社長 工藤 克俊（元・信用金庫支店長）</small></h2>{col_cards(cols, "../")}
<h2 class="chd" id="hoken">社長の保険コラム「プロは保険のここを見る」<small>保険の仕組みと落とし穴｜代表取締役 小林 弘毅（FP）</small></h2>{ins_cards(load_ins())}<p class="pl"><a href="https://hoken.lasalle2023.com/column/?src=lsp_hp" target="_blank" rel="noopener">保険コラムの一覧を見る →</a></p></div></section>'''
    page_sub("column/index.html", "コラム｜資金繰り・銀行融資・保険｜ラサール＆パートナーズ株式会社", "元・信用金庫支店長の副社長による資金繰り・融資・業務改善のコラムと、代表（FP）による保険の仕組みのコラム。", idx)
    return cols

def page_sub(fn, title, desc, body):
    page(fn, title, desc, body)
    pth = os.path.join(ROOT, fn)
    h = open(pth, encoding="utf-8").read()
    h = re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|\.\./|data:)([^"]+)"', lambda m: f'{m.group(1)}="../{m.group(2)}"', h)
    h = h.replace('url(img/', 'url(../img/')
    _publish_page(pth, h)

# 2026-12-04 配信停止の確認ページ（メール・フォームの短いリンクの行き先）。上＝無料ツール集（小林塾）、下＝配信停止。小林塾HPの stop/ と同じ形
STOP_HTML = '<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="robots" content="noindex,nofollow"><title>配信停止の確認｜ラサール＆パートナーズ株式会社</title>\n<style>body{margin:0;font-family:"Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif;background:#F6F4EF;color:#121C30;line-height:1.8}\n.b{max-width:460px;margin:48px auto;padding:0 18px}.c{background:#fff;border:1px solid #E4E6EB;border-radius:16px;padding:28px 24px}\n.co{font-size:13px;color:#6B7485;margin:0}h1{font-size:20px;margin:4px 0 6px}.k{font-size:14px;color:#6B7485;margin:0 0 22px;word-break:break-all}\n.o{display:block;text-decoration:none;border-radius:12px;padding:16px 18px;margin-bottom:12px;color:inherit;border:1.5px solid #E4E6EB;background:#fff;width:100%;box-sizing:border-box;text-align:left;font:inherit;cursor:pointer}\n.o b{display:block;font-size:16px}.o span{font-size:13px;color:#6B7485}.o1{border-color:#D2582E;background:#FDF3EC}.o1 b{color:#D2582E}\n.n{font-size:12px;color:#6B7485;margin:14px 0 0}.e{display:none;color:#A32D2D;font-size:14px}</style></head><body>\n<div class="b"><div class="c"><p class="co">ラサール＆パートナーズ株式会社</p><h1>どちらにしますか？</h1><p class="k" id="k"></p>\n<a class="o o1" href="https://kobayashijuku.co.jp/tools/?src=stop_ls"><b>① 無料のツール集を見る</b><span>集客・経理・申告・給与・補助金・保険・相続など約30本。見本画面をご覧いただけます</span></a>\n<button class="o" id="stop" type="button"><b>② 今後のご案内を停止する</b><span>押すと配信停止の受付が完了します</span></button>\n<p class="e" id="e">リンクが正しくありません。お手数ですが、このメールに「配信停止」とご返信ください。</p>\n<p class="n">配信停止は②を1回押すだけで完了します。</p></div></div>\n<script>(function(){var q=new URLSearchParams(location.search),k=q.get("k")||"",s=q.get("s")||"";\nif(!k||!/^[0-9a-f]{10}$/.test(s)){document.getElementById("e").style.display="block";document.getElementById("stop").style.display="none";return;}\ndocument.getElementById("k").textContent="対象："+k;\ndocument.getElementById("stop").onclick=function(){location.href="https://script.google.com/macros/s/AKfycbzv9s1SZk8yDh6ub-DyRQD8i3nqAfpp2yr6ncIVzJKxEb3aEyWbxVALZEN5mT9CF15eTA/exec?n=ls&k="+encodeURIComponent(k).replace(/%40/g,"@")+"&s="+s;};})();</script>\n</body></html>'

def build_seo(cols):
    urls = ["", "policy.html", "contact.html", "column/index.html", "hojin/"] + [f"column/{c['slug']}.html" for c in cols]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://lasalle2023.com/{u}</loc></url>" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write("User-agent: *\nAllow: /\nSitemap: https://lasalle2023.com/sitemap.xml\n")
    os.makedirs(os.path.join(ROOT, "stop"), exist_ok=True)
    open(os.path.join(ROOT, "stop", "index.html"), "w", encoding="utf-8").write(STOP_HTML)
    os.makedirs(os.path.join(ROOT, "contact"), exist_ok=True)
    open(os.path.join(ROOT, "contact", "index.html"), "w", encoding="utf-8").write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="https://lasalle2023.com/contact.html"><script>location.replace("../contact.html"+location.search)</script><meta http-equiv="refresh" content="0;url=../contact.html"><a href="../contact.html">お問い合わせページへ</a>')

# Preserve the published design while continuing to refresh the original feeds.
def _publish_page(path, new_html):
    from pathlib import Path
    import re
    path = Path(path)
    if not path.is_file():
        path.write_text(new_html, encoding="utf-8")
        return
    live = path.read_text(encoding="utf-8")
    if 'name="site-edition"' not in live:
        path.write_text(new_html, encoding="utf-8")
        return
    # Only tag the parts that are updated from news and column data.
    def blocks(s, tag, cls):
        for m in re.finditer('<'+tag+r'\s+class="'+cls+r'"[^>]*>', s):
            level = 1
            for x in re.finditer(r'</?'+tag+r'(?:\s[^>]*)?>', s[m.end():]):
                level += (-1 if x[0][1]=='/' else 1)
                if not level:
                    yield m.end(),m.end()+x.start()
                    break
    for tag, cls in [('div','cols'), ('div','cls'), ('ul','news'), ('div','taglist'), ('div','ig-grid')]:
        for (a,b),(c,d) in reversed(list(zip(blocks(live,tag,cls),blocks(new_html,tag,cls)))):
            part = new_html[c:d]
            if not part.strip():continue
            # Only replace the auto-generated region on an actual feed change.
            def key(s):
                return (re.findall(r'(?:href|src|data-tag)="([^"]*)"',s),re.sub(r'\s+','',''.join(re.split(r'<[^>]*>',s))))
            if cls == 'cols':
                links = lambda body: re.findall(r'<a\b[^>]*?href="([^"]+)"',body)
                if links(live[a:b])==links(part): continue
                approved = {links(card)[0]:card for card in re.findall(r'<a\b[^>]*>.*?</a>',live[a:b],re.S) if links(card)}
                part = re.sub(r'<a\b[^>]*>.*?</a>',lambda m:approved.get((links(m[0])or[''])[0],m[0]),part,flags=re.S)
            if key(live[a:b]) != key(part):
                live = live[:a]+part+live[b:]
    if live != path.read_text(encoding="utf-8"):
        path.write_text(live, encoding="utf-8")

if __name__ == "__main__":
    cols = build_columns(); COLS[:] = cols; build_index(); build_policy(); build_contact(); build_seo(cols)
    print("ok")
