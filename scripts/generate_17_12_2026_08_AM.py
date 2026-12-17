#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 353-17-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 353
FILE_STEM = f"{EDITION_NUM}-17-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Microsoft 365 Copilot MCP Arabic · Google Managed MCP Arabic · "
    "Apigee MCP Proxy Arabic · Vertex AI ApiRegistry Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Microsoft 365 Copilot MCP Arabic الذي يجعل وكلاء Copilot التصريحية "
    "تربط أنظمتك عبر Model Context Protocol من داخل Agents Toolkit — إلى "
    "Google Managed MCP Arabic مع خوادم مُدارة لـMaps وBigQuery وGKE تُبقي "
    "البيانات في مكانها مع حوكمة IAM، ومن Apigee MCP Proxy Arabic الذي يحوّل "
    "واجهاتك الحالية إلى أدوات وكيل دون إعادة كتابة كود، إلى Vertex AI "
    "ApiRegistry Arabic الذي يُنسّق الأدوات المعتمدة للمطورين عبر سجل موحّد — "
    "أربع قصص صباحية في 17 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا "
    "يستيقظ معه قبل اجتماع العميل الأول!"
)

HERO_SUB = (
    "صباح مهندسي المنصّات والاستشاريين: ديسمبر يُعلن نهاية عصر «الوكيل بدون "
    "بوابة». اليوم القصة عن MCP في Copilot، وخوادم Google المُدارة، وApigee "
    "لتحويل REST إلى أدوات، وسجل Vertex الذي يمنع تكرار بناء الأدوات في كل "
    "فريق. أربع أخبار عالمية بأسلوب عربي جذّاب — وصندوق ذهبي لكل خبر يُحوّل "
    "الإعلان التقني إلى عرض خدمة قبل الظهر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Microsoft 365 Copilot MCP Arabic: توفر عام لوكلاء Copilot "
            "التصريحية — اربط SaaS وLoB من Agents Toolkit إلى متجر Copilot!"
        ),
        "lead": (
            "«الوكيل جميل في العرض — لكنه لا يقرأ نظام الفوترة الحقيقي». في "
            "15 ديسمبر 2025، أعلنت <strong>Microsoft</strong> التوفر العام "
            "(GA) لدعم <strong>Model Context Protocol (MCP)</strong> في "
            "<strong>وكلاء Microsoft 365 Copilot التصريحية</strong> عبر "
            "<strong>Microsoft 365 Copilot MCP Arabic</strong>: معيار توحيد "
            "يتيح ربط سير العمل وSaaS وأنظمة خط الأعمال مباشرة في Copilot دون "
            "طبقات تكامل منفصلة لكل عميل. البناء يبدأ من "
            "<strong>Microsoft 365 Agents Toolkit</strong> في Visual Studio "
            "Code بتجربة موجّهة لربط الوكيل بنقطة MCP؛ عند الجاهزية يمكن "
            "النشر عبر متجر الوكلاء بعد التحقق في Partner Center، أو النشر "
            "داخليًا عبر مسؤولي تقنية المعلومات لفئات محددة من الموظفين. "
            "المسؤولون يديرون وكلاء MCP مثل وكلاء REST API — سياسات، موافقات، "
            "ورؤية موحّدة — ما يفتح سوق استشارات عربية لفرق تعتمد Microsoft "
            "365 بالفعل."
        ),
        "why": (
            "لماذا يهمّك: انتشار Copilot في مؤسسات الخليج والمغرب العربي؛ "
            "اختصار أسابيع تكامل إلى حزمة وكيل واحدة؛ فرصة نشر في متجر "
            "وكلاء عالمي؛ مناسب لمكاتب تبيع «وكيل قطاعي» (قانون، عقارات، "
            "تعليم)؛ يكمّل من يقدّم خدمات Azure وM365 معًا."
        ),
        "caps": (
            "القدرات الأساسية: MCP GA للوكلاء التصريحية؛ Agents Toolkit؛ "
            "ربط SaaS/LoB؛ نشر متجر أو داخلي؛ إدارة IT موحّدة؛ 15 ديسمبر "
            "2025؛ تكامل سير عمل حقيقي؛ بدون طبقة وسيطة لكل نظام."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل M365 لقسم واحد» — تحليل حالة "
            "استخدام، ربط MCP، واختبار قبول — خلال 10–16 يومًا بـ800–6400 "
            "دولار لمؤسسة تعليمية أو خدمات مالية."
        ),
        "money_title": "💡 كيف تربح من Microsoft 365 Copilot MCP Arabic؟",
        "money": [
            "<strong>بناء ونشر وكيل تصريحي MCP لقسم أو منتج:</strong> 10–16 يومًا — 800–6400 دولار/عميل.",
            "<strong>صيانة شهرية: سياسات، إصدارات، ومواءمة مع تحديثات Microsoft:</strong> — 200–800 دولار/عميل/شهر.",
            "<strong>ورشة «من REST إلى MCP في Copilot» لفرق التطوير:</strong> — 44–176 دولار/مقعد.",
            "<strong>قوالب وكيل جاهزة لـ3 قطاعات (تعليم، عقارات، تجزئة):</strong> — 60–240 دولار/قطاع.",
        ],
        "tags": ["Microsoft 365", "Copilot", "MCP", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Managed MCP Arabic: خوادم MCP مُدارة لـMaps وBigQuery "
            "وGCE وGKE — بيانات المؤسسة تبقى حيث هي!"
        ),
        "lead": (
            "«الوكيل نسخ جدول Excel إلى المحادثة — والأمن رفض العملية». في 10 "
            "ديسمبر 2025، أعلنت <strong>Google Cloud</strong> عن "
            "<strong>Google Managed MCP Arabic</strong>: "
            "<strong>خوادم MCP بعيدة مُدارة بالكامل</strong> تمنح الوكلاء "
            "ونقاط نهاية MCP موحّدة عالميًا لخدمات Google وGoogle Cloud. "
            "أول موجة تشمل <strong>Google Maps</strong> (أماكن، طقس، مسارات "
            "وتوقيت سفر)، و<strong>BigQuery</strong> (فهم المخططات وتنفيذ "
            "استعلامات دون نقل البيانات إلى نافذة السياق)، و"
            "<strong>Compute Engine</strong> (توفير وتغيير حجم البنية)، و"
            "<strong>GKE</strong> (تشغيل حاويات وتشخيص وإصلاح عبر واجهة "
            "منظمة بدل أوامر CLI هشّة). الأمان مدمج: <strong>IAM</strong>، "
            "سجلات تدقيق، و<strong>Model Armor</strong> ضد حقن التوجيه غير "
            "المباشر — قصة «وكيل يعمل على البيانات الحقيقية بأمان» للبيع "
            "للشركات العربية على Google Cloud."
        ),
        "why": (
            "لماذا يهمّك: طلب على وكلاء لوجستية وخرائط وتحليلات؛ BigQuery "
            "شائع في بيانات التجزئة؛ GKE للفرق التقنية؛ يقلّل مخاطر تسريب "
            "البيانات؛ فرصة تدريب على ربط Gemini CLI بوكلاء مُدارة."
        ),
        "caps": (
            "القدرات الأساسية: MCP مُدار؛ Maps/BigQuery/GCE/GKE؛ IAM "
            "وتدقيق؛ Model Armor؛ نشر تدريجي لخدمات إضافية؛ 10 ديسمبر 2025؛ "
            "متوافق مع عملاء MCP القياسيين؛ بيانات in-place."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل خرائط + تحليلات» — سيناريو توصيل "
            "وسؤال BI على BigQuery — خلال 8–13 يومًا بـ640–5120 دولار "
            "لشركة لوجستية أو مطاعم سلسلة."
        ),
        "money_title": "💡 كيف تربح من Google Managed MCP Arabic؟",
        "money": [
            "<strong>تفعيل خادمي MCP (Maps + BigQuery) مع سياسات IAM:</strong> 8–13 يومًا — 640–5120 دولار/عميل.",
            "<strong>مراقبة شهرية: استعلامات، حصص، وتنبيهات أمنية:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل دون نسخ البيانات» للمهندسين:</strong> — 42–168 دولار/مقعد.",
            "<strong>دليل حالات لوجستية وعقارية (عربي):</strong> — 50–200 دولار.",
        ],
        "tags": ["Google Cloud", "MCP", "BigQuery", "Maps", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Apigee MCP Proxy Arabic: حوّل واجهات REST الحالية إلى أدوات وكيل "
            "— سياسات Apigee ومراقبة دون خادم MCP محلي!"
        ),
        "lead": (
            "«كل فريق يبني خادم MCP خاصًا — ويُكرّر نفس أخطاء الأمان». في 10 "
            "ديسمبر 2025، وسّعت Google دعم MCP عبر "
            "<strong>Apigee MCP Proxy Arabic</strong>: "
            "<strong>Apigee</strong> يحوّل واجهاتك المُدارة أصلًا إلى أدوات "
            "قابلة للاكتشاف للوكلاء <strong>دون تغيير الكود</strong> ودون نشر "
            "خوادم MCP يدوية. تُنشئ <strong>MCP proxy</strong> في مجموعة "
            "بيئة بمسار <code>/mcp</code> ومواصفة OpenAPI؛ عند طلبات "
            "<code>tools/list</code> و<code>tools/call</code> تُعرَّف العمليات "
            "كأدوات MCP وتخضع لنفس سياسات المصادقة والحصص والتفويض "
            "(مثلاً: أداة «المدفوعات» لعملاء MCP معرّفين فقط). التسجيل في "
            "<strong>Apigee API hub</strong> كواجهة من نوع MCP؛ أكثر من 30 "
            "سياسة جاهزة للحوكمة مع تحليلات وتصحيح تفاعلات الوكلاء — مثالي "
            "لبنوك وتجارة إلكترونية عربية لديها APIs ناضجة على Apigee."
        ),
        "why": (
            "لماذا يهمّك: إعادة استخدام استثمار API الحالي؛ حوكمة موحّدة "
            "للوكلاء؛ يقلّل وقت go-to-market؛ مناسب لشركاء Google في المنطقة؛ "
            "يفتح عقود «كتالوج أدوات وكيل» للمؤسسات متعددة الأنظمة."
        ),
        "caps": (
            "القدرات الأساسية: MCP proxy على Apigee؛ OpenAPI → أدوات؛ "
            "سياسات 30+؛ منتجات API وحصص؛ API hub؛ بدون خادم محلي؛ معاينة "
            "للعملاء؛ transcoding مُدار؛ 10 ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «10 واجهات → 10 أدوات وكيل» — تصنيف "
            "عمليات آمنة، منتج API، واختبار مع Gemini — خلال 12–18 يومًا "
            "بـ720–5760 دولار لبنك رقمي أو منصة دفع."
        ),
        "money_title": "💡 كيف تربح من Apigee MCP Proxy Arabic؟",
        "money": [
            "<strong>تحويل مجموعة APIs إلى كتالوج MCP مُحكوم:</strong> 12–18 يومًا — 720–5760 دولار/عميل.",
            "<strong>مراجعة شهرية لسياسات الوكلاء والحصص:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>ورشة «REST أصبح أداة» لفرق Apigee:</strong> — 40–160 دولار/مقعد.",
            "<strong>قائمة تحقق امتثال (مدفوعات، هوية، بيانات شخصية):</strong> — 55–220 دولار.",
        ],
        "tags": ["Apigee", "MCP", "API", "Governance", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Vertex AI ApiRegistry Arabic: سجل أدوات موحّد في Agent Builder "
            "— أدوات Google وMCP المخصصة تحت ضبط المسؤول!"
        ),
        "lead": (
            "«كل مطوّر يبني نفس موصل Salesforce من الصفر — والأمن لا يعرف "
            "أين». في 18 ديسمبر 2025، دمجت <strong>Google</strong> "
            "<strong>Cloud API Registry</strong> مع "
            "<strong>Vertex AI Agent Builder</strong> عبر "
            "<strong>Vertex AI ApiRegistry Arabic</strong>: مسؤولو المنصة "
            "يُحددون مجموعة <strong>أدوات معتمدة</strong> للمطورين — أدوات "
            "جاهزة لخدمات Google (بما فيها خوادم MCP المُدارة مثل BigQuery "
            "وMaps)، وخوادم MCP مخصصة عبر Apigee، وكتالوج موحّد عبر "
            "<strong>ApiRegistry</strong> في <strong>Agent Development Kit "
            "(ADK)</strong> لاستدعاء الأدوات دون نسخ تكاملات. الهدف: قوة "
            "عمل رقمية بحدود أمنية وتشغيلية تعرفها المؤسسة مسبقًا — مناسب "
            "لشركات خليجية توسّع فرق الوكلاء دون فوضى صلاحيات."
        ),
        "why": (
            "لماذا يهمّك: يحل تكرار بناء الأدوات؛ يمنح المسؤول رؤية؛ يُسرّع "
            "المطورين عبر ADK؛ يكمّل Google Managed MCP وApigee؛ فرصة "
            "استشارة «حوكمة أدوات الوكلاء» طويلة الأمد."
        ),
        "caps": (
            "القدرات الأساسية: Cloud API Registry في Agent Builder؛ أدوات "
            "Google MCP؛ MCP مخصص عبر Apigee؛ كائن ApiRegistry في ADK؛ "
            "إدارة مسؤول للمطورين؛ 18 ديسمبر 2025؛ تكامل متعدد السحابات "
            "عبر API hub."
        ),
        "creators": (
            "للمبدعين العرب: برنامج «سجل أدوات 90 يومًا» — سياسة اعتماد، "
            "10 أدوات أولى، وتدريب مطورين — خلال 14–21 يومًا إعدادًا "
            "أوليًا بـ840–6720 دولار لمجموعة اتصالات أو طاقة."
        ),
        "money_title": "💡 كيف تربح من Vertex AI ApiRegistry Arabic؟",
        "money": [
            "<strong>تصميم سجل أدوات وAgent Builder + ADK:</strong> 14–21 يومًا — 840–6720 دولار/عميل.",
            "<strong>حوكمة شهرية: إضافة/إيقاف أدوات ومراجعات امتثال:</strong> — 210–840 دولار/عميل/شهر.",
            "<strong>ورشة «المسؤول والمطوّر — كتالوج واحد»:</strong> — 46–184 دولار/مقعد.",
            "<strong>قوالب ADK لـ3 وكلاء داخلية (IT، مبيعات، امتثال):</strong> — 62–248 دولار.",
        ],
        "tags": ["Vertex AI", "ApiRegistry", "ADK", "Governance", "Arabic"],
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
        f"أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — {TOPICS_PLAIN}، "
        "وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 17 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 17 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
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
          📰 #{EDITION_NUM} — 17 ديسمبر 2026 — 08 صباحاً (UTC)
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