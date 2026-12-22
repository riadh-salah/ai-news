#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 369-22-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 369
FILE_STEM = f"{EDITION_NUM}-22-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"

TOPICS = (
    "Anthropic Claude for Chrome Arabic · Microsoft Copilot Agent Dashboard Arabic · "
    "Google Stitch Gemini 3 Arabic · Google Gemini 3 Deep Think Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Anthropic Claude for Chrome Arabic الذي يُنفّذ نقراتك ونماذجك عبر التبويبات "
    "بينما تُسجّل سير عملك وتختبر الشيفرة بأمر /chrome، إلى Microsoft Copilot Agent "
    "Dashboard Arabic الذي يُجمع اعتماد الوكلاء واستهلاك الرصيد في لوحة واحدة "
    "للإدارة، ومن Google Stitch Gemini 3 Arabic الذي يُحوّل الفكرة إلى واجهة "
    "وتجميع شاشات في نموذج أولي تفاعلي بكود قابل للتصدير، إلى Google Gemini 3 "
    "Deep Think Arabic أقوى وضع تفكير لمهام الاستدلال العميق لمشتركي Ultra — "
    "أربع قصص مسائية في 22 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُشتعل مع "
    "بقية اليوم!"
)

HERO_SUB = (
    "مساء وكالات الأتمتة والمصممين ومسؤولي التحول الرقمي: اليوم المتصفّح صار "
    "مكتب عمل، وقياس الوكلاء صار شرطًا قبل توسيع الرخص، وتصميم التطبيقات لم يعد "
    "يتوقّف عند الصورة الثابتة بل يصل إلى نموذج يتحرك، والاستدلال الأعمق أصبح "
    "منتجًا فاخرًا لمن يبيع القرارات المعقدة. أربع أخبار عالمية بأسلوب عربي "
    "جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل "
    "انتهاء يومك."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Anthropic Claude for Chrome Arabic: امتداد المتصفّح يُنفّذ المهام نيابةً عنك "
            "— نقرات وتبويبات وتسجيل سير العمل وربط مع Claude Code!"
        ),
        "lead": (
            "«لدي عشرون تبويبًا ونموذج واحد لا يُرسل — وأنا أضيع الساعة». في "
            "19 ديسمبر 2025، فتحت <strong>Anthropic</strong> نسخة تجريبية مفتوحة من "
            "<strong>Anthropic Claude for Chrome Arabic</strong> لجميع مشتركي الخطط "
            "المدفوعة: امتداد <strong>Chrome</strong> يرى الصفحة ويُنقر ويكتب ويتنقّل "
            "بين التبويبات لتنفيذ سير عمل متعدد الخطوات — ملء نماذج، إدارة تقويم، "
            "ومهام روتينية دون نسخ ولصق لا نهائي. التكامل مع "
            "<strong>Claude Code</strong> يتيح أمر <strong>/chrome</strong> لاختبار "
            "الشيفرة مباشرة في المتصفّح، وميزة تسجيل سير العمل لتعليم "
            "<strong>Claude</strong> خطواتك، مع وضع تخطيط قادم يعرض الخطة قبل "
            "التنفيذ. قلّلت <strong>Anthropic</strong> نجاح هجمات حقن التعليمات من "
            "23.6٪ إلى 11.2٪، وهجمات المتصفّح إلى 0٪ على مجموعة التحدي. للوكالات "
            "العربية: بِع «مكتب أتمتة متصفح آمن» قبل أن تشتري كل عميل اشتراكات "
            "متفرقة."
        ),
        "why": (
            "لماذا يهمّك: فرق عمليات تُسرّع المشتريات والموارد البشرية؛ مستقلون "
            "يُديرون حسابات متعددة؛ مدربون يحتاجون أمثلة أتمتة مسجّلة."
        ),
        "caps": (
            "القدرات الأساسية: Chrome extension؛ نقر وكتابة؛ تبويبات متعددة؛ "
            "/chrome؛ تسجيل سير العمل؛ أمان حقن؛ 19 ديسمبر 2025؛ مدفوع؛ مناسب "
            "للأتمتة والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «أسبوع Claude Chrome» — تدقيق المهام + 5 سير "
            "عمل مسجّلة + تدريب — خلال 4–7 أيام بـ1500–6800 دولار لقسم 10–40 موظفًا."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude for Chrome Arabic؟",
        "money": [
            "<strong>تصميم وتشغيل سير أعمال متصفح آمن مع Claude Chrome:</strong> 4–7 أيام — 1500–6800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة الجلسات وتحديث السياسات الأمنية:</strong> — 260–1180 دولار/فريق/شهر.",
            "<strong>ورشة «أتمتة المكتب دون كسر الحوكمة» للإداريين:</strong> — 62–245 دولار/مقعد.",
            "<strong>مكتبة عربية لقوالب سير عمل مسجّلة (مشتريات، تقارير، CRM):</strong> — 48–190 دولار.",
        ],
        "tags": ["Anthropic", "Claude", "Chrome", "Automation", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Microsoft Copilot Agent Dashboard Arabic: لوحة مركزية لاعتماد الوكلاء "
            "— نشاط المستخدمين والردود ورصيد Copilot في مكان واحد!"
        ),
        "lead": (
            "«عشرون وكيلًا — ولا أحد يعرف أيّها يُستخدم فعلًا». في ديسمبر 2025، "
            "أطلقت <strong>Microsoft</strong> معاينة خاصة لـ "
            "<strong>Microsoft Copilot Agent Dashboard Arabic</strong> ضمن تحديثات "
            "تحليلات <strong>Copilot</strong> من <strong>Ignite 2025</strong>: "
            "لوحة مركزية تقيس اعتماد <strong>الوكلاء</strong> عبر المؤسسة — "
            "عدد الوكلاء النشطين، تفاعل المستخدمين، الردود، الاحتفاظ بالاستخدام، "
            "والمشاركات — مع إبراز الأفضل حسب المستخدمين والردود واستهلاك "
            "<strong>Copilot Credits</strong>. التدقيق في وكيل واحد يكشف أين "
            "تتراكم القيمة وأين تضيع الرخص. الإصدار الأول يدعم وكلاء "
            "<strong>Microsoft 365 Copilot</strong>، مع توسيع لاحق لأنواع أخرى؛ "
            "المعاينة العامة و<strong>الإتاحة العامة</strong> مخطّطة لأوائل 2026. "
            "لمستشاري التحول العرب: بِع «تقرير اعتماد وكلاء 28 يومًا» قبل تجديد "
            "عقود المئات من المقاعد."
        ),
        "why": (
            "لماذا يهمّك: مديرو تقنية يُبرّرون العائد على الاستثمار؛ متخصصو اعتماد "
            "الذكاء الاصطناعي يُرتّبون الأولويات؛ محللو بيانات يُصدّرون المقاييس "
            "لأنظمتهم."
        ),
        "caps": (
            "القدرات الأساسية: Agent Dashboard؛ اعتماد؛ تفاعل؛ Copilot Credits؛ "
            "تصدير بيانات؛ M365 Copilot؛ ديسمبر 2025؛ معاينة؛ مناسب للمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «لوحة وكلاء» — ربط لوحة + تقرير تنفيذي عربي "
            "+ خطة إيقاف الوكلاء الضعيفة — خلال 6–9 أيام بـ2200–9800 دولار لشركة "
            "200+ مقعد Copilot."
        ),
        "money_title": "💡 كيف تربح من Microsoft Copilot Agent Dashboard Arabic؟",
        "money": [
            "<strong>تنفيذ تقرير اعتماد وكلاء مع توصيات إعادة توزيع الرخص:</strong> 6–9 أيام — 2200–9800 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة المقاييس وتنبيهات انخفاض الاستخدام:</strong> — 380–1650 دولار/مؤسسة/شهر.",
            "<strong>ورشة «قراءة لوحة الوكلاء لمديري الأعمال»:</strong> — 70–285 دولار/مقعد.",
            "<strong>قوالب عربية لعرض تنفيذي شهري عن أداء الوكلاء:</strong> — 55–210 دولار.",
        ],
        "tags": ["Microsoft", "Copilot", "Agent Dashboard", "Analytics", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Stitch Gemini 3 Arabic: تصميم تطبيقات بالذكاء الاصطناعي "
            "— واجهات أدق وميزة Prototypes لربط الشاشات بنموذج يعمل!"
        ),
        "lead": (
            "«المصمم غائب — والعميل يريد شاشات غدًا». في 10 ديسمبر 2025، دمجت "
            "<strong>Google Labs</strong> نموذج <strong>Gemini 3</strong> في "
            "<strong>Google Stitch Gemini 3 Arabic</strong>، أداة تصميم تجريبية "
            "تُولّد واجهات أعلى جودة و<strong>تفكّر</strong> في التخطيط قبل الرسم "
            "عبر وكيل <strong>Thinking with Gemini 3 Pro</strong> — مناسب للتخطيطات "
            "المعقّدة و<strong>CSS</strong> الدقيق. ميزة <strong>Prototypes</strong> "
            "تربط الشاشات على اللوحة لتبني نموذجًا أوليًا تفاعليًا بمسارات "
            "مستخدم واضحة، ثم تُصدّر الكود لأي مساعد برمجة تفضّله. الاستخدام "
            "المجاني سخي للتجربة (نحو 350 توليدًا شهريًا في الوضع القياسي)، "
            "والنتائج قابلة للاستخدام التجاري دون ادّعاء من <strong>Google</strong> "
            "على التصميم. للوكالات العربية: بِع «من الفكرة إلى نموذج أولي في "
            "48 ساعة» لروّاد الأعمال والقطاعات غير التقنية."
        ),
        "why": (
            "لماذا يهمّك: مصممون يُسرّعون الاكتشاف؛ مطوّرون يستلمون كودًا جاهزًا؛ "
            "منتجون يُقيّمون التدفقات قبل البرمجة."
        ),
        "caps": (
            "القدرات الأساسية: Stitch؛ Gemini 3 Pro؛ Prototypes؛ كود قابل للتصدير؛ "
            "10 ديسمبر 2025؛ مجاني بحدود؛ تجاري؛ stitch.withgoogle.com؛ مناسب "
            "للوكالات."
        ),
        "creators": (
            "للمبدعين العرب: سباق تصميم «Stitch 48» — 6 شاشات + نموذج أولي + "
            "تسليم كود — خلال 2–4 أيام بـ1200–5600 دولار لشركة ناشئة أو تطبيق "
            "داخلي."
        ),
        "money_title": "💡 كيف تربح من Google Stitch Gemini 3 Arabic؟",
        "money": [
            "<strong>ورشة تصميم نموذج أولي Stitch من الفكرة إلى الكود:</strong> 2–4 أيام — 1200–5600 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث الشاشات وصيانة النماذج الأولية:</strong> — 240–1050 دولار/منتج/شهر.",
            "<strong>دورة «واجهات بلا فيجما أولًا» للمؤسسين غير التقنيين:</strong> — 45–185 دولار/مقعد.",
            "<strong>حزمة قوالب عربية لقطاعات (تعليم، عقارات، مطاعم):</strong> — 42–175 دولار.",
        ],
        "tags": ["Google", "Stitch", "Gemini 3", "Prototypes", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google Gemini 3 Deep Think Arabic: أقوى وضع تفكير — استدلال عميق "
            "للعلوم والاستراتيجية لمشتركي Google AI Ultra!"
        ),
        "lead": (
            "«السؤال يحتاج ساعتين تفكير — والنموذج السريع يُجيب في ثانية خاطئة». "
            "في ديسمبر 2025، أتاحت <strong>Google</strong> "
            "<strong>Google Gemini 3 Deep Think Arabic</strong> لمشتركي "
            "<strong>Google AI Ultra</strong>: وضع <strong>Deep Think</strong> "
            "المبني على <strong>Gemini 3</strong> للمسائل التي تتطلب تحليلًا "
            "متسلسلًا طويلاً — بحث علمي، تخطيط استراتيجي، مسائل رياضية "
            "معقّدة، ومراجعة حجج متعددة الجوانب قبل التوصية. يختلف عن الأوضاع "
            "السريعة بأنه يُخصّص وقتًا للاستدلال الداخلي ثم يُقدّم إجابة "
            "مُهيكلة أعمق، ما يجعله مناسبًا للباحثين وفرق الاستشارات والقادة "
            "الذين يدفعون مقابل <strong>قرار</strong> وليس مجرّد نص. للمستقلين "
            "العرب: بِع «جلسة Deep Think مدفوعة» مع مخرجات مراجَعة بشرية — "
            "تقرير استراتيجي أو مراجعة أدبيات — دون ادّعاء أن النموذج وحده "
            "يُغني عن الخبير."
        ),
        "why": (
            "لماذا يهمّك: مستشارون يُسرّعون أول مسودة عميقة؛ باحثون يختبرون "
            "فرضيات؛ مدربون يُظهرون الفرق بين السرعة والعمق."
        ),
        "caps": (
            "القدرات الأساسية: Deep Think؛ Gemini 3؛ Ultra؛ استدلال طويل؛ "
            "استراتيجية وبحث؛ ديسمبر 2025؛ متميز؛ مناسب للاستشارات والبحث."
        ),
        "creators": (
            "للمبدعين العرب: باقة «تقرير Ultra» — 3 جلسات Deep Think + تلخيص "
            "تنفيذي عربي + قائمة مراجع — خلال 5–7 أيام بـ1800–8200 دولار "
            "لقرار استثماري أو دراسة سوق."
        ),
        "money_title": "💡 كيف تربح من Google Gemini 3 Deep Think Arabic؟",
        "money": [
            "<strong>تقرير استراتيجي بجلسات Deep Think مع مراجعة خبير:</strong> 5–7 أيام — 1800–8200 دولار/مشروع.",
            "<strong>اشتراك شهري: بنك أسئلة عميقة ومراجعات دورية للفرق القيادية:</strong> — 320–1450 دولار/مؤسسة/شهر.",
            "<strong>ورشة «متى تستخدم Deep Think لا Flash» للمحللين:</strong> — 58–235 دولار/مقعد.",
            "<strong>قوالب عربية لمذكرة قرار بعد جلسة Ultra:</strong> — 40–165 دولار.",
        ],
        "tags": ["Google", "Gemini 3", "Deep Think", "Ultra", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 22 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 22 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 22 ديسمبر 2026 — 04 مساءً (UTC)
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
    readme = ROOT / "README.md"
    new = f"news/{FILE_STEM}.html"
    encoded = FILE_STEM.replace(" ", "%20")
    content = readme.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/{encoded}.html) — أحدث إصدار #{EDITION_NUM} ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if FILE_STEM in line:
                print(f"README already points to latest: {readme}")
                return
            lines[i] = new_line
            break
    else:
        raise SystemExit("ERROR: could not find README latest edition line")
    with open(readme, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Written: {readme}")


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
        raise SystemExit(
            f"ERROR: expected 4 articles, found {text.count('class=\"article\"')}"
        )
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