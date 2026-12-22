"""Generates audit.html (ads landing page) and its EN/AR strings.

Each text lives once here in three languages. French goes into the HTML,
English and Arabic are written to assets/js/i18n-audit.js.
Run: python3 src/audit.py [site-url]
"""
import html, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = sys.argv[1] if len(sys.argv) > 1 else "https://ziyadweb.github.io/sozala-website"

T = {
 "lp.meta": ("Audit publicitaire gratuit — Sozala Marketing", "Free ad account audit — Sozala Marketing", "تدقيق إعلاني مجاني — سوزالا ماركتينغ"),
 "lp.cta.short": ("Audit gratuit", "Free audit", "تدقيق مجاني"),
 "lp.eyebrow": ("Pour les marques e-commerce en Algérie", "For e-commerce brands in Algeria", "للعلامات التجارية الإلكترونية في الجزائر"),
 "lp.h1a": ("Plus de commandes.", "More orders.", "طلبيات أكثر."),
 "lp.h1b": ("Moins cher la commande.", "Lower cost per order.", "بتكلفة أقل."),
 "lp.lede": ("Nous avons généré plus de 17 500 commandes pour des marques algériennes, à 1,12 € la commande en moyenne. Recevez un audit gratuit de votre compte publicitaire avec les 3 actions qui feront baisser votre coût par commande.",
             "We've generated 17,500+ orders for Algerian brands at an average of €1.12 per order. Get a free audit of your ad account with the 3 actions that will lower your cost per order.",
             "حقّقنا أكثر من 17,500 طلبية لعلامات جزائرية بمتوسط 1.12 € للطلبية. احصل على تدقيق مجاني لحسابك الإعلاني مع 3 إجراءات تخفّض تكلفة طلبياتك."),
 "lp.cta": ("Recevoir mon audit gratuit", "Get my free audit", "احصل على تدقيقك المجاني"),
 "lp.micro": ("Gratuit · Réponse sur WhatsApp · Sans engagement", "Free · Reply on WhatsApp · No commitment", "مجاني · الرد عبر واتساب · دون التزام"),
 "lp.p1": ("commandes générées", "orders generated", "طلبية محقَّقة"),
 "lp.p2": ("coût moyen par commande", "average cost per order", "متوسط تكلفة الطلبية"),
 "lp.p3": ("commandes sur une seule campagne", "orders from a single campaign", "طلبية من حملة واحدة"),
 "lp.p4": ("impressions diffusées", "impressions delivered", "مرّة ظهور"),
 "lp.proofnote": ("Chiffres réels · Gestionnaire de publicités Meta · 2025–2026", "Real figures · Meta Ads Manager · 2025–2026", "أرقام حقيقية · مدير إعلانات ميتا · 2025–2026"),

 "lp.pb.label": ("Le problème", "The problem", "المشكلة"),
 "lp.pb.title": ("Pourquoi vos boosts ne rapportent pas.", "Why your boosts don't pay off.", "لماذا لا يحقّق الترويج أرباحًا."),
 "lp.pb.1.t": ("Vous payez des likes, pas des ventes.", "You pay for likes, not sales.", "تدفع مقابل الإعجابات لا المبيعات."),
 "lp.pb.1.d": ("Un boost demande à Meta de trouver des gens qui aiment. Une campagne de ventes lui demande de trouver des gens qui achètent. Ce ne sont pas les mêmes.",
               "A boost asks Meta to find people who like things. A sales campaign asks it to find people who buy. They are not the same people.",
               "الترويج يطلب من ميتا إيجاد من يُعجب. حملة المبيعات تطلب منه إيجاد من يشتري. وهما ليسا نفس الأشخاص."),
 "lp.pb.2.t": ("Meta optimise à l'aveugle.", "Meta is optimising blind.", "ميتا تعمل دون رؤية."),
 "lp.pb.2.d": ("Sans pixel et API Conversions bien installés, l'algorithme ne sait pas qui a commandé. Il ne peut donc pas en trouver d'autres.",
               "Without a properly installed pixel and Conversions API, the algorithm doesn't know who ordered, so it can't find more of them.",
               "دون بيكسل وواجهة تحويلات مثبّتة بشكل صحيح، لا تعرف الخوارزمية من اشترى، فلا تستطيع إيجاد المزيد منهم."),
 "lp.pb.3.t": ("Les ventes se perdent après le clic.", "Sales are lost after the click.", "المبيعات تضيع بعد النقرة."),
 "lp.pb.3.d": ("Page lente, formulaire trop long, pas de confirmation rapide : la commande ne part jamais, ou revient en retour.",
               "Slow page, long form, no quick confirmation: the order never happens, or it comes back as a return.",
               "صفحة بطيئة، نموذج طويل، تأكيد متأخر: الطلبية لا تتم، أو تعود مرتجعًا."),

 "lp.of.label": ("L'offre", "The offer", "العرض"),
 "lp.of.title": ("Votre audit gratuit, concrètement.", "Your free audit, in practice.", "تدقيقك المجاني، بشكل ملموس."),
 "lp.of.1.t": ("Diagnostic du compte", "Account diagnosis", "تشخيص الحساب"),
 "lp.of.1.d": ("Structure des campagnes, objectifs, ciblage, budget, pixel. On repère ce qui vous coûte de l'argent.",
               "Campaign structure, objectives, targeting, budget, pixel. We find what's costing you money.",
               "هيكلة الحملات، الأهداف، الاستهداف، الميزانية، البيكسل. نحدّد ما يكلّفك المال."),
 "lp.of.2.t": ("Analyse de vos créas", "Creative review", "تحليل إعلاناتك"),
 "lp.of.2.d": ("Quelles vidéos et visuels accrochent, lesquels coûtent trop cher, et quels angles tester ensuite.",
               "Which videos and visuals grab attention, which cost too much, and which angles to test next.",
               "أي الفيديوهات والتصاميم تجذب، وأيها مكلف، وأي الزوايا يجب اختبارها لاحقًا."),
 "lp.of.3.t": ("Plan d'action en 3 priorités", "3-priority action plan", "خطة عمل من 3 أولويات"),
 "lp.of.3.d": ("Trois actions concrètes, classées par impact sur votre coût par commande. Applicables par vous ou par nous.",
               "Three concrete actions, ranked by their impact on your cost per order. You can apply them yourself or with us.",
               "ثلاثة إجراءات ملموسة مرتّبة حسب أثرها على تكلفة الطلبية. تطبّقها بنفسك أو معنا."),
 "lp.of.keep": ("Le diagnostic est à vous, même si on ne travaille pas ensemble.", "The diagnosis is yours to keep, even if we don't work together.", "التشخيص لك، حتى لو لم نعمل معًا."),

 "lp.cs.label": ("Preuves", "Proof", "الإثبات"),
 "lp.cs.title": ("Ce que ça donne sur de vrais comptes.", "What it looks like on real accounts.", "النتائج على حسابات حقيقية."),
 "lp.cs.1": ("Complément minceur · COD", "Slimming supplement · COD", "مكمّل للتخسيس · دفع عند الاستلام"),
 "lp.cs.2": ("Complément minceur · 2ᵉ marque", "Slimming supplement · 2nd brand", "مكمّل للتخسيس · علامة ثانية"),
 "lp.cs.3": ("Cosmétique · COD", "Cosmetics · COD", "مستحضرات تجميل · دفع عند الاستلام"),
 "lp.orders": ("commandes", "orders", "طلبية"),
 "lp.at": ("à", "at", "بـ"),
 "lp.per": ("la commande", "per order", "للطلبية"),

 "lp.st.label": ("Comment ça marche", "How it works", "كيف يعمل"),
 "lp.st.title": ("Trois étapes. Aucune obligation.", "Three steps. No obligation.", "ثلاث خطوات. دون أي التزام."),
 "lp.st.1.t": ("Vous remplissez le formulaire", "You fill in the form", "تملأ النموذج"),
 "lp.st.1.d": ("Une minute. Votre marque, votre produit, votre budget actuel.", "One minute. Your brand, your product, your current budget.", "دقيقة واحدة. علامتك، منتجك، ميزانيتك الحالية."),
 "lp.st.2.t": ("On analyse votre compte", "We analyse your account", "نحلّل حسابك"),
 "lp.st.2.d": ("Avec un accès en lecture seule, ou à partir de captures d'écran si vous préférez.", "With read-only access, or from screenshots if you prefer.", "بصلاحية قراءة فقط، أو من خلال لقطات شاشة إن فضّلت."),
 "lp.st.3.t": ("On vous présente le plan", "We walk you through the plan", "نعرض عليك الخطة"),
 "lp.st.3.d": ("Sur WhatsApp ou en appel, sous 48 h. Vous décidez ensuite, sans pression.", "On WhatsApp or a call, within 48 hours. Then you decide, no pressure.", "عبر واتساب أو مكالمة خلال 48 ساعة. ثم تقرّر أنت، دون ضغط."),

 "lp.fit.label": ("Pour qui", "Who it's for", "لمن"),
 "lp.fit.yes": ("C'est pour vous si", "This is for you if", "هذا لك إذا"),
 "lp.fit.no": ("Ce n'est pas pour vous si", "This isn't for you if", "هذا ليس لك إذا"),
 "lp.fit.y1": ("Vous vendez en ligne, en COD ou en boutique.", "You sell online, COD or in store.", "تبيع عبر الإنترنت، بالدفع عند الاستلام أو في متجر."),
 "lp.fit.y2": ("Vous avez déjà un produit qui se vend.", "You already have a product that sells.", "لديك منتج يبيع فعلًا."),
 "lp.fit.y3": ("Vous investissez, ou voulez investir, au moins 50 000 DA par mois en publicité.", "You spend, or want to spend, at least 50,000 DA a month on ads.", "تستثمر أو تريد استثمار 50,000 دج شهريًا على الأقل في الإعلانات."),
 "lp.fit.y4": ("Vous voulez des chiffres, pas des impressions.", "You want numbers, not vanity metrics.", "تريد أرقامًا، لا مظاهر."),
 "lp.fit.n1": ("Vous cherchez des likes ou des abonnés.", "You want likes or followers.", "تبحث عن إعجابات أو متابعين."),
 "lp.fit.n2": ("Vous voulez des résultats sans tester.", "You want results without testing.", "تريد نتائج دون اختبار."),
 "lp.fit.n3": ("Vous n'avez pas encore de produit ni de budget publicitaire.", "You don't have a product or an ad budget yet.", "ليس لديك منتج ولا ميزانية إعلانية بعد."),

 "lp.form.label": ("Votre audit", "Your audit", "تدقيقك"),
 "lp.form.title": ("Demandez votre audit gratuit.", "Request your free audit.", "اطلب تدقيقك المجاني."),
 "lp.form.lede": ("On vous répond sur WhatsApp. Places limitées chaque semaine : on analyse chaque compte à la main.", "We reply on WhatsApp. Limited spots each week: every account is reviewed by hand.", "نرد عليك عبر واتساب. أماكن محدودة كل أسبوع: نحلّل كل حساب يدويًا."),
 "lp.f.name": ("Nom complet", "Full name", "الاسم الكامل"),
 "lp.f.brand": ("Marque / boutique", "Brand / store", "العلامة / المتجر"),
 "lp.f.phone": ("Numéro WhatsApp", "WhatsApp number", "رقم واتساب"),
 "lp.f.link": ("Lien Instagram ou site (optionnel)", "Instagram or website link (optional)", "رابط إنستغرام أو الموقع (اختياري)"),
 "lp.f.budget": ("Budget pub mensuel actuel", "Current monthly ad budget", "الميزانية الإعلانية الشهرية الحالية"),
 "lp.f.none": ("Aucun", "None", "لا شيء"),
 "lp.f.what": ("Que vendez-vous ?", "What do you sell?", "ماذا تبيع؟"),
 "lp.f.send": ("Recevoir mon audit gratuit", "Get my free audit", "احصل على تدقيقك المجاني"),
 "lp.f.note": ("Vos informations ne sont pas stockées sur ce site. Elles arrivent directement sur notre WhatsApp.", "Your details aren't stored on this site. They go straight to our WhatsApp.", "لا تُخزَّن بياناتك على هذا الموقع. تصل مباشرة إلى واتسابنا."),
 "lp.intro": ("Bonjour Sozala, je veux mon audit publicitaire gratuit :", "Hello Sozala, I'd like my free ad audit:", "مرحبًا سوزالا، أريد تدقيقي الإعلاني المجاني:"),

 "lp.faq.title": ("Vos questions.", "Your questions.", "أسئلتكم."),
 "lp.q1": ("C'est vraiment gratuit ?", "Is it really free?", "هل هو مجاني فعلًا؟"),
 "lp.a1": ("Oui. L'audit nous permet de voir si on peut vous aider, et à vous de juger notre travail avant de payer quoi que ce soit.", "Yes. The audit shows us whether we can help, and lets you judge our work before paying anything.", "نعم. التدقيق يُظهر لنا إن كنا نستطيع مساعدتك، ويتيح لك تقييم عملنا قبل دفع أي شيء."),
 "lp.q2": ("Dois-je vous donner accès à mon compte ?", "Do I have to give you access to my account?", "هل يجب أن أمنحكم صلاحية الوصول إلى حسابي؟"),
 "lp.a2": ("Un accès partenaire en lecture seule via le Business Manager suffit, et vous pouvez le retirer à tout moment. Sinon, des captures d'écran de vos résultats font l'affaire.", "Read-only partner access through Business Manager is enough, and you can remove it any time. Otherwise, screenshots of your results work too.", "تكفي صلاحية شريك للقراءة فقط عبر مدير الأعمال، ويمكنك سحبها في أي وقت. أو تكفي لقطات شاشة لنتائجك."),
 "lp.q3": ("Je n'ai jamais fait de publicité.", "I've never run ads.", "لم أقم بإعلانات من قبل."),
 "lp.a3": ("Pas de compte à auditer ? On analyse votre produit, votre offre et vos concurrents, et on vous propose un plan de lancement.", "No account to audit? We look at your product, your offer and your competitors, and propose a launch plan.", "لا يوجد حساب للتدقيق؟ نحلّل منتجك وعرضك ومنافسيك ونقترح خطة إطلاق."),
 "lp.q4": ("Combien coûte l'accompagnement ensuite ?", "How much does the service cost afterwards?", "كم تكلّف المرافقة بعد ذلك؟"),
 "lp.a4": ("Ça dépend du volume et des besoins. Vous recevez une proposition claire après l'audit, sans obligation de l'accepter.", "It depends on volume and needs. You get a clear proposal after the audit, with no obligation to accept it.", "يعتمد على الحجم والاحتياجات. تتلقى عرضًا واضحًا بعد التدقيق، دون التزام بقبوله."),

 "lp.end.title": ("Votre prochaine campagne peut coûter moins cher.", "Your next campaign can cost less.", "حملتك القادمة يمكن أن تكلّف أقل."),
 "lp.home": ("Voir le site complet", "See the full website", "زيارة الموقع الكامل"),
}

def h(k):  # French text, escaped
    return html.escape(T[k][0], quote=False)

def tag(el, k, cls=None, extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{el}{c} data-i18n="{k}"{extra}>{h(k)}</{el}>'

mark = open(os.path.join(ROOT, "assets/img/mark.svg")).read().replace("<svg ", '<svg class="mark" aria-hidden="true" focusable="false" ', 1)
csp = open(os.path.join(ROOT, "index.html")).read().split('<meta http-equiv="Content-Security-Policy" content="')[1].split('"')[0]
ARW = '<svg class="arw" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'

cases = [("lp.cs.1", "3 890", "0,71 €", "≈ 207 DA"), ("lp.cs.2", "2 112", "1,09 €", "≈ 315 DA"), ("lp.cs.3", "1 689", "1,00 €", "≈ 274 DA")]
cases_html = "".join(f'''
        <li class="lpcase reveal">
          {tag("p", k, "case__tag mono")}
          <p class="case__big mono">{n}</p>
          <p class="lpcase__line">{tag("span", "lp.orders")} {tag("span", "lp.at")} <b class="mono">{c}</b> {tag("span", "lp.per")} <small class="mono">{da}</small></p>
        </li>''' for k, n, c, da in cases)

def step(i):
    return f'''
        <li class="step reveal"><span class="step__n mono">0{i}</span>{tag("h3", f"lp.st.{i}.t", "step__t")}{tag("p", f"lp.st.{i}.d")}</li>'''

def offer(i):
    return f'''
        <li class="svc__row reveal"><span class="svc__n mono">0{i}</span>{tag("h3", f"lp.of.{i}.t", "svc__t")}{tag("p", f"lp.of.{i}.d", "svc__d")}</li>'''

def pb(i):
    return f'''
        <li class="pb reveal"><span class="step__n mono">0{i}</span>{tag("h3", f"lp.pb.{i}.t", "pb__t")}{tag("p", f"lp.pb.{i}.d")}</li>'''

def faq(i):
    return f'''
        <details>{tag("summary", f"lp.q{i}")}{tag("p", f"lp.a{i}")}</details>'''

page = f'''<!doctype html>
<html lang="fr" dir="ltr">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{h("lp.meta")}</title>
<meta name="description" content="{html.escape(T["lp.lede"][0])}">
<meta name="theme-color" content="#0A0A0A">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="canonical" href="{SITE}/audit.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sozala Marketing">
<meta property="og:title" content="{h("lp.meta")}">
<meta property="og:description" content="{html.escape(T["lp.lede"][0])}">
<meta property="og:url" content="{SITE}/audit.html">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/archivo-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/main.css">
<script src="assets/js/i18n.js" defer></script>
<script src="assets/js/i18n-audit.js" defer></script>
<script src="assets/js/main.js" defer></script>
</head>
<body class="lp">
<a class="skip" href="#main" data-i18n="skip">Aller au contenu</a>
<header class="hdr" id="top">
  <div class="hdr__in wrap">
    <a class="brand" href="./" aria-label="Sozala Marketing">{mark}<span class="brand__name">Sozala</span></a>
    <div class="lp__hdr">
      <div class="lang" role="group" aria-label="Langue / Language">
        <button type="button" data-lang="fr" aria-pressed="true">FR</button>
        <button type="button" data-lang="en" aria-pressed="false">EN</button>
        <button type="button" data-lang="ar" aria-pressed="false" lang="ar">ع</button>
      </div>
      <a class="btn btn--sm" href="#audit" data-i18n="lp.cta.short">{h("lp.cta.short")}</a>
    </div>
  </div>
</header>

<main id="main">
  <section class="hero lp-hero" id="accueil" aria-labelledby="lp-title">
    <div class="wrap hero__grid">
      <div class="hero__copy">
        <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{tag("span", "lp.eyebrow")}</p>
        <h1 id="lp-title" class="hero__title">
          <span class="line"><span data-i18n="lp.h1a">{h("lp.h1a")}</span></span>
          <span class="line line--dim"><span data-i18n="lp.h1b">{h("lp.h1b")}</span></span>
        </h1>
        {tag("p", "lp.lede", "hero__lede")}
        <div class="hero__ctas">
          <a class="btn" href="#audit"><span data-i18n="lp.cta">{h("lp.cta")}</span>{ARW}</a>
        </div>
        {tag("p", "lp.micro", "lp__micro")}
      </div>
      <aside class="proof" aria-label="Résultats">
        <div class="proof__row"><span class="proof__v mono" data-count="17541" data-plus="1">0</span>{tag("span", "lp.p1", "proof__l")}</div>
        <div class="proof__row"><span class="proof__v mono"><span data-count="1.12" data-fmt="eur">0</span><small>≈ 324 DA</small></span>{tag("span", "lp.p2", "proof__l")}</div>
        <div class="proof__row"><span class="proof__v mono" data-count="3890">0</span>{tag("span", "lp.p3", "proof__l")}</div>
        <div class="proof__row"><span class="proof__v mono" data-count="23.4" data-fmt="m">0</span>{tag("span", "lp.p4", "proof__l")}</div>
        {tag("p", "lp.proofnote", "proof__note")}
      </aside>
    </div>
  </section>

  <section class="light lp-sec" aria-labelledby="pb-title">
    <div class="wrap">
      <div class="sec-head"><p class="sec-label"><span class="mono">(01)</span> {tag("span", "lp.pb.label")}</p>{tag("h2", "lp.pb.title", "h2", ' id="pb-title"')}</div>
      <ol class="pbs">{pb(1)}{pb(2)}{pb(3)}
      </ol>
    </div>
  </section>

  <section class="lp-sec" aria-labelledby="of-title">
    <div class="wrap">
      <div class="sec-head"><p class="sec-label"><span class="mono">(02)</span> {tag("span", "lp.of.label")}</p>{tag("h2", "lp.of.title", "h2", ' id="of-title"')}</div>
      <ol class="svc lp-offer">{offer(1)}{offer(2)}{offer(3)}
      </ol>
      {tag("p", "lp.of.keep", "lp__keep")}
    </div>
  </section>

  <section class="lp-sec lp-cases" aria-labelledby="cs-title">
    <div class="wrap">
      <div class="sec-head"><p class="sec-label"><span class="mono">(03)</span> {tag("span", "lp.cs.label")}</p>{tag("h2", "lp.cs.title", "h2", ' id="cs-title"')}</div>
      <ol class="lpcases">{cases_html}
      </ol>
      <p class="results__note" data-i18n="lp.proofnote">{h("lp.proofnote")}</p>
    </div>
  </section>

  <section class="light lp-sec" aria-labelledby="st-title">
    <div class="wrap">
      <div class="sec-head"><p class="sec-label"><span class="mono">(04)</span> {tag("span", "lp.st.label")}</p>{tag("h2", "lp.st.title", "h2", ' id="st-title"')}</div>
      <ol class="steps steps--3">{step(1)}{step(2)}{step(3)}
      </ol>
    </div>
  </section>

  <section class="lp-sec" aria-labelledby="fit-title">
    <div class="wrap">
      <div class="sec-head"><p class="sec-label"><span class="mono">(05)</span> <span id="fit-title" data-i18n="lp.fit.label">{h("lp.fit.label")}</span></p></div>
      <div class="fit">
        <div class="fit__col reveal">{tag("h3", "lp.fit.yes", "fit__t")}<ul class="fit__list fit__list--yes">{"".join(tag("li", f"lp.fit.y{i}") for i in range(1,5))}</ul></div>
        <div class="fit__col reveal">{tag("h3", "lp.fit.no", "fit__t fit__t--no")}<ul class="fit__list fit__list--no">{"".join(tag("li", f"lp.fit.n{i}") for i in range(1,4))}</ul></div>
      </div>
    </div>
  </section>

  <section class="contact lp-sec" id="audit" aria-labelledby="form-title">
    <div class="wrap contact__grid">
      <div class="contact__intro">
        <p class="sec-label"><span class="mono">(06)</span> {tag("span", "lp.form.label")}</p>
        {tag("h2", "lp.form.title", "contact__title", ' id="form-title"')}
        {tag("p", "lp.form.lede", "contact__lede")}
      </div>
      <form class="form" id="lead-form" novalidate autocomplete="on" data-intro="lp.intro">
        <div class="hp" aria-hidden="true"><label for="f-website">Website</label><input id="f-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
        <div class="field"><label for="f-name" data-i18n="lp.f.name">{h("lp.f.name")}</label><input id="f-name" name="name" type="text" required maxlength="80" autocomplete="name"></div>
        <div class="field"><label for="f-brand" data-i18n="lp.f.brand">{h("lp.f.brand")}</label><input id="f-brand" name="brand" type="text" required maxlength="80" autocomplete="organization"></div>
        <div class="field"><label for="f-phone" data-i18n="lp.f.phone">{h("lp.f.phone")}</label><input id="f-phone" name="phone" type="tel" required maxlength="20" inputmode="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-link" data-i18n="lp.f.link">{h("lp.f.link")}</label><input id="f-link" name="link" type="text" maxlength="120" inputmode="url" autocomplete="url"></div>
        <fieldset class="field field--full">
          <legend data-i18n="lp.f.budget">{h("lp.f.budget")}</legend>
          <div class="chips">
            <label><input type="radio" name="budget" value="Aucun"><span data-i18n="lp.f.none">{h("lp.f.none")}</span></label>
            <label><input type="radio" name="budget" value="&lt; 50 000 DA"><span>&lt; 50k DA</span></label>
            <label><input type="radio" name="budget" value="50 000 – 150 000 DA"><span>50k – 150k</span></label>
            <label><input type="radio" name="budget" value="150 000 – 500 000 DA"><span>150k – 500k</span></label>
            <label><input type="radio" name="budget" value="&gt; 500 000 DA"><span>500k+ DA</span></label>
          </div>
        </fieldset>
        <div class="field field--full"><label for="f-msg" data-i18n="lp.f.what">{h("lp.f.what")}</label><textarea id="f-msg" name="message" rows="3" required maxlength="800"></textarea></div>
        <div class="form__foot field--full">
          <button class="btn" type="submit"><span data-i18n="lp.f.send">{h("lp.f.send")}</span>{ARW}</button>
          {tag("p", "lp.f.note", "form__note")}
        </div>
        <p class="form__status field--full" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>

  <section class="faq lp-sec" aria-labelledby="lpfaq-title">
    <div class="wrap faq__grid">
      <div><p class="sec-label"><span class="mono">(07)</span> <span>FAQ</span></p>{tag("h2", "lp.faq.title", "h2", ' id="lpfaq-title"')}</div>
      <div class="faq__list">{faq(1)}{faq(2)}{faq(3)}{faq(4)}
      </div>
    </div>
  </section>

  <section class="lp-end light" aria-labelledby="end-title">
    <div class="wrap">
      {tag("h2", "lp.end.title", "manifesto__text", ' id="end-title"')}
      <div class="hero__ctas"><a class="btn" href="#audit"><span data-i18n="lp.cta">{h("lp.cta")}</span>{ARW}</a></div>
    </div>
  </section>
</main>

<footer class="ftr ftr--lp">
  <div class="wrap">
    <div class="ftr__bottom">
      <span>© <span class="js-year">2026</span> Sozala Marketing</span>
      <a href="./" data-i18n="lp.home">{h("lp.home")}</a>
      <a href="confidentialite.html" data-i18n="footer.privacy">Confidentialité</a>
    </div>
  </div>
</footer>
</body>
</html>
'''
open(os.path.join(ROOT, "audit.html"), "w").write(page)

# EN/AR dictionaries merged into the main ones at load time
en = {k: v[1] for k, v in T.items()}; ar = {k: v[2] for k, v in T.items()}
en["meta.title"] = T["lp.meta"][1]; ar["meta.title"] = T["lp.meta"][2]
fr = {"meta.title": T["lp.meta"][0], "lp.intro": T["lp.intro"][0]}
js = """/* Generated by src/audit.py — strings for audit.html. Edit there, not here. */
(function () {
  "use strict";
  var base = window.SOZALA_I18N || { fr: {}, en: {}, ar: {} };
  var add = %s;
  window.SOZALA_I18N = Object.freeze({
    fr: Object.assign({}, base.fr, add.fr),
    en: Object.assign({}, base.en, add.en),
    ar: Object.assign({}, base.ar, add.ar)
  });
})();
""" % json.dumps({"fr": fr, "en": en, "ar": ar}, ensure_ascii=False, indent=1)
open(os.path.join(ROOT, "assets/js/i18n-audit.js"), "w").write(js)
print("ok", len(page))
