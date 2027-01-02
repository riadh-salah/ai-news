#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 400-02-01-2027 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 400
FILE_STEM = f"{EDITION_NUM}-02-01-2027 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AWS Bedrock Managed Agents Codex Arabic · Coupa Autonomous Procurement Agents Arabic · "
    "Hugging Face Banyan Discovery Arabic · Google SpannerCG MCP Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من AWS Bedrock Managed Agents Arabic الذي يُشغّل حلقة Codex على سحابة أمازون "
    "بجلسات دائمة وصلاحيات IAM بدل مفاتيح API، "
    "إلى Coupa Autonomous Procurement Agents Arabic الذي يُفاوض المشتريات "
    "ويعتمد الدفعات ضمن حدود شركتك قبل منتصف الليل، "
    "ومن Hugging Face Banyan Discovery Arabic الذي يجلب بيانات World Bank "
    "والـ SEC عبر MCP بلا تخمين من الذاكرة، "
    "إلى Google SpannerCG MCP Arabic الذي يُقلّص tokens استكشاف الكود "
    "بخريطة موحّدة للمستودعات — "
    "أربع قصص ليلية في بداية يناير 2027 لمن يريد أدوات عالمية ودخلًا يُضيء السماء!"
)

HERO_SUB = (
    "ليل من يريد بيع الحوكمة والوكلاء لا العناوين فقط: Bedrock للفرق على AWS، "
    "Coupa للمالية والمشتريات، Banyan لوكالات البيانات والتقارير، "
    "وSpannerCG لاستوديوهات البرمجيات. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر "
    "يُحوّل الخبر إلى خطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "AWS Bedrock Managed Agents Codex Arabic: حلقة الوكيل مُدارة "
            "— جلسات طويلة، IAM، وأدواتك تبقى على بنيتك!"
        ),
        "lead": (
            "«نريد Codex لكن البيانات لا تغادر VPC». "
            "في 28 ديسمبر 2026، فتحت <strong>Amazon Web Services</strong> معاينة "
            "<strong>Amazon Bedrock Managed Agents for OpenAI</strong> ضمن "
            "<strong>AWS Bedrock Managed Agents Codex Arabic</strong>: خدمة تُشغّل "
            "حلقة وكيل Codex على <strong>Amazon Bedrock</strong> مع استدلال النموذج "
            "وتخزين الجلسة على السحابة، بينما تُنفَّذ الأوامر والأدوات في بيئة "
            "يتحكم بها العميل عبر <strong>exec-server</strong> صادر الاتصال دون منافذ "
            "واردة. التفويض عبر <strong>AWS IAM</strong> وSignature Version 4 مع "
            "تسجيل في <strong>CloudTrail</strong> — لا مفتاح OpenAI منفصل. "
            "يدعم ضغط السياق للمهام الطويلة، ومهام فرعية متوازية، ومهارات من مجلدات. "
            "للبنوك وشركات التقنية في الخليج: عرض «أسبوع Bedrock Agent آمن» "
            "قبل تمرير بيانات العقود عبر وكلاء خارجية."
        ),
        "why": (
            "لماذا يهمّك: يُزيل عائق الامتثال للفرق على AWS؛ يفتح استشارات أمان "
            "وصلاحيات؛ المعاينة بلا رسوم إضافية للخدمة نفسها؛ يتطلّب بيئة تنفيذ "
            "معزولة؛ لا يُلغي مراجعة الإجراءات ذات الأثر الخارجي."
        ),
        "caps": (
            "القدرات الأساسية: AWS؛ Bedrock؛ Codex؛ IAM؛ CloudTrail؛ جلسات دائمة؛ "
            "exec-server؛ AgentCore؛ ديسمبر 2026؛ معاينة؛ أمان."
        ),
        "creators": (
            "للمبدعين العرب: نشر Bedrock Managed Agent مع workspace معزول "
            "وسياسة IAM — 10–14 يومًا بـ5500–22000 دولار للمؤسسات على AWS."
        ),
        "money_title": "💡 كيف تربح من AWS Bedrock Managed Agents Codex Arabic؟",
        "money": [
            "<strong>تصميم ونشر وكيل Bedrock مع IAM وبيئة تنفيذ معزولة:</strong> 10–14 يومًا — 5500–22000 دولار.",
            "<strong>مراقبة شهريًا للجلسات والصلاحيات والتكلفة:</strong> — 560–2240 دولار/عميل/شهر.",
            "<strong>ورشة «وكلاء Codex على AWS بأمان» للمهندسين:</strong> — 88–352 دولار/مقعد.",
            "<strong>قوالب عربية لسياسة workspace الوكيل:</strong> — 62–248 دولار.",
        ],
        "tags": ["AWS", "Bedrock", "Codex", "IAM", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Coupa Autonomous Procurement Agents Arabic: وكلاء مشتريات مستقلة "
            "— تفاوض tail-spend وموافقة دفعات ضمن سياسة الشركة!"
        ),
        "lead": (
            "«۷۲٪ من القادة موافقون على الوكلاء — لكن أقل من ۱٪ يستخدمونها في المعاملات». "
            "في يناير 2027، أطلقت <strong>Coupa</strong> مجموعة "
            "<strong>Autonomous AI Agents</strong> ضمن "
            "<strong>Coupa Autonomous Procurement Agents Arabic</strong>: "
            "<strong>وكيل تفاوض مستقل</strong> يُدير tail-spend من الاستلام حتى "
            "الترسية، و<strong>وكيل اعتماد دفعات</strong> يُوفّر أكثر من ۱۰۰ ساعة "
            "عمل لفرق الحسابات الدائنة ضمن حدود مُسبقة، و<strong>مساعد امتثال "
            "الشراء</strong> يكتشف سلة غير متوافقة قبل الإرسال ويرشد الموظف "
            "للمسار المعتمد. تعمل استخراج المستندات بـ<strong>LLM</strong> "
            "لملفات تصل إلى ۱۵۰ صفحة في خط أنابيب واحد، مدعومة بعقدين من بيانات "
            "الإنفاق. للوكالات في القاهرة والدار البيضاء: بيع «شهر Coupa Agents» "
            "لشركة تجمع فواتير يدويًا كل نهاية أسبوع."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوقًا ضخمًا للمالية والمشتريات؛ يُبرر عقود "
            "تدريب وسياسات؛ يقلّل مخاطر المشتريات غير المطابقة؛ يحتاج ضبط "
            "الحدود المؤسسية؛ لا يستبدل موافقة الإدارة على الصفقات الكبرى."
        ),
        "caps": (
            "القدرات الأساسية: Coupa؛ وكلاء مشتريات؛ تفاوض؛ دفعات؛ امتثال؛ "
            "LLM؛ مستندات؛ يناير 2027؛ إنفاق؛ finance."
        ),
        "creators": (
            "للمبدعين العرب: حزمة تفعيل وكلاء Coupa مع سياسات شراء عربية — "
            "12–18 يومًا بـ6500–26000 دولار لشركة متوسطة."
        ),
        "money_title": "💡 كيف تربح من Coupa Autonomous Procurement Agents Arabic؟",
        "money": [
            "<strong>تفعيل وكلاء Coupa مع سياسات وحدود واختبار UAT:</strong> 12–18 يومًا — 6500–26000 دولار.",
            "<strong>صيانة شهرية لضبط الوكلاء وقواعد الامتثال:</strong> — 600–2400 دولار/عميل/شهر.",
            "<strong>دورة «من السياسة إلى وكيل المشتريات» للفرق المالية:</strong> — 92–368 دولار/مقعد.",
            "<strong>مكتبة قوالب حدود تفاوض ودفعات بالعربية:</strong> — 65–260 دولار.",
        ],
        "tags": ["Coupa", "Procurement", "Agents", "Finance", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Hugging Face Banyan Discovery Arabic: اكتشاف بيانات للوكلاء "
            "— ۱۲۵٬۰۰۰+ متغيّر عبر MCP بلا مفتاح API!"
        ),
        "lead": (
            "«الوكيل اختلق إحصائية World Bank — والعميل اكتشف الخطأ في العرض». "
            "في 30 ديسمبر 2026، أطلقت <strong>Hugging Face</strong> "
            "<strong>Agentic Resource Discovery 1.0</strong> وخدمة "
            "<strong>Banyan</strong> ضمن "
            "<strong>Hugging Face Banyan Discovery Arabic</strong>: فهرس يصف "
            "أكثر من ۱۲۵٬۰۰۰ متغيّرًا عامًا من <strong>SEC</strong> و"
            "<strong>World Bank</strong> و<strong>Eurostat</strong> وغيرها، "
            "ويُمكّن الوكلاء من جلب البيانات من الناشر الأصلي بدل التخمين. "
            "نقطة نهاية <strong>MCP</strong> مُستضافة <strong>بلا حاجة لمفتاح "
            "API</strong> لتسريع التجارب. للوكالات الاستشارية وصنّاع التقارير "
            "في بيروت وعمّان: حزمة «تقرير أسبوعي ببيانات موثّقة» لعملاء "
            "الاستثمار والتنمية."
        ),
        "why": (
            "لماذا يهمّك: يُحسّن دقة تقارير RAG؛ يفتح منتجات اشتراك للبيانات؛ "
            "يقلّل مسؤولية الهلوسة؛ يتطلّب فهمًا لترخيص كل مصدر؛ لا يُلغي "
            "تحليل المحلل البشري."
        ),
        "caps": (
            "القدرات الأساسية: Hugging Face؛ Banyan؛ MCP؛ اكتشاف موارد؛ SEC؛ "
            "World Bank؛ Eurostat؛ ديسمبر 2026؛ وكلاء؛ بيانات."
        ),
        "creators": (
            "للمبدعين العرب: بناء وكيل تقارير على Banyan مع قوالب عربية — "
            "7–11 يومًا بـ3800–15200 دولار لصندوق أو مؤسسة بحث."
        ),
        "money_title": "💡 كيف تربح من Hugging Face Banyan Discovery Arabic؟",
        "money": [
            "<strong>بناء وكيل تقارير على Banyan مع ضوابط مصدر وتدقيق:</strong> 7–11 يومًا — 3800–15200 دولار.",
            "<strong>اشتراك شهري لتحديث مصادر وتقارير عملاء:</strong> — 440–1760 دولار/عميل/شهر.",
            "<strong>ورشة «لا تُخمّن الإحصاء — اجلبها عبر MCP»:</strong> — 76–304 دولار/مقعد.",
            "<strong>دليل عربي لترخيص بيانات Banyan في التقارير:</strong> — 52–208 دولار.",
        ],
        "tags": ["Hugging Face", "Banyan", "MCP", "Data", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google SpannerCG MCP Arabic: خريطة كود مفتوحة للوكلاء "
            "— استعلام واحد يُقلّل tokens الاستكشاف!"
        ),
        "lead": (
            "«الوكيل قرأ ألف ملف قبل أن يجد الدالة الصحيحة». "
            "في 30 ديسمبر 2026، أعلنت <strong>Google Cloud</strong> عن "
            "إتاحة <strong>SpannerCG</strong> كمشروع مفتوح المصدر ضمن "
            "<strong>Google SpannerCG MCP Arabic</strong>: رسم بياني موحّد "
            "للكود يمكن لوكلاء البرمجة الاستعلام عنه عبر "
            "<strong>Model Context Protocol</strong> بدل مسح المستودع بالكامل. "
            "تقارير Google تشير إلى تقليل يصل إلى ٥۰٪ من <strong>tokens</strong> "
            "في مهام الاستكشاف الكبيرة — مع ملاحظة أن الاختبارات الخارجية "
            "المبكرة كانت متفاوتة. يكمّل تحديثات <strong>Antigravity</strong> "
            "مثل «Fork in New Sandbox» لتجارب متوازية. للفرق في الرياض "
            "والدوحة التي تبني منتجات SaaS ضخمة: عرض تدقيق «أسبوع SpannerCG» "
            "قبل توسيع ميزانية inference للوكلاء."
        ),
        "why": (
            "لماذا يهمّك: يخفض تكلفة وكلاء البرمجة؛ يفتح تكامل MCP للمستودعات؛ "
            "مناسب لفرق المنصات؛ يحتاج إعدادًا أوليًا للرسم؛ لا يُصلح هندسة "
            "سيئة للمشروع."
        ),
        "caps": (
            "القدرات الأساسية: Google Cloud؛ SpannerCG؛ MCP؛ رسم كود؛ tokens؛ "
            "Antigravity؛ مفتوح المصدر؛ ديسمبر 2026؛ وكلاء برمجة."
        ),
        "creators": (
            "للمبدعين العرب: نشر SpannerCG مع بوابة MCP للمستودعات الرئيسية — "
            "8–12 يومًا بـ4200–16800 دولار لشركة برمجيات متوسطة."
        ),
        "money_title": "💡 كيف تربح من Google SpannerCG MCP Arabic؟",
        "money": [
            "<strong>نشر SpannerCG وربط MCP بمستودعات الإنتاج:</strong> 8–12 يومًا — 4200–16800 دولار.",
            "<strong>تحسين شهري لخريطة الكود وتكلفة الوكلاء:</strong> — 480–1920 دولار/عميل/شهر.",
            "<strong>دورة «خريطة كود واحدة لكل الوكلاء» للمطوّرين:</strong> — 80–320 دولار/مقعد.",
            "<strong>قوالب استعلام MCP عربية لفرق المنصات:</strong> — 58–232 دولار.",
        ],
        "tags": ["Google", "SpannerCG", "MCP", "Coding Agents", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 2 يناير 2027 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 2 يناير 2027</span>
        <span>🌙 12 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 2 يناير 2027 — 12 صباحًا (UTC)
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
    if len(data) > 1 and data[1:2] == b"\x00":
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