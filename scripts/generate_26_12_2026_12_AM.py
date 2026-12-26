#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 379-26-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 379
FILE_STEM = f"{EDITION_NUM}-26-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Workspace Studio Arabic · Gemini Deep Research API Arabic · "
    "Vertex AI Agent Builder Arabic · Microsoft Sales Agent Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Workspace Studio Arabic حيث يبني كل موظّف وكلاء Gemini 3 دقيقتين "
    "بدون برمجة داخل Gmail وSheets وCalendar، إلى Gemini Deep Research API Arabic "
    "الذي يُضمّن أقوى بحث ويب مستقل عبر Interactions API ومقياس DeepSearchQA، "
    "ومن Vertex AI Agent Builder Arabic بحوكمة أدوات Cloud API Registry وادارة حالة "
    "ADK مع Gemini 3، إلى Microsoft Sales Agent Arabic الذي يدمج Salesforce "
    "وDynamics 365 في Copilot ويوفّر ملخصات حسابات وموجزات اجتماعات — أربع قصص "
    "ليلية في 26 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء أول ليلة ما "
    "بعد العيد!"
)

HERO_SUB = (
    "ليلة فرق المبيعات والموارد البشرية والمطوّرين: الوكلاء لم تعد مختبرًا — "
    "أصبحت داخل أدوات العمل اليومية، والبحث العميق أصبح API يمكن بيعه كخدمة، "
    "والحوكمة حسمت أي أدوات يمسكها الوكيل، والمبيعات تحدث بلغة CRM لا بلغة "
    "روبوت عام. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر "
    "يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Workspace Studio Arabic: وكلاء Gemini 3 بلا كود — "
            "تصميم ومشاركة وأتمتة داخل Gmail وDrive وSheets في دقائق!"
        ),
        "lead": (
            "«عندنا خمسة أدوات أتمتة ولا أحد يعرف أيها يعمل على البريد الحقيقي». "
            "في 3 ديسمبر 2025، أعلنت <strong>Google</strong> توفر "
            "<strong>Google Workspace Studio Arabic</strong> بشكل عام: منصة "
            "لتصميم وإدارة ومشاركة وكلاء داخل <strong>Google Workspace</strong> "
            "مدعومة بقدرات <strong>Gemini 3</strong> — من مهام بسيطة إلى سير "
            "عمل متعدّد الخطوات، بدون برمجة أو صياغة تقنية خاصة. الموظّف يبني "
            "وكيلًا في دقائق لفرز البريد، تلخيص الاجتماعات، إعداد تقارير من "
            "<strong>Sheets</strong>، أو متابعة الموافقات عبر "
            "<strong>Calendar</strong> و<strong>Drive</strong>. التكامل العميق "
            "يعني أن الوكيل يرى نفس السياق الذي تراه أنت. للمستشارين العرب: "
            "بِع «حزمة وكلاء قسم واحد» كإطلاق سريع قبل توسيع المؤسسة."
        ),
        "why": (
            "لماذا يهمّك: يضع الوكلاء في يد غير المبرمجين؛ يقلّل أدوات الأتمتة "
            "المتفرقة؛ يستفيد من صلاحيات Workspace الموجودة؛ يفتح خدمات تدريب "
            "وتخصيص للقطاعات؛ مناسب للشركات التي تريد ذكاءً دون مشروع IT طويل."
        ),
        "caps": (
            "القدرات الأساسية: Workspace Studio؛ Gemini 3؛ بلا كود؛ Gmail؛ Drive؛ "
            "Sheets؛ Calendar؛ تصميم ومشاركة وكلاء؛ مهام بسيطة وسير عمل معقّد؛ "
            "3 ديسمبر 2025؛ تكامل Workspace؛ متعدد الوسائط؛ لكل موظّف."
        ),
        "creators": (
            "للمبدعين العرب: برنامج «أسبوع الوكلاء» — ثلاثة وكلاء جاهزة لقسم "
            "المبيعات أو الموارد البشرية + تدريب — خلال 7–14 يومًا بـ1050–4200 "
            "دولار لشركة 50–200 موظّف."
        ),
        "money_title": "💡 كيف تربح من Google Workspace Studio Arabic؟",
        "money": [
            "<strong>تصميم ونشر 3 وكلاء Workspace لقسم واحد:</strong> 7–14 يومًا — 1050–4200 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة السجلات وتحسين البرومبتات:</strong> — 260–1040 دولار/مؤسسة/شهر.",
            "<strong>ورشة «ابنِ وكيلك في 90 دقيقة» للمديرين غير التقنيين:</strong> — 45–180 دولار/مقعد.",
            "<strong>مكتبة 12 قالبًا عربيًا (موارد بشرية، مبيعات، عمليات):</strong> — 50–200 دولار.",
        ],
        "tags": ["Google", "Workspace", "Gemini 3", "No-code", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Gemini Deep Research API Arabic: بحث ويب مستقل داخل تطبيقك — "
            "Interactions API ومقياس DeepSearchQA مفتوح المصدر!"
        ),
        "lead": (
            "«العميل يريد تقريرًا موثّقًا كل صباح — والفريق يضيع ثلاث ساعات في "
            "الروابط». في 11 ديسمبر 2025، أعادت <strong>Google</strong> تصميم "
            "<strong>Gemini Deep Research API Arabic</strong> وطرحته للمطوّرين "
            "عبر <strong>Interactions API</strong> بمفتاح <strong>Gemini API</strong> "
            "من <strong>Google AI Studio</strong>. الوكيل مُحسّن لمهام طويلة: "
            "يجمع السياق، يخطّط استقصاءً متعدد الخطوات، يبحث في الويب بعمق، "
            "يكتشف الفجوات، ويعيد البحث — نواة التفكير <strong>Gemini 3 Pro</strong> "
            "مُدربة لتقليل الهلوسة في التقارير. النتائج قوية على "
            "<strong>DeepSearchQA</strong> (مفتوح المصدر) و<strong>Humanity's "
            "Last Exam</strong>. للمطوّرين العرب: ادمج البحث كمنتج أبيض أو "
            "خدمة استشارية أسبوعية."
        ),
        "why": (
            "لماذا يهمّك: يختصر بناء وكيل بحث من أشهر إلى أيام؛ تكلفة أقل من "
            "حلول مخصّصة؛ معيار DeepSearchQA لإثبات الجودة للعملاء؛ قريبًا "
            "في Search وNotebookLM؛ فرصة SaaS للصحافة والاستشارات والتمويل."
        ),
        "caps": (
            "القدرات الأساسية: Deep Research؛ Interactions API؛ Gemini 3 Pro؛ "
            "بحث ويب متكرر؛ تقارير طويلة؛ DeepSearchQA مفتوح؛ AI Studio؛ "
            "11 ديسمبر 2025؛ BrowseComp؛ تكلفة أقل؛ تضمين في التطبيقات."
        ),
        "creators": (
            "للمبدعين العرب: منتج «تقرير قطاع أسبوعي» — واجهة عربية + Deep "
            "Research في الخلفية — خلال 10–16 يومًا بـ1320–5280 دولار لصندوق "
            "استثمار أو مكتب علاقات عامة."
        ),
        "money_title": "💡 كيف تربح من Gemini Deep Research API Arabic؟",
        "money": [
            "<strong>بوابة تقارير بحث أسبوعية مدمجة بـ Interactions API:</strong> 10–16 يومًا — 1320–5280 دولار/عميل.",
            "<strong>اشتراك شهري: 8 تقارير عميقة + دعم تعديل البرومبت:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل بحث في تطبيقك» للمطوّرين ومديري المنتج:</strong> — 55–220 دولار/مقعد.",
            "<strong>حزمة اختبار جودة على DeepSearchQA للعروض التجارية:</strong> — 40–160 دولار.",
        ],
        "tags": ["Google", "Deep Research", "Interactions API", "Developers", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Vertex AI Agent Builder Arabic: Cloud API Registry يحكم الأدوات — "
            "ADK مع Gemini 3 وإرجاع الحالة بعد التعطل!"
        ),
        "lead": (
            "«الوكيل استدعى API لا أحد وافق عليها — والمدير غاضب». في 18–19 "
            "ديسمبر 2025، أعلنت <strong>Google Cloud</strong> عن "
            "<strong>Vertex AI Agent Builder Arabic</strong> مع حوكمة أدوات "
            "معزّزة عبر دمج <strong>Cloud API Registry</strong>: المسؤول يختار "
            "الأدوات المسموحة للمطوّرين؛ أدوات جاهزة لخدمات Google مثل "
            "<strong>BigQuery</strong> و<strong>Google Maps</strong> مع دعم "
            "<strong>MCP</strong>؛ وتحويل واجهات <strong>Apigee</strong> إلى "
            "خوادم MCP مخصّصة. في <strong>Agent Development Kit (ADK)</strong>: "
            "دعم كامل لـ<strong>Gemini 3 Pro</strong> و<strong>Flash</strong>، "
            "ADK لـ<strong>TypeScript</strong>، استعادة حالة بعد تعطل، إيقاف "
            "لموافقة بشرية، وإرجاع زمني لمسح سياق ملوّث، وتكامل "
            "<strong>Interactions API</strong> و<strong>A2A</strong>. للشركات "
            "العربية الكبيرة: بِع «كتالوج أدوات آمن» قبل أول وكيل إنتاجي."
        ),
        "why": (
            "لماذا يهمّك: يقلّل مخاطر الأدوات العشوائية؛ يعيد استخدام APIs "
            "الحالية؛ يسرّع الإنتاج بـADK متعدد اللغات؛ إدارة حالة تناسب "
            "المهام الطويلة؛ موضع قوي لمقدّمي خدمات سحابية في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: Vertex AI Agent Builder؛ Cloud API Registry؛ "
            "ApiRegistry في ADK؛ MCP؛ Apigee؛ BigQuery؛ Maps؛ Gemini 3؛ "
            "TypeScript ADK؛ استعادة حالة؛ human-in-the-loop؛ rewind؛ "
            "Interactions API؛ A2UI مبكر؛ 18–19 ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «حوكمة وكيل مؤسسي» — سجل أدوات + وكيل "
            "تجريبي + سياسات — خلال 20–35 يومًا بـ2200–8800 دولار لبنك "
            "أو مجموعة اتصالات."
        ),
        "money_title": "💡 كيف تربح من Vertex AI Agent Builder Arabic؟",
        "money": [
            "<strong>كتالوج أدوات ووكيل تجريبي على Vertex مع Cloud API Registry:</strong> 20–35 يومًا — 2200–8800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة أدوات جديدة وضبط السياسات:</strong> — 550–2200 دولار/مؤسسة/شهر.",
            "<strong>تدريب ADK TypeScript لفرق الهندسة:</strong> — 60–240 دولار/مقعد.",
            "<strong>دليل عربي لربط Apigee كخادم MCP:</strong> — 65–260 دولار.",
        ],
        "tags": ["Google Cloud", "Vertex AI", "ADK", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Microsoft Sales Agent Arabic: Copilot يتحدث لغة المبيعات — "
            "CRM واجتماعات Teams وملخص حسابات في معاينة عامة!"
        ),
        "lead": (
            "«قبل الاجتماع بعشر دقائق — وأنا ما زلت أبحث في Salesforce والبريد». "
            "في 12 ديسمبر 2025، أطلقت <strong>Microsoft</strong> معاينة عامة "
            "لـ<strong>Microsoft Sales Agent Arabic</strong> ضمن "
            "<strong>Microsoft 365 Copilot</strong>: وكيل يجمع بيانات "
            "<strong>Salesforce</strong> أو <strong>Dynamics 365 Sales</strong> "
            "مع البريد والاجتماعات ومحتوى المؤسسة ضمن صلاحيات CRM نفسها. "
            "بطلب باللغة الطبيعية تحصل على ملخصات حسابات، فرص مفتوحة، أبطال "
            "داخليين، ذكر منافسين في الاجتماعات السابقة، وموجزات اجتماع تلقائية "
            "مع المشاعر والمتابعات. أعلنت الشركة عن <strong>Microsoft Sales "
            "Bench</strong> للتقييم: في 547 سيناريو تفوّق الوكيل على مساعد عام "
            "في الدقة والاكتمال، وتوفير نحو 1.7 ساعة أسبوعيًا في التحضير "
            "للاجتماعات (وفق تقريرها). للوكالات العربية: بِع «تهيئة مبيعات "
            "ذكية» كحزمة سريعة لفرق B2B."
        ),
        "why": (
            "لماذا يهمّك: يقلّل التبديل بين CRM والبريد؛ يُظهر قيمة Copilot "
            "للإيرادات لا للإنتاجية فقط؛ يحترم أمان CRM؛ معيار تقييم يقنع "
            "المديرين؛ فرص تدريب وفرز بيانات قبل الإطلاق الكامل في 2026."
        ),
        "caps": (
            "القدرات الأساسية: Sales Agent؛ Microsoft 365 Copilot؛ Salesforce؛ "
            "Dynamics 365؛ ملخصات حسابات؛ موجزات اجتماع؛ مراجعة خط الأنابيب؛ "
            "Sales Bench؛ 547 prompt؛ 12 ديسمبر 2025؛ معاينة عامة؛ Teams؛ "
            "صلاحيات CRM؛ توفير وقت التحضير."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «أسبوع إطلاق Sales Agent» — ربط CRM + "
            "تدريب 15 بائعًا + قوالب عربية — خلال 8–12 يومًا بـ1280–5120 "
            "دولار لشركة تقنية B2B."
        ),
        "money_title": "💡 كيف تربح من Microsoft Sales Agent Arabic؟",
        "money": [
            "<strong>تهيئة Sales Agent وربط CRM وتدريب الفريق:</strong> 8–12 يومًا — 1280–5120 دولار/عميل.",
            "<strong>اشتراك شهري: تحسين البرومبتات ومراجعة نظافة CRM:</strong> — 320–1280 دولار/فريق/شهر.",
            "<strong>ورشة «موجز اجتماع في دقيقة» لمديري الحسابات:</strong> — 48–192 دولار/مقعد.",
            "<strong>20 برومبت عربي جاهز (قطاعات خليجية، SaaS، صناعة):</strong> — 42–168 دولار.",
        ],
        "tags": ["Microsoft", "Copilot", "Sales Agent", "CRM", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 26 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 26 ديسمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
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
          📰 #{EDITION_NUM} — 26 ديسمبر 2026 — 12 منتصف الليل (UTC)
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