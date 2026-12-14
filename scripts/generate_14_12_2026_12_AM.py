#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 343-14-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 343
FILE_STEM = f"{EDITION_NUM}-14-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Paid Adaptive Credits Arabic · InFlow Agent Payments Arabic · "
    "MuleRun Creator Studio Arabic · SerenAI Pay-Per-Call Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Paid Adaptive Credits Arabic الذي يُحوّل أعمال الوكلاء إلى إيرادات قابلة "
    "للقياس عبر اعتمادات تتكيّف مع النتيجة لا مع عدد المقاعد، إلى InFlow Agent "
    "Payments Arabic الذي يُمكّن الوكيل من فتح حساب ودفع فاتورة خدمة دون أن يقطع "
    "سير العمل إنسانٌ وسط الليل، ومن MuleRun Creator Studio Arabic المنصة العالمية "
    "التي تُجمّع البناء والتسعير والتوزيع على Siri وDiscord وTelegram في ثلاث "
    "خطوات، إلى SerenAI Pay-Per-Call Arabic الذي يُحوّل قاعدة MongoDB أو واجهة "
    "API إلى دخل بالميكرو-دفعات لكل استدعاء وكيل — أربع قصص ليلية في 14 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "ليل الروّاد والمستشارين والمبدعين: الوكيل لم يعد تجربة — بل منتج يحتاج تسعيرًا "
    "وتحصيلًا وقنوات بيع. أربع أخبار عالمية حول البنية التحتية التي تُجعل الربح من "
    "الذكاء الاصطناعي عمليًا، مع صندوق ذهبي لكل خبر — أسلوب يشدّك من السطر الأول "
    "وخطط يمكنك عرضها على شريك قبل الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Paid Adaptive Credits Arabic: بنية تحتية مالية للوكلاء — قياس، تسعير، "
            "واعتمادات مرنة تُظهر هامش الربح!"
        ),
        "lead": (
            "«نبيع الاشتراك بالمقاعد بينما الوكيل يُنهي عمل فريق كامل — والفاتورة لا "
            "تعكس القيمة». في 11 ديسمبر 2025، أطلقت <strong>Paid</strong> نظام "
            "<strong>Paid Adaptive Credits Arabic</strong>: طبقة اقتصادية تُساعد الشركات "
            "على قياس نشاط الوكلاء، فهم تكلفة النماذج، وبناء أسعار مربوطة بالنتائج — "
            "حالات محلولة، تقليل عبء تشغيلي، أو دمج مسارات عمل — وليس بعدد المستخدمين "
            "فقط. المنصة جاءت من تجربة بناء Outreach إلى ملايين الإيرادات السنوية، "
            "والآن تُوفّر للوكلاء ما افتقرت إليه SaaS التقليدية: شفافية هامش وتتبع "
            "للعمل المنجز."
        ),
        "why": (
            "لماذا يهمّك: يعالج فجوة 300 مليار دولار تقريبًا من إيرادات برمجيات لا "
            "تزال مربوطة بنماذج قديمة؛ العملاء الأوائل أفادوا بنمو إيرادات 20–40٪ خلال "
            "ستة أشهر؛ الاعتمادات التكيّفية تُحوّل الشحن من صندوق أسود إلى لغة يفهمها "
            "المالية والمبيعات؛ مناسب لوكالات تُغلّف «اقتصاد الوكيل» كاستشارة؛ يكمّل "
            "من يبني وكلاء دون أن يملك فريق فوترة."
        ),
        "caps": (
            "القدرات الأساسية: Adaptive Credits؛ قياس نشاط الوكلاء؛ رؤية الهامش؛ "
            "نماذج تسعير حسب النتيجة؛ تكامل مع منصات البناء؛ تقارير للقيادة؛ "
            "إطار عمل للانتقال من per-seat إلى قيمة مُنجَزة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «تدقيق تسعير وكلاء + خطة اعتمادات» في 10–14 يومًا "
            "بـ680–5440 دولار للشركات التي تبيع أتمتة B2B في الخليج ومصر والمغرب."
        ),
        "money_title": "💡 كيف تربح من Paid Adaptive Credits Arabic؟",
        "money": [
            "<strong>تدقيق اقتصاد وكلاء + تصميم اعتمادات وتسعير:</strong> 10–14 يومًا — 680–5440 دولار/عميل.",
            "<strong>متابعة هامش وتحسين تسعير شهريًا:</strong> — 170–680 دولار/عميل/شهر.",
            "<strong>ورشة «من اشتراك المقاعد إلى دخل الوكيل»:</strong> — 42–168 دولار/مقعد.",
            "<strong>قوالب حاسبات ROI للوكلاء (قطاعات محددة):</strong> — 55–220 دولار/قطاع.",
        ],
        "tags": ["Paid", "Adaptive Credits", "Monetization", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "InFlow Agent Payments Arabic: وكلاء يدفعون ويُفعّلون الخدمات بأنفسهم — "
            "تجارة وكيلية بلا انقطاع!"
        ),
        "lead": (
            "«الوكيل اختار أفضل استضافة — ثم توقف عند صفحة الدفع». في 4 ديسمبر 2025، "
            "أطلقت <strong>InFlow</strong> <strong>InFlow Agent Payments Arabic</strong>: "
            "نظام مدفوعات مبني لـ<strong>التجارة الوكيلية</strong> يسمح للوكيل بالتسجيل "
            "والدفع ضمن سياسات مُوافَق عليها، بينما تمنح المنصات الرقمية قناة جديدة "
            "لتحصيل الإيراد من «عميل من نوع وكيل». الهوية وتفاصيل الدفع المخزّنة "
            "بموافقة بشرية عند الحاجة فقط — مثل معاملات عالية القيمة أو مورد جديد — "
            "فلا تُفسد الأتمتة كل مرة يحتاج فيها الوكيل اشتراك SaaS أو API مدفوع."
        ),
        "why": (
            "لماذا يهمّك: يُغلق ثغرة إيرادات ضخمة حيث تتعطل المسارات عند بوابة الدفع؛ "
            "مثالي لأدوات تطوير الويب والبيانات التي تُوفّر خدمات طرف ثالث؛ يقلّل أخطاء "
            "النسخ اليدوي للبطاقات؛ فرصة لوكالات تبيع «حزمة وكيل يشتري بنفسه»؛ يكمّل "
            "من يبني وكلاء على Cursor أو منصات بناء أخرى."
        ),
        "caps": (
            "القدرات الأساسية: onboarding للوكلاء؛ دفع ضمن سياسة؛ حسابات لدى مزودي "
            "خدمة؛ مراجعة بشرية اختيارية؛ تفعيل فوري للخدمات؛ بنية للمنصات التي تريد "
            "عميلًا وكيليًا جديدًا."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «مسار وكيل + InFlow + سياسات دفع» للشركات الناشئة "
            "في التصميم والتطوير — 560–4480 دولار للتطبيق الأول + 140–560 دولار/شهر "
            "للمراقبة."
        ),
        "money_title": "💡 كيف تربح من InFlow Agent Payments Arabic؟",
        "money": [
            "<strong>تكامل InFlow في منتج وكيل + سياسات موافقة:</strong> 12–20 يومًا — 560–4480 دولار/عميل.",
            "<strong>مراقبة معاملات وكلاء وتحديث سياسات شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>ندوة «عندما يصبح الوكيل عميلًا يدفع»:</strong> — 38–152 دولار/مقعد.",
            "<strong>قائمة تحقق امتثال للمدفوعات الوكيلية (MENA):</strong> — 45–180 دولار.",
        ],
        "tags": ["InFlow", "Agent Commerce", "Payments", "Automation", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "MuleRun Creator Studio Arabic: من الفكرة إلى وكيل مُدرّ للدخل — بناء، "
            "تشغيل، وتوزيع على عدة قنوات!"
        ),
        "lead": (
            "«الديمو رائع — لكن لا أحد يعرف كيف يبيعه أو يشغّله على مدار الساعة». "
            "في 24 ديسمبر 2025، أعلنت <strong>MuleRun</strong> عن "
            "<strong>MuleRun Creator Studio Arabic</strong>: أول منصة عالمية تركّز على "
            "مساعدة المبدعين على بناء ونشر و<strong>تحقيق الدخل من الوكلاء</strong> على "
            "نطاق واسع. ثلاث خطوات: تسجيل، رفع الكود، وصقل التجاري مع الفريق — "
            "للوكلاء المبنية بـADK أو LangGraph أو n8n أو Flowise أو تطبيقات مستقلة. "
            "الاستخدام من نماذج لغوية متعددة يُقاس ويُسوّى عبر نظام اقتصادي موحّد، "
            "والنشر يصل إلى <strong>iPhone Siri</strong> و<strong>Discord</strong> "
            "و<strong>Telegram</strong> مع تشغيل عالمي وزمن بدء تحت ثلاث ثوانٍ."
        ),
        "why": (
            "لماذا يهمّك: يُختصر مسار «تجربة → منتج → إيراد» الذي يعاني منه معظم "
            "مبدعي الوكلاء العرب؛ أدوات تقييم تجارية تدفعك بعيدًا عن العروض التوضيحية؛ "
            "مولّد وكلاء باللغة الطبيعية قادم يُخفض حاجز البرمجة؛ فرصة لمن يملك خبرة "
            "قطاعية (قانون، تسويق، محاسبة) ويريد بيع وكيل مغلّف؛ يكمّل مستشارين لا "
            "يريدون بنية تحتية خاصة."
        ),
        "caps": (
            "القدرات الأساسية: Creator Studio؛ تسعير وإيراد؛ تشغيل 24/7؛ نماذج متعددة "
            "ضمن منصة واحدة؛ تقييم تجاري؛ توزيع متعدد القنوات؛ Agent Builder "
            "باللغة الطبيعية (قريبًا)."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «وكيل قطاعي عربي على MuleRun» — من الفكرة إلى "
            "إطلاق مدفوع في 14–21 يومًا بـ720–5760 دولار + 10–25٪ مشاركة في الإيراد "
            "أو 180–720 دولار/شهر للصيانة."
        ),
        "money_title": "💡 كيف تربح من MuleRun Creator Studio Arabic؟",
        "money": [
            "<strong>وكيل قطاعي من الصفر إلى إطلاق مدفوع على MuleRun:</strong> 14–21 يومًا — 720–5760 دولار/منتج.",
            "<strong>صيانة وتحديث أسعار وقنوات توزيع شهريًا:</strong> — 180–720 دولار/منتج/شهر.",
            "<strong>حزمة «ثلاث وكلاء جاهزة» (تسويق، تقارير، دعم):</strong> — 1500–6000 دولار/حزمة.",
            "<strong>دورة «ابنِ وكيلًا واربح من أول عميل»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["MuleRun", "Creator Studio", "Agent Marketplace", "Monetization", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "SerenAI Pay-Per-Call Arabic: ميكرو-دفعات لكل استدعاء وكيل — حوّل MongoDB "
            "أو API إلى أصل مُدرّ!"
        ),
        "lead": (
            "«80٪ من الحمل الجديد على قواعد البيانات من وكلاء — ولا سطر فوترة لهم». "
            "في ديسمبر 2025، انضمت <strong>SerenAI</strong> إلى برنامج MongoDB للشركات "
            "الناشئة مع <strong>SerenAI Pay-Per-Call Arabic</strong>: بنية تحتية لتحصيل "
            "الوصول عبر <strong>دفع لكل استدعاء</strong> (نحو 0.0001–0.01 دولار للنداء) "
            "مع هوية وكيل (KYA) وتسوية فورية، دون نقل بياناتك من MongoDB الحالي. "
            "السوق يعرض بالفعل بيانات حكومية ومؤشرات مالية واتجاهات بحث — والناشر يحتفظ "
            "بإيراداته أثناء مرحلة النمو. التكامل مع عملاء MCP مثل Claude Desktop وCursor "
            "يُعني أن مطوري الوكلاء يدفعون عند الاستخدام لا باشتراك شهري ثقيل."
        ),
        "why": (
            "لماذا يهمّك: يحل مشكلة الاشتراكات التي لا تناسب أنماط استعلام الوكلاء "
            "المتقلبة؛ يحوّل مجموعات بيانات محلية أو APIs إلى منتج للاقتصاد الوكيلي؛ "
            "فرصة لشركات بيانات في المنطقة العربية (تمويل، عقارات، لوجستيات)؛ يكمّل "
            "مستشارين يبنون طبقة MCP فوق بيانات العميل؛ يتماشى مع إعادة هيكلة قواعد "
            "البيانات لأحمال الذكاء الاصطناعي."
        ),
        "caps": (
            "القدرات الأساسية: pay-per-call؛ x402 micropayments؛ Know Your Agent؛ "
            "تسوية USDC على Base؛ بوابة لقواعد البيانات؛ MCP؛ بدون هجرة إجبارية؛ "
            "سوق ناشرين حي."
        ),
        "creators": (
            "للمبدعين العرب: عرض «بوابة بيانات وكيلية» — طبقة SerenAI فوق API أو نسخة "
            "قراءة من MongoDB للعميل خلال 10–16 يومًا بـ640–5120 دولار + حصة من الإيراد "
            "أو 160–640 دولار/شهر للتشغيل."
        ),
        "money_title": "💡 كيف تربح من SerenAI Pay-Per-Call Arabic؟",
        "money": [
            "<strong>بوابة pay-per-call لـ API أو قاعدة بيانات العميل:</strong> 10–16 يومًا — 640–5120 دولار/عميل.",
            "<strong>إدارة تسعير ومراقبة وكلاء شهريًا:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «بع بياناتك للوكلاء لا للبشر فقط»:</strong> — 40–160 دولار/مقعد.",
            "<strong>حزمة امتثال KYA وتوثيق للناشرين:</strong> — 50–200 دولار.",
        ],
        "tags": ["SerenAI", "Pay-Per-Call", "MongoDB", "x402", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 14 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 14 ديسمبر 2026</span>
        <span>🌃 12 منتصف الليل (UTC)</span>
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
          📰 #{EDITION_NUM} — 14 ديسمبر 2026 — 12 منتصف الليل (UTC)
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