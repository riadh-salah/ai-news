#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 333-10-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 333
FILE_STEM = f"{EDITION_NUM}-10-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Gemini Agent Minis Arabic · Shopify Agentic Storefronts Arabic · "
    "Stripe Agentic Commerce Suite Arabic · Adobe CX Enterprise Coworker Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Gemini Agent Minis Arabic الذي يحوّل Workspace إلى مكتبًا وكائليًا — "
    "هدفك لا أوامرك المتكررة، إلى Shopify Agentic Storefronts Arabic الذي يعرض "
    "متجرك داخل ChatGPT وPerplexity وCopilot بضغطة واحدة مع الحفاظ على هوية علامتك، "
    "ومن Stripe Agentic Commerce Suite Arabic الذي يفتح كل وكلاء الذكاء بدمج واحد "
    "ومدفوعات مشتركة آمنة، إلى Adobe CX Enterprise Coworker Arabic الذي يُحلّل الحملات "
    "والرحلات من داخل ChatGPT مع حوكمة للعلامة — أربع قصص مسائية في 10 ديسمبر "
    "2026 لمن يريد دخلًا من التجارة الوكائية والمساحات العاملة الذكية!"
)

HERO_SUB = (
    "مساء روّاد التجارة والتسويق: المشتري لم يعد يزور موقعك أولًا بل يسأل مساعدًا، "
    "والموظّف لم يعد ينسخ بين التبويبات بل يفوّض وكيلًا يعبر التطبيقات. أربع أخبار "
    "عالمية مع صندوق ذهبي لكل خبر — أسلوب يشدّك من السطر الأول وأفكار ربح يمكن "
    "تطبيقها قبل نهاية الأسبوع."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Google Gemini Agent Minis Arabic: مكتب وكائي داخل Workspace — وكلاء شخصية وفرق بحدود صلاحيات واضحة!",
        "lead": (
            "«نسخ لصق بين Gmail وSheets وSlides حتى منتصف الليل — والعرض ما زال غير جاهز». "
            "في 9 ديسمبر 2026، أعلنت <strong>Google</strong> عن عصر جديد: <strong>Google Gemini Agent Minis Arabic</strong> "
            "ضمن مساحة عمل وكائية في <strong>Google Workspace</strong>. بدل أن يقتصر الذكاء على فقرة "
            "داخل مستند واحد، تمنح <strong>وكيل Gemini</strong> هدفًا متعدد الخطوات فيُنشئ عروضًا "
            "ومقترحات وجداول تتبع عبر التطبيقات معًا. <strong>Minis</strong> وكلاء متخصصون: mini شخصي "
            "لمهمة دورية (نبرة العلامة، متابعة مشروع) بذاكرة مستمرة داخل حدودك الخاصة؛ وmini فريق "
            "بحساب Workspace مُوثّق (بريد على نطاق الشركة، تخزين، تقويم) تُشرِكونه كزميل جديد دون "
            "الوصول لبياناتك الشخصية. الإدارة الموحّدة تسمح لقسم تقنية المعلومات والأمن بضبط "
            "السياسات عبر المؤسسة، مع ربط أدوات المؤسسة عبر <strong>MCP</strong> مثل Jira وSalesforce "
            "وServiceNow دون مغادرة Workspace."
        ),
        "why": (
            "لماذا يهمّك: انتقال من «مساعد كتابة» إلى «تنفيذ نتائج»؛ فرصة لمكاتب تسويق وعمليات "
            "عربية تختصر أسابيع تحضير؛ نموذج صلاحيات يطمئن البنوك والحكومات؛ متاجر ووكالات "
            "تبيع «إعداد minis» لقطاعات محددة؛ يكمّل Studio الذي يبني الوكلاء بينما Gemini Agent "
            "يُشغّلها عبر التطبيقات."
        ),
        "caps": (
            "القدرات الأساسية: Gemini agent؛ minis شخصية وفريق؛ Gemini 4 Neon؛ تنفيذ متعدد التطبيقات؛ "
            "Gmail وChat للموافقات؛ Docs وSheets وSlides حية؛ Drive كذاكرة؛ MCP لأنظمة خارجية؛ "
            "وحدة إدارة موحّدة؛ حدود بيانات صارمة."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مكتب وكائي من أسبوع» — 3 minis (علامة، تقارير، متابعة مبيعات) "
            "+ سياسات موافقة + تدريب فرق بـ760–6080 دولار + 190–760 دولار/شهر للصيانة "
            "تخدم شركات 50–500 موظّف في التجزئة والخدمات."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Agent Minis Arabic؟",
        "money": [
            "<strong>تصميم 3 minis + سياسات + تدريب فرق:</strong> 8–22 يومًا — 760–6080 دولار/عميل.",
            "<strong>مراجعة صلاحيات وتحديث تعليمات minis شهريًا:</strong> — 190–760 دولار/عميل/شهر.",
            "<strong>قالب mini متابعة مبيعات B2B جاهز:</strong> — 58–232 دولار/قالب.",
            "<strong>ندوة «فوّض الهدف لا الخطوات» للمديرين:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Google", "Workspace", "Gemini", "Minis", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Shopify Agentic Storefronts Arabic: بِع داخل محادثات الذكاء — كتالوج واحد وقنوات متعددة دون فقدان العميل!",
        "lead": (
            "«الزوار يسألون ChatGPT عن منتجاتنا — ولا نظهر في الإجابة». في 10 ديسمبر 2025، "
            "أطلقت <strong>Shopify</strong> <strong>Shopify Agentic Storefronts Arabic</strong>: إعداد "
            "مرة واحدة في لوحة التحكم فيُوزَّع كتالوجك وأسعارك ومخزونك وسياساتك على منصات مثل "
            "<strong>ChatGPT</strong> و<strong>Perplexity</strong> و<strong>Microsoft Copilot</strong>. "
            "تُعرّف سمات المنتجات وحقولًا مخصّصة حتى تفهم الوكلاء عروضك بدقة؛ وتدير الأسئلة "
            "الشائعة ونبرة العلامة عبر تطبيق قاعدة المعرفة؛ وترى الطلبات في إدارتك مع إسناد "
            "القناة الذكية. تبقى أنت التاجر المسؤول والعلاقة مع العميل لك — اختَر الشراء داخل "
            "المحادثة أو عبر متجرك الإلكتروني. <strong>Shopify Catalog</strong> يهيكل بيانات ملايين "
            "المنتجات لتكون قابلة للفهم من الوكلاء مع تحديث الأسعار والمخزون في الوقت الفعلي."
        ),
        "why": (
            "لماذا يهمّك: قناة اكتشاف جديدة للتجار العرب على المنصة؛ لا حاجة لتكامل منفصل "
            "لكل وكيل؛ فرصة وكالات التجارة الإلكترونية لبيع «تهيئة Agentic»؛ يحمي الهوية "
            "والسياسات بدل الظهور العشوائي؛ يفتح باب خدمات تتبع الاتجاهات في أسئلة المشترين."
        ),
        "caps": (
            "القدرات الأساسية: Agentic Storefronts؛ تفعيل قنوات منفصلة؛ Catalog؛ معرفة العلامة؛ "
            "إسناد الطلبات؛ مخزون حي؛ checkout Shopify؛ ChatGPT وPerplexity وCopilot؛ مخطط منتجات؛ "
            "رؤى أسئلة العملاء."
        ),
        "creators": (
            "للمبدعين العرب: عرض «متجرك داخل المحادثة» — ضبط كتالوج + قاعدة معرفة + تفعيل قنوات "
            "+ تقرير أسبوعي بـ520–4160 دولار + 130–520 دولار/شهر للمراقبة "
            "يخدم ماركات D2C خليجية ومصرية على Shopify."
        ),
        "money_title": "💡 كيف تربح من Shopify Agentic Storefronts Arabic؟",
        "money": [
            "<strong>تهيئة كتالوج + معرفة + تفعيل قنوات ذكية:</strong> 5–14 يومًا — 520–4160 دولار/عميل.",
            "<strong>تقرير اتجاهات أسئلة العملاء وتحسين العروض شهريًا:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>حزمة 20 سؤالًا شائعًا بصوت العلامة للوكلاء:</strong> — 40–160 دولار/حزمة.",
            "<strong>دورة «التجارة داخل المحادثة للمبتدئين»:</strong> — 36–144 دولار/مقعد.",
        ],
        "tags": ["Shopify", "Commerce", "ChatGPT", "Catalog", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Stripe Agentic Commerce Suite Arabic: دمج واحد لكل الوكلاء — بروتوكول مفتوح ومدفوعات مشتركة آمنة!",
        "lead": (
            "«كل منصة ذكاء تطلب تكاملًا مختلفًا — والفريق منهك». في 11 ديسمبر 2025، قدّمت "
            "<strong>Stripe</strong> <strong>Stripe Agentic Commerce Suite Arabic</strong> بعد "
            "<strong>Agentic Commerce Protocol</strong> المفتوح: منصة منخفضة الكود تُمكّن العلامات "
            "من البيع عبر عدة وكلاء بدمج واحد. تشمل نقاط نهاية مستضافة، ورموز مدفوعات مشتركة "
            "تمرّر بيانات الدفع بأمان من الوكيل إلى التاجر دون تخزين حساس في المساعد، وضوابط "
            "احتيال مخصّصة لحركة الوكلاء. شركات مثل Coach وRevolve ومنصات مثل Squarespace وWix "
            "وEtsy وWooCommerce تشارك في الطليعة. الطلبات تصل عبر webhooks؛ النزاعات عبر واجهات "
            "موحّدة؛ ويمكن إبقاء الإنسان في الحلقة عند العمليات الحساسة."
        ),
        "why": (
            "لماذا يهمّك: يحلّ تشتت التكامل لمتاجر المنطقة؛ معيار مفتوح يقلّل الاعتماد على مورد؛ "
            "فرصة استشارات دفع وتجارة لوكالات تقنية؛ فينتك ومقاولو التجارة الإلكترونية يبيعون "
            "حزم «جاهز للوكلاء»؛ يكمّل Storefronts ببنية دفع احترافية."
        ),
        "caps": (
            "القدرات الأساسية: Agentic Commerce Suite؛ ACP؛ تكامل منخفض الكود؛ Shared Payment Tokens؛ "
            "احتيال الوكلاء؛ webhooks؛ منصات تجارة متعددة؛ human-in-the-loop؛ معالجة دفع Stripe."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مدفوعات جاهزة للوكلاء» — ربط ACS + اختبار شراء تجريبي + "
            "سياسة استرداد للقنوات الذكية بـ600–4800 دولار + 150–600 دولار/شهر للمراقبة "
            "تخدم متاجر عالمية ومطوري منصات في الخليج."
        ),
        "money_title": "💡 كيف تربح من Stripe Agentic Commerce Suite Arabic؟",
        "money": [
            "<strong>إعداد Suite + اختبار شراء عبر وكيل + توثيق:</strong> 6–16 يومًا — 600–4800 دولار/عميل.",
            "<strong>مراقبة معاملات وضبط قواعد الاحتيال شهريًا:</strong> — 150–600 دولار/عميل/شهر.",
            "<strong>دليل امتثال «البيع عبر وكيل ذكي» للمتاجر:</strong> — 50–200 دولار/دليل.",
            "<strong>ورشة تقنية للمطورين حول ACP:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Stripe", "ACP", "Payments", "Commerce", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Adobe CX Enterprise Coworker Arabic: تسويق وكائي داخل ChatGPT — أداء الحملات ورحلات العملاء بضوابط العلامة!",
        "lead": (
            "«تقارير الحملات في سبعة أدوات — ولا أحد يتفق على الرقم». في 9 ديسمبر 2026، "
            "وسّعت <strong>Adobe</strong> شراكتها مع <strong>OpenAI</strong> عبر "
            "<strong>Adobe CX Enterprise Coworker Arabic</strong>: نظام تسويق وكائي من طرف إلى "
            "طرف مع طبقة ذكاء وحوكمة تربط سلسلة المحتوى والتفاعل مع العملاء. كإضافة في "
            "<strong>ChatGPT</strong>، يحلّل أداء الحملات واتجاهات الجمهور وفرص تحسين الرحلات؛ "
            "يُفعّل الجمهور ويُنسّق الخطط اليومية. <strong>Adobe Brand Visibility</strong> يتصل "
            "بيانات ظهور العلامة في محادثات الذكاء عبر <strong>MCP</strong>؛ والشراكة تستكشف "
            "إعلانات ChatGPT للمعلنين المؤهلين. معاينات تكامل <strong>MCP</strong> محلية لـ "
            "<strong>Creative Cloud</strong> تسمح بوكلاء طرف ثالث يعدّلون ملفات المشروع على جهازك "
            "بإشرافك."
        ),
        "why": (
            "لماذا يهمّك: يجمع التحليل والتنفيذ في أداة يستخدمها الفريق فعلًا؛ مهم لعلامات "
            "عربية تتنافس على الظهور في محادثات الذكاء؛ فرصة استشارات CX ومحتوى؛ وكالات "
            "تبيع «رحلة موحّدة»؛ يكمّل أدوات التصميم بذكاء تشغيلي لا مجرد إنشاء صور."
        ),
        "caps": (
            "القدرات الأساسية: CX Enterprise؛ Coworker في ChatGPT؛ journey intelligence؛ "
            "Brand Visibility MCP؛ ChatGPT Ads؛ إضافة Adobe؛ تحرير تفاعلي؛ Creative Cloud MCP محلي؛ "
            "حوكمة العلامة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «تسويق مترابط» — ربط Coworker + تقرير ظهور العلامة + خطة محتوى "
            "ربع سنوية بـ840–6720 دولار + 210–840 دولار/شهر لتحديث الرحلات "
            "يخدم مجموعات retail وtelecom وفنادق في المنطقة."
        ),
        "money_title": "💡 كيف تربح من Adobe CX Enterprise Coworker Arabic؟",
        "money": [
            "<strong>ربط Coworker + تحليل ظهور + خطة محتوى:</strong> 10–24 يومًا — 840–6720 دولار/عميل.",
            "<strong>مراجعة رحلات وحملات وتحديث تقارير شهريًا:</strong> — 210–840 دولار/عميل/شهر.",
            "<strong>قالب رحلة عميل B2C بثلاث مراحل:</strong> — 62–248 دولار/قالب.",
            "<strong>جلسة «العلامة في عصر محادثات الذكاء»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["Adobe", "CX", "ChatGPT", "Marketing", "Arabic"],
    },
]


def article_html(a, idx):
    items = "\n".join(f"          <li>{m}</li>" for m in a["money"])
    tags = "\n".join(f'        <span class="tag">{t}</span>' for t in a["tags"])
    return f"""
    <article class="article" id="article-{idx}">
      <div class="article-number">{a["num"]}</div>
      <h2>{a["h2"]}</h2>
      <p class="article-lead">{a["lead"]}</p>
      <p>{a["why"]}</p>
      <p>{a["caps"]}</p>
      <p>{a["creators"]}</p>

      <div class="money-box">
        <h3>{a["money_title"]}</h3>
        <ul>
{items}
        </ul>
      </div>

      <div class="tags">
{tags}
      </div>
    </article>"""


def build_html():
    body = "".join(article_html(a, i) for i, a in enumerate(ARTICLES, 1))
    desc = (
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Google Gemini Agent Minis Arabic، "
        "Shopify Agentic Storefronts Arabic، Stripe Agentic Commerce Suite Arabic، "
        "Adobe CX Enterprise Coworker Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 10 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 10 ديسمبر 2026</span>
        <span>🌆 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
        <span>🔢 الإصدار {EDITION_NUM}</span>
      </div>
    </header>
{body}

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار {FILE_STEM}</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""


HTML = build_html()

INDEX_ENTRY = f"""      <li>
        <a href="{FILE_STEM}.html">
          📰 #{EDITION_NUM} — 10 ديسمبر 2026 — 4 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if FILE_STEM not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = f"news/{FILE_STEM}.html"
    encoded = FILE_STEM.replace(" ", "%20")
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/{encoded}.html) — أحدث إصدار #{EDITION_NUM} ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if FILE_STEM in line:
                print(f"README already points to latest: {README}")
                return
            lines[i] = new_line
            break
    else:
        raise SystemExit("ERROR: could not find README latest edition line")
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Written: {README}")


def validate_output():
    data = OUTPUT.read_bytes()
    if b"\x00" in data:
        raise SystemExit("ERROR: null bytes found in output")
    if data[:3] == b"\xef\xbb\xbf":
        raise SystemExit("ERROR: BOM found in output")
    text = OUTPUT.read_text(encoding="utf-8")
    if "article-4" not in text:
        raise SystemExit("ERROR: missing article-4")
    if text.count('class="article"') != 4:
        raise SystemExit(f"ERROR: expected 4 articles, found {text.count('class=\"article\"')}")
    if not text.startswith("<!DOCTYPE html>"):
        raise SystemExit("ERROR: invalid HTML start")
    if not text.rstrip().endswith("</html>"):
        raise SystemExit("ERROR: invalid HTML end")
    bad_patterns = [
        "dollar",
        "mlions",
        "millones",
        "bringing",
        "الLlatin",
        "أfكar",
        "dolgar",
        "البروtokol",
        "أktober",
        "disappoint",
        "Arabs:",
        "القدrات",
        "frighten",
        "simulates",
        "المشkلة",
        "mezclar",
        "prefe r",
        "الإصrador",
        "يبni",
        "عArabية",
        "أكtober",
        "ت TECH",
        "democratize",
    ]
    for pat in bad_patterns:
        if pat in text:
            raise SystemExit(f"ERROR: mixed-script typo found: {pat}")
    if re.search(r"[yY][\u064B-\u0652\u0670]", text):
        raise SystemExit("ERROR: Latin y with Arabic diacritic found")
    if "\u00fc" in text or "yü" in text:
        raise SystemExit("ERROR: Latin ü found — use Arabic يُ")
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        raise SystemExit("ERROR: file is not valid UTF-8")
    if data[1:2] == b"\x00":
        raise SystemExit("ERROR: possible UTF-16 encoding detected")
    print("Validation passed: UTF-8, no null bytes, 4 articles, valid HTML structure")


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(HTML)
    print(f"Written: {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size} bytes")
    validate_output()
    update_index()
    update_readme()


if __name__ == "__main__":
    main()