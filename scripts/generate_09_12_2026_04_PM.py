#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 330-09-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 330
FILE_STEM = f"{EDITION_NUM}-09-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Anthropic Accenture Business Group Arabic · Google Cloud Managed MCP Arabic · "
    "LangSmith Agent Builder Arabic · Snowflake Claude Partnership Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Anthropic Accenture Business Group Arabic الذي يُدرّب ثلاثين ألف مستشار على Claude "
    "ويحوّل «تجربة الذكاء» إلى إنتاج في قطاعات منظّمة، إلى Google Cloud Managed MCP Arabic "
    "الذي يفتح نقاط نهاية جاهزة لـ Maps وBigQuery وGCE وGKE دون تثبيت خوادم محلية هشّة، "
    "ومن LangSmith Agent Builder Arabic الذي يجعل بناء الوكلاء ونسخها عبر مساحة العمل أمرًا "
    "للمبيعات والموارد البشرية لا للمبرمجين وحدهم، إلى Snowflake Claude Partnership Arabic "
    "واتفاق مئتي مليون دولار يُشغّل وكلاء التحليل فوق بيانات محكومة — أربع قصص مسائية "
    "في 9 ديسمبر 2026 لمن يريد دخلًا من الشراكات المؤسسية والبنية التحتية للوكلاء لا من العناوين فقط!"
)

HERO_SUB = (
    "مساء الخبر والفرص: Accenture تبيع «مسارًا من التجربة إلى الإنتاج» لمديري المعلومات، "
    "وGoogle تُزيل عبء إدارة خوادم MCP، وLangChain تفتح Agent Builder للجميع مع أدوات MCP "
    "قابلة للمشاركة، وSnowflake تجمع Claude مع حوكمة البيانات لأسواق مالية وصحة وحياة. "
    "أربع أخبار عالمية مع صندوق ذهبي لكل خبر — نثر عربي جذّاب وأفكار ربح قابلة للتنفيذ قبل المساء."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Anthropic Accenture Business Group Arabic: ثلاثون ألف خبير Claude — من التجربة إلى الإنتاج بلا خوف!",
        "lead": (
            "«لدينا عشرون مشروع ذكاء اصطناعي عالقًا في مرحلة التجربة». في 9 ديسمبر 2025، أعلنت "
            "<strong>Anthropic</strong> و<strong>Accenture</strong> عن <strong>Anthropic Accenture Business Group "
            "Arabic</strong>: ممارسة مخصّصة تجعل Claude أحد شركاء Accenture الاستراتيجيين المختارين. "
            "سيُدرَّب نحو 30,000 محترف على Claude، بما في ذلك مهندسو النشر المباشر الذين يُدمجون النماذج "
            "داخل بيئة العميل. تصبح Accenture من أكبر مستخدمي Claude على مستوى المؤسسات، مع تركيز على "
            "<strong>Claude Code</strong> الذي يحتل أكثر من نصف سوق البرمجة بالذكاء الاصطناعي. يُطلَق "
            "عرض مشترك لمديري المعلومات لقياس العائد وإعادة تصميم سير عمل التطوير، وحلول أولية للقطاعات "
            "المنظّمة: خدمات مالية، علوم حياة، صحة، وقطاع عام — حيث الأمان والحوكمة ليست خيارًا بل شرطًا."
        ),
        "why": (
            "لماذا يهمّك: جاهزية تنفيذ فورية بدل بناء فريق من الصفر؛ مسار واضح من pilot إلى production؛ "
            "Claude Code في مركز دورة حياة البرمجيات؛ خبرة Accenture في الصناعات المنظّمة؛ "
            "حصة Anthropic في السوق المؤسسي تنمو بسرعة — فرصة للمستشارين العرب أن يصبحوا جسرًا محليًا."
        ),
        "caps": (
            "القدرات الأساسية: Accenture Anthropic Business Group؛ تدريب 30K؛ Claude Code؛ "
            "مهندسو نشر مباشر؛ عروض CIO؛ قطاعات منظّمة؛ حوكمة؛ شراكة ثلاث سنوات؛ "
            "إعادة تصميم فرق التطوير."
        ),
        "creators": (
            "للمبدعين العرب: باقة «ترجمة شراكة Accenture لسوقك» — ورشة تقييم نضج + خارطة طريق 90 يومًا "
            "+ حزمة عروض لمديري المعلومات بـ920–7360 دولار للمؤسسة + 230–920 دولار/شهر لمرافقة التنفيذ "
            "يخدم بنوك واتصالات ومؤسسات حكومية رقمية."
        ),
        "money_title": "💡 كيف تربح من Anthropic Accenture Business Group Arabic؟",
        "money": [
            "<strong>تقييم نضج + خارطة طريق 90 يومًا + عروض CIO:</strong> 8–18 يومًا — 920–7360 دولار/عميل.",
            "<strong>مرافقة تنفيذ وتحديث حوكمة Claude شهريًا:</strong> — 230–920 دولار/عميل/شهر.",
            "<strong>حزمة 10 قوالب عرض (قطاع مالي، صحة، قطاع عام):</strong> — 65–260 دولار/حزمة.",
            "<strong>ندوة «من pilot إلى production مع Claude»:</strong> — 52–208 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Accenture", "Claude", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Google Cloud Managed MCP Arabic: Maps وBigQuery وGKE كأدوات وكيل — بلا خوادم محلية متهالكة!",
        "lead": (
            "«كل مطوّر يثبّت نسخة MCP مختلفة ثم تنهار في الإنتاج». في 10 ديسمبر 2025، أعلنت "
            "<strong>Google Cloud</strong> عن <strong>Google Cloud Managed MCP Arabic</strong>: خوادم MCP "
            "مُدارة بالكامل عن بُعد تربط الوكلاء وعملاء MCP مثل Gemini CLI بنقاط نهاية عالمية "
            "جاهزة للمؤسسات. بدل البحث عن حلول مجتمعية هشّة، تُشير الأدوات إلى بنية Google API "
            "الموحّدة مع دعم <strong>Apigee</strong> لتحويل واجهاتك الداخلية إلى أدوات قابلة "
            "للاكتشاف والحوكمة. الإصدارات الأولى تشمل: <strong>Google Maps</strong> Grounding Lite "
            "لأسئلة المواقع والطقس والمسارات؛ <strong>BigQuery</strong> للاستعلام دون نقل البيانات "
            "لنوافذ السياق؛ <strong>Google Compute Engine</strong> لأتمتة البنية التحتية؛ "
            "و<strong>Google Kubernetes Engine</strong> لتشخيص وإصلاح حاويات بواجهة منظّمة للوكيل."
        ),
        "why": (
            "لماذا يهمّك: موثوقية سحابية بدل صيانة محلية؛ اكتشاف أدوات عبر Cloud API Registry؛ "
            "حوكمة Apigee لبياناتك الخاصة؛ تقليل الهلوسة في أسئلة الجغرافيا والبيانات؛ "
            "مسار واضح من Gemini CLI إلى إنتاج Vertex."
        ),
        "caps": (
            "القدرات الأساسية: Managed MCP؛ Maps Grounding Lite؛ BigQuery MCP؛ GCE MCP؛ GKE MCP؛ "
            "Apigee؛ API Registry؛ Gemini CLI؛ Vertex؛ نقاط نهاية بعيدة؛ أمان مؤسسي."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «ربط وكيلك بـ Google MCP المُدار» — تدقيق حالة + اختيار خدمات + "
            "سياسات Apigee + نموذج أولي بـ780–6240 دولار + 195–780 دولار/شهر لمراقبة الأدوات "
            "يخدم شركات لوجستية وتجارة إلكترونية وفرق DevOps."
        ),
        "money_title": "💡 كيف تربح من Google Cloud Managed MCP Arabic؟",
        "money": [
            "<strong>تدقيق + اختيار خدمات + سياسات Apigee + نموذج أولي:</strong> 6–15 يومًا — 780–6240 دولار/عميل.",
            "<strong>مراقبة أدوات MCP وتحديث السياسات شهريًا:</strong> — 195–780 دولار/عميل/شهر.",
            "<strong>حزمة 8 سيناريوهات وكيل (خرائط، تحليل، بنية، حاويات):</strong> — 58–232 دولار/حزمة.",
            "<strong>ورشة «وكلاء Google MCP دون صيانة خوادم»:</strong> — 46–184 دولار/مقعد.",
        ],
        "tags": ["Google", "MCP", "BigQuery", "GKE", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "LangSmith Agent Builder Arabic: وكلاء المبيعات والموارد البشرية — انسخ ما نجح في مساحة العمل!",
        "lead": (
            "«الوكيل ممتاز لكنه عالق في جهاز مطوّر واحد». في 2 ديسمبر 2025، أطلقت "
            "<strong>LangChain</strong> نسخة <strong>LangSmith Agent Builder Arabic</strong> العامة "
            "(public beta) لجميع مستخدمي LangSmith: واجهة مبسّطة في تبويب مستقل لبناء الوكلاء دون "
            "أن يصبح كل موظف خبير تتبّع وتقييم. يمكنك ربط أدوات عبر خادم MCP، واستنساخ وكلاء "
            "زملائك بنقرة، والاختيار بين نماذج OpenAI وAnthropic حسب المهمة، واستدعاء الوكلاء "
            "برمجيًا عبر API لدمجها في أنظمة CRM وJira والبريد. آلاف الوكلاء بُنيت في المعاينة "
            "الخاصة لأبحاث العملاء وإنشاء التذاكر وفرز البريد — الآن الفريق كامل يشارك النجاح."
        ),
        "why": (
            "لماذا يهمّك: تسريع الإنتاج عبر الاستنساخ لا إعادة الاختراع؛ MCP للأدوات الداخلية؛ "
            "دعم نماذج متعددة؛ API للأتمتة؛ واجهة مناسبة لغير المطوّرين — مثالي لوكالات وشركات "
            "خدمات تريد بيع «وكيل جاهز لكل قسم»."
        ),
        "caps": (
            "القدرات الأساسية: Agent Builder beta؛ MCP tools؛ workspace agents؛ clone؛ "
            "OpenAI وAnthropic؛ API invocation؛ LangSmith tab؛ مشاركة الفريق؛ قوالب استخدام."
        ),
        "creators": (
            "للمبدعين العرب: منتج «مكتبة وكلاء قسمية» — ورشة تحديد مهام + بناء 4 وكلاء + تدريب "
            "المستخدمين بـ600–4800 دولار للمنظمة + 150–600 دولار/شهر لصيانة المطالبات والأدوات "
            "يخدم مبيعات B2B وتوظيف ودعم عملاء."
        ),
        "money_title": "💡 كيف تربح من LangSmith Agent Builder Arabic؟",
        "money": [
            "<strong>ورشة مهام + 4 وكلاء + تدريب المستخدمين:</strong> 5–12 يومًا — 600–4800 دولار/عميل.",
            "<strong>صيانة مطالبات وأدوات MCP شهريًا:</strong> — 150–600 دولار/عميل/شهر.",
            "<strong>حزمة 6 وكلاء جاهزة (بحث عميل، تذكرة، فرز بريد):</strong> — 50–200 دولار/حزمة.",
            "<strong>دورة «ابنِ وكيلك دون كود معقد»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["LangChain", "LangSmith", "Agents", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Snowflake Claude Partnership Arabic: مئتا مليون دولار — وكلاء تحليل فوق بياناتك المحكومة!",
        "lead": (
            "«النموذج ذكي لكن القانوني يرفض نقل البيانات خارج المستودع». في 3 ديسمبر 2025، وسّعت "
            "<strong>Snowflake</strong> شراكتها مع <strong>Anthropic</strong> في "
            "<strong>Snowflake Claude Partnership Arabic</strong>: اتفاق متعدد السنوات بقيمة "
            "200 مليون دولار يجعل Claude متاحًا لأكثر من 12,600 عميل عبر Bedrock وVertex وAzure، "
            "مع مبادرة مشتركة لنشر وكلاء التحليل في أكبر المؤسسات. يُشغّل Claude Sonnet 4.5 "
            "<strong>Snowflake Intelligence</strong> للإجابة بلغة طبيعية من بيانات منظّمة وغير منظّمة؛ "
            "وتتيح <strong>Cortex Agents</strong> وكلاء جاهزة للإنتاج مع دقة عالية في مهام text-to-SQL؛ "
            "و<strong>Horizon Catalog</strong> يوفّر حوكمة من طرف لآخر. آلاف العملاء يعالجون تريليونات "
            "التوكن شهريًا — المرحلة التالية وكلاء متعددة الخطوات فوق بيانات لا تغادر الحدود الأمنية."
        ),
        "why": (
            "لماذا يهمّك: تحليل دون تهريب بيانات؛ دقة SQL معقدة؛ متعدد الوسائط عبر Cortex؛ "
            "جاهزية قطاعات منظّمة؛ شراكة GTM تفتح قنوات تنفيذ — فرصة للمستشارين في تحليلات "
            "وذكاء أعمال في المنطقة العربية."
        ),
        "caps": (
            "القدرات الأساسية: اتفاق 200M؛ Snowflake Intelligence؛ Cortex Agents؛ Claude Opus/Sonnet؛ "
            "Horizon Catalog؛ text-to-SQL؛ Bedrock/Vertex/Azure؛ بيانات محكومة؛ وكلاء إنتاج."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل تحليل Snowflake + Claude» — تصميم أسئلة أعمال + ضبط وكيل "
            "+ اختبار دقة + تدريب محللين بـ840–6720 دولار + 210–840 دولار/شهر لمراجعة الأداء "
            "يخدم تأمين وتجزئة مالية واتصالات."
        ),
        "money_title": "💡 كيف تربح من Snowflake Claude Partnership Arabic؟",
        "money": [
            "<strong>تصميم أسئلة + ضبط وكيل + اختبار دقة + تدريب:</strong> 7–16 يومًا — 840–6720 دولار/عميل.",
            "<strong>مراجعة أداء الوكيل وتحديث المطالبات شهريًا:</strong> — 210–840 دولار/عميل/شهر.",
            "<strong>حزمة 15 سؤال أعمال جاهز (إيرادات، مخاطر، امتثال):</strong> — 68–272 دولار/حزمة.",
            "<strong>ورشة «تحليل محكوم بـ Claude داخل Snowflake»:</strong> — 54–216 دولار/مقعد.",
        ],
        "tags": ["Snowflake", "Anthropic", "Claude", "Analytics", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Anthropic Accenture Business Group Arabic، "
        "Google Cloud Managed MCP Arabic، LangSmith Agent Builder Arabic، Snowflake Claude Partnership Arabic، "
        "وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 9 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 9 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 9 ديسمبر 2026 — 4 مساءً (UTC)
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