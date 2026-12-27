#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 383-27-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 383
FILE_STEM = f"{EDITION_NUM}-27-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Gemini 3 Flash Arabic · Google Interactions API Deep Research Arabic · "
    "Google Workspace Studio Arabic · Google A2UI Open Source Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Gemini 3 Flash Arabic حيث يصبح ذكاء الحدود السريع هو الافتراضي في تطبيق "
    "Gemini وبحث Google، إلى Google Interactions API Deep Research Arabic الذي "
    "يُدخل وكيل البحث العميق إلى تطبيقاتك عبر نقطة REST واحدة، ومن Google "
    "Workspace Studio Arabic الذي يجعل كل موظّف يبني وكلاء دون كود على Gemini 3، "
    "إلى Google A2UI Open Source Arabic حيث الوكيل يُركّب واجهات من كتالوج "
    "الودجات لا محادثة لا تنتهي — أربع قصص صباحية في 27 ديسمبر 2026 لمن يريد "
    "أدوات عالمية ودخلًا يُضيء أول ساعات يوم الأحد!"
)

HERO_SUB = (
    "صباح روّاد الوكالات ومديري العمليات والمطوّرين: السرعة أصبحت عقلًا حدوديًا، "
    "والبحث أصبح وكيلًا مضمّنًا، والمكتب أصبح مصنع وكلاء بلا لغة برمجة، "
    "والواجهة أصبحت مخرجًا ديناميكيًا للوكيل. أربع أخبار عالمية بأسلوب عربي "
    "جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Gemini 3 Flash Arabic: ذكاء حدودي بسرعة البرق — "
            "النموذج الافتراضي في Gemini ووضع AI في البحث عالميًا!"
        ),
        "lead": (
            "«نريد استجابة فورية دون التضحية بالتفكير — والفاتورة كانت تحرق الميزانية». "
            "في ديسمبر 2025، أعلنت <strong>Google</strong> عن <strong>Gemini 3 Flash</strong> "
            "وأطلقته كنموذج افتراضي في <strong>تطبيق Gemini</strong> و<strong>وضع AI</strong> "
            "في <strong>Google Search</strong>، مع توسّع عالمي سريع لمطوّري "
            "<strong>API</strong> ومنصّة <strong>Antigravity</strong> وعملاء "
            "<strong>Vertex AI</strong>. النموذج يجمع سرعة فئات Flash مع تحسين "
            "واضح في الاستدلال لمهام يومية — من تلخيص عقود إلى ترتيب بريد — "
            "مع تكلفة تشغيل أقل من نماذج Pro الكاملة. للشركات العربية التي تخدم "
            "عملاء تجزئة وتعليم ودعم فني: أصبح بإمكانك بناء منتج «مساعد سريع» "
            "على نفس العقل الذي يراه المستخدم في Gemini، دون فجوة تجربة بين "
            "الاستهلاك والتضمين."
        ),
        "why": (
            "لماذا يهمّك: يخفّض زمن الاستجابة ويزيد رضا المستخدمين؛ يُبسّط "
            "ترقية النماذج في المنتج؛ يُوحّد مسار Gemini للمستهلك والمؤسسة؛ "
            "يفتح باقات دعم وتخصيص للأسواق العربية؛ يكمّل Deep Research "
            "بوكيل سريع للأسئلة القصيرة."
        ),
        "caps": (
            "القدرات الأساسية: Gemini 3 Flash؛ افتراضي في التطبيق والبحث؛ "
            "استدلال محسّن؛ تكلفة منخفضة؛ Vertex AI؛ Antigravity؛ API؛ "
            "ديسمبر 2025؛ توسّع عالمي؛ مهام يومية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مساعد Gemini Flash للقطاع» — برومبتات، "
            "حوكمة، ولوحة مراقبة تكلفة — خلال 5–7 أيام بـ950–3800 دولار "
            "لوكالة تقنية أو جهة تعليمية."
        ),
        "money_title": "💡 كيف تربح من Gemini 3 Flash Arabic؟",
        "money": [
            "<strong>تهيئة مساعد Flash لعلامة تجارية (API + واجهة):</strong> 5–7 أيام — 950–3800 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة استخدام وتبديل نماذج:</strong> — 200–800 دولار/شهر.",
            "<strong>مكتبة 30 قالب مهمة (دعم، تسويق، تقارير):</strong> — 45–180 دولار.",
            "<strong>ورشة «من Gemini التطبيق إلى منتجك»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Google", "Gemini 3 Flash", "Vertex AI", "Search", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Interactions API Deep Research Arabic: نقطة /interactions واحدة "
            "— وكيل بحث عميق بحالة على الخادم ودعم MCP!"
        ),
        "lead": (
            "«العميل يريد تقريرًا عن السوق السعودي — والوكيل يتوقف بعد ثلاث صفحات». "
            "في 11 ديسمبر 2025، أطلقت <strong>Google</strong> <strong>Interactions API</strong> "
            "في معاينة عامة عبر <strong>Gemini API</strong> في <strong>Google AI Studio</strong>: "
            "واجهة موحّدة للنماذج مثل <strong>Gemini 3 Pro</strong> وللوكلاء مثل "
            "<strong>Gemini Deep Research</strong>. الـAPI يدير سياقًا معقّدًا — رسائل، "
            "تفكير، استدعاءات أدوات — مع <strong>حالة اختيارية على الخادم</strong> "
            "لتقليل أخطاء إدارة السجل، وتنفيذ في الخلفية للمهام الطويلة، "
            "ودعم <strong>أدوات MCP عن بُعد</strong>. نسخة Deep Research الجديدة "
            "حققت نتائج متقدّمة على اختبارات مثل <strong>Humanity's Last Exam</strong> "
            "و<strong>DeepSearchQA</strong> المفتوح المصدر. لمكاتب الاستشارات والبحث "
            "في المنطقة: يمكنك بيع «تقرير أسبوعي آلي» داخل بوابة العميل دون بناء "
            "حلقة بحث من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يقلّل هندسة السياق؛ يُسرّع نشر وكلاء بحث؛ يُكامل MCP "
            "مع مصادر داخلية؛ يفتح منتجات تقارير مدفوعة؛ يُكمّل generateContent "
            "للإنتاج الثقيل تدريجيًا."
        ),
        "caps": (
            "القدرات الأساسية: Interactions API؛ /interactions؛ Deep Research؛ "
            "حالة خادم؛ خلفية؛ MCP؛ Gemini 3 Pro؛ DeepSearchQA؛ 11 ديسمبر 2025؛ "
            "معاينة عامة؛ AI Studio."
        ),
        "creators": (
            "للمبدعين العرب: بوابة «بحث مؤسسي» — Deep Research + فلاتر قطاع + "
            "تصدير PDF بعلامة العميل — خلال 14–21 يومًا بـ2400–9600 دولار "
            "لمكتب استشارات أو بنك أبحاث."
        ),
        "money_title": "💡 كيف تربح من Google Interactions API Deep Research Arabic؟",
        "money": [
            "<strong>تكامل Deep Research في بوابة عميل:</strong> 14–21 يومًا — 2400–9600 دولار/مشروع.",
            "<strong>اشتراك شهري: تقارير مجدولة + مراجعة بشرية:</strong> — 500–2000 دولار/شهر.",
            "<strong>قوالب أسئلة بحث لقطاعات (طاقة، سياحة، تقنية):</strong> — 70–280 دولار.",
            "<strong>تدريب فرق R&amp;D على Interactions API:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Google", "Interactions API", "Deep Research", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Workspace Studio Arabic: توفّر عام لوكلاء Gemini 3 — "
            "صفِّ بوصف طبيعي ما تريد أتمتته في Gmail وChat وDrive!"
        ),
        "lead": (
            "«قسم المشتريات يريد أتمتة الفواتير — وIT مشغول بثلاث منصات RPA». "
            "في 3 ديسمبر 2025، أعلنت <strong>Google</strong> التوفّر العام (<strong>GA</strong>) "
            "لـ<strong>Google Workspace Studio</strong> — مكان تصميم وإدارة ومشاركة "
            "وكلاء الذكاء الاصطناعي داخل <strong>Workspace</strong>، مدعومًا باستدلال "
            "<strong>Gemini 3</strong> وفهم متعدد الوسائط. الفرق تبني وكلاء في دقائق: "
            "من قالب جاهز أو بوصف مثل «إذا احتوى البريد سؤالًا لي، ضع تسمية "
            "للردّ وأرسل تنبيهًا في Chat» — والوكيل يستخرج بنود عمل وفواتير "
            "من المرفقات. المشاركة كملفات <strong>Drive</strong>. للمؤسسات العربية "
            "على Workspace: هذا مسار دخل للاستشارات التشغيلية دون منافسة مباشرة "
            "مع فرق البرمجة — الوكيل يُبنى من صاحب المشكلة."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع أتمتة العمليات؛ يقلّل اعتماد RPA التقليدي؛ "
            "يفتح تدريبًا وتصميم وكلاء كخدمة؛ يُناسب قطاعات منظّمة (تعليم، "
            "صحة إدارية)؛ يُكمّل Copilot عبر من يستخدم Google."
        ),
        "caps": (
            "القدرات الأساسية: Workspace Studio؛ GA؛ Gemini 3؛ وصف طبيعي؛ "
            "Gmail؛ Chat؛ Drive؛ قوالب؛ مشاركة فريق؛ 3 ديسمبر 2025؛ "
            "أتمتة معقّدة؛ بدون كود."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «10 وكلاء جاهزة للمكتب» (موارد بشرية، مبيعات، "
            "دعم) — تثبيت + تدريب يوم واحد — خلال 8–12 يومًا بـ1600–6400 دولار "
            "لشركة خدمات أو مجموعة تعليمية."
        ),
        "money_title": "💡 كيف تربح من Google Workspace Studio Arabic؟",
        "money": [
            "<strong>تصميم وتسليم 5–10 وكلاء Workspace لعميل:</strong> 8–12 يومًا — 1600–6400 دولار/عميل.",
            "<strong>اشتراك شهري: صيانة وكلاء وتحسين برومبتات:</strong> — 350–1400 دولار/شهر.",
            "<strong>دليل وكلاء قطاعي (عربي) مع فيديوهات قصيرة:</strong> — 80–320 دولار.",
            "<strong>يوم عمليات: أتمتة ورشة لفرق غير تقنية:</strong> — 500–2000 دولار/يوم.",
        ],
        "tags": ["Google", "Workspace Studio", "Gemini 3", "Automation", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google A2UI Open Source Arabic: الوكيل يبني واجهة من الودجات — "
            "حجز مطعم أو نموذج طلب يظهر فورًا لا حوارًا متكررًا!"
        ),
        "lead": (
            "«اسأل العميل عن التاريخ خمس مرات في المحادثة — وفقد الطلب». "
            "في ديسمبر 2025، أعلنت <strong>Google</strong> عن مشروع <strong>A2UI</strong> "
            "مفتوح المصدر: أداة تولّد واجهات سياقية حسب حاجة المحادثة. النموذج "
            "اللغوي يُركّب شاشة من <strong>كتالوج ودجات</strong> — حقول تاريخ، "
            "عدد أشخاص، قيود غذائية — بدل تبادل رسائل طويل. الفكرة: «واجهة جميلة "
            "وسهلة للمهمة بالضبط الآن»، قابلة للتضمين في تطبيقات الوكلاء والدردشة. "
            "لروّاد المنتج في الخليج وشمال أفريقيا: A2UI يفتح منتجات وكيل + واجهة "
            "ديناميكية (سياحة، عقارات، مواعيد طبية إدارية) مع تمييز تجاري واضح "
            "عن شات بوت نصي فقط."
        ),
        "why": (
            "لماذا يهمّك: يُحسّن التحويل في الحجوزات والطلبات؛ يقلّل أخطاء إدخال "
            "البيانات؛ يُكمّل MCP بواجهة مرئية؛ مفتوح المصدر يُسهّل التخصيص؛ "
            "فرصة UI/UX للوكلاء كسوق مستقل."
        ),
        "caps": (
            "القدرات الأساسية: A2UI؛ مفتوح المصدر؛ ودجات؛ واجهة سياقية؛ "
            "وكلاء؛ محادثة؛ حجز ونماذج؛ ديسمبر 2025؛ Google؛ تكامل تطبيقات."
        ),
        "creators": (
            "للمبدعين العرب: منتج «وكيل حجز» لقطاع (مطاعم، عيادات، فعاليات) — "
            "A2UI + دفع محلي — خلال 10–16 يومًا بـ2000–8000 دولار لشركة ناشئة "
            "أو سلسلة تجزئة."
        ),
        "money_title": "💡 كيف تربح من Google A2UI Open Source Arabic؟",
        "money": [
            "<strong>وكيل حجز/طلب بواجهة A2UI مخصّصة:</strong> 10–16 يومًا — 2000–8000 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث ودجات وتصميم مواسم:</strong> — 300–1200 دولار/شهر.",
            "<strong>مكتبة 15 ودجة عربية (RTL) جاهزة:</strong> — 55–220 دولار.",
            "<strong>ورشة تصميم وكلاء بواجهات ديناميكية:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Google", "A2UI", "Open Source", "Agents", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 27 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 27 ديسمبر 2026</span>
        <span>☀️ 08 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 27 ديسمبر 2026 — 08 صباحًا (UTC)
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