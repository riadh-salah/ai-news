#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 371-23-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 371
FILE_STEM = f"{EDITION_NUM}-23-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Amazon Nova Act Arabic · Amazon Nova Forge Arabic · "
    "Perplexity Actionable Answers Arabic · Meta SAM Audio Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Amazon Nova Act Arabic الذي يُحقّق نحو 90٪ موثوقية في أتمتة واجهات "
    "المتصفّح — نماذج، بحث، وحجوزات — إلى Amazon Nova Forge Arabic الذي "
    "يفتح «تدريبًا مفتوحًا» لبناء نماذج Nova مخصّصة ببيانات مؤسستك، ومن "
    "Perplexity Actionable Answers Arabic الذي يقفز بك من الإجابة إلى الموقع "
    "المناسب دون نسخ روابط، إلى Meta SAM Audio Arabic الذي يفصل أي صوت من "
    "الفوضى الصوتية بإشارة نصية أو بصرية أو زمنية — أربع قصص صباحية في "
    "23 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُوقِظ الفرص مع أول ضوء!"
)

HERO_SUB = (
    "صباح مهندسي الوكلاء وصنّاع المحتوى والتجار الذكيين: اليوم المتصفّح "
    "أصبح خط إنتاج لا تجربة جانبية، والنماذج الخاصة لم تعد حكرًا على عمالقة "
    "السحابة وحدها، والبحث الذكي صار جسرًا نحو القرار لا قائمة روابط، "
    "والصوت المنقى صار مادة أولى للبودكاست والإعلان والتعليم. أربع أخبار "
    "عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني "
    "إلى عرض خدمة قبل اجتماعك التالي."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Amazon Nova Act Arabic: وكلاء متصفّح بموثوقية مؤسسية "
            "— نماذج، استخراج بيانات، حجز، واختبار واجهات بنسبة نجاح تقترب من 90٪!"
        ),
        "lead": (
            "«الوكيل نقر زر الحجز الخطأ ثلاث مرات — والعميل فقد الثقة». في "
            "ديسمبر 2025، أتاحت <strong>AWS</strong> خدمة "
            "<strong>Amazon Nova Act Arabic</strong> للاستخدام العام ضمن "
            "عائلة <strong>Amazon Nova</strong>: منصة لبناء وكلاء ذكاء يُؤتمتون "
            "مهام واجهة المستخدم داخل المتصفّح — ملء نماذج، بحث واستخراج، "
            "تسوق وحجز، واختبار ضمان الجودة — مع موثوقية تجاوزت "
            "<strong>90٪</strong> لدى عملاء تجريبيين في بيئات مؤسسية. "
            "يُكمّل <strong>Nova Act</strong> نماذج "
            "<strong>Nova 2</strong> للاستدلال والمحادثة، ويتكامل مع "
            "<strong>Amazon Bedrock</strong> وخطوط CI/CD الحديثة. للوكالات "
            "العربية: بِع «مكتب أتمتة واجهات آمن» قبل أن يشتري كل عميل "
            "اشتراكات متفرقة دون قياس نجاح المهام."
        ),
        "why": (
            "لماذا يهمّك: فرق عمليات تُسرّع المشتريات والموارد البشرية؛ "
            "مختبرو برمجيات يُشغّلون سيناريوهات QA متكررة؛ تجار يحتاجون "
            "تتبع أسعار دون برمجة كاملة."
        ),
        "caps": (
            "القدرات الأساسية: Nova Act؛ أتمتة UI؛ متصفّح؛ نماذج وحجز؛ "
            "استخراج؛ QA؛ 90٪ موثوقية؛ GA ديسمبر 2025؛ Bedrock؛ مناسب "
            "للمؤسسات والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «أسبوع Nova Act» — تدقيق المهام + 6 سير "
            "عمل مسجّلة + تدريب — خلال 5–9 أيام بـ1700–7400 دولار لقسم "
            "10–35 موظفًا."
        ),
        "money_title": "💡 كيف تربح من Amazon Nova Act Arabic؟",
        "money": [
            "<strong>تصميم ونشر وكلاء Nova Act لسير عمل المتصفّح:</strong> 5–9 أيام — 1700–7400 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة نجاح المهام وتحديث المسارات:</strong> — 300–1320 دولار/فريق/شهر.",
            "<strong>ورشة «متى أؤتمت الواجهة ومتى أبقى على API»:</strong> — 58–235 دولار/مقعد.",
            "<strong>قوالب عربية لمهام (مشتريات، موارد بشرية، حجز سفر):</strong> — 48–185 دولار.",
        ],
        "tags": ["AWS", "Nova Act", "Agents", "Browser", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Amazon Nova Forge Arabic: ابنِ نموذج Nova خاصًا "
            "— تدريب مفتوح يُحقن بياناتك المؤسسية منذ مراحل التدريب الأولى!"
        ),
        "lead": (
            "«نموذج عام يفهم السوق الأمريكي — لا يعرف مصطلحاتنا التنظيمية». "
            "في <strong>AWS re:Invent 2025</strong>، أعلنت <strong>Amazon</strong> "
            "عن <strong>Amazon Nova Forge Arabic</strong> كبرنامج "
            "<strong>تدريب مفتوح</strong> يسمح للمؤسسات ببناء متغيّرات "
            "مخصّصة من عائلة <strong>Nova</strong> عبر إدخال بياناتها "
            "الخاصة مبكرًا في دورة التدريب — وليس مجرد ضبط لاحق على "
            "نموذج جاهز. يستهدف القطاعات المنظّمة والمالية والطاقة "
            "والرعاية الصحية التي تحتاج دقة مصطلحات وسياسات داخلية، "
            "مع الحفاظ على توازن السعر والأداء الذي تُركز عليه نماذج "
            "<strong>Nova 2 Lite</strong> و<strong>Sonic</strong> و"
            "<strong>Omni</strong>. جنبًا إلى جنب مع تخصيص بدون خوادم في "
            "<strong>SageMaker AI</strong>، يصبح لديك مسار من البيانات إلى "
            "نموذج قابل للنشر. للمستشارين العرب: بِع «خريطة نموذج Forge 60 "
            "يومًا» قبل استثمار الضخّ بلا حوكمة بيانات."
        ),
        "why": (
            "لماذا يهمّك: قادة بيانات يُبررون الاستثمار؛ فرق امتثال "
            "يُراجعون مصدر التدريب؛ مطوّرون يربطون النموذج بـ Bedrock."
        ),
        "caps": (
            "القدرات الأساسية: Nova Forge؛ تدريب مفتوح؛ Nova 2؛ بيانات "
            "خاصة؛ SageMaker؛ Bedrock؛ re:Invent 2025؛ مناسب للقطاعات "
            "المنظّمة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «نموذج قطاعي على Forge» — جرد بيانات + "
            "سياسة + مسار نشر — خلال 14–21 يومًا بـ3200–14500 دولار لمؤسسة "
            "متوسطة."
        ),
        "money_title": "💡 كيف تربح من Amazon Nova Forge Arabic؟",
        "money": [
            "<strong>تقييم جدوى وبناء نموذج Nova Forge مخصّص:</strong> 14–21 يومًا — 3200–14500 دولار/عميل.",
            "<strong>اشتراك ربع سنوي: مراجعة أداء النموذج وتحديث البيانات:</strong> — 480–2100 دولار/ربع.",
            "<strong>ورشة «قراءة عقد Forge والالتزامات» للقانونيين:</strong> — 85–340 دولار/مقعد.",
            "<strong>قوالب عربية لتصنيف البيانات قبل التدريب:</strong> — 60–225 دولار.",
        ],
        "tags": ["AWS", "Nova Forge", "Fine-tuning", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Perplexity Actionable Answers Arabic: من الإجابة إلى الإجراء "
            "— انتقال مباشر إلى مواقع الأدوات والدورات والمتاجر بعد البحث!"
        ),
        "lead": (
            "«أخيرًا فهمت أي أداة أناسبني — ثم أضعت عشر دقائق أبحث عن "
            "الرابط الصحيح». في 11 ديسمبر 2025، أطلقت "
            "<strong>Perplexity</strong> ميزة "
            "<strong>Perplexity Actionable Answers Arabic</strong> ضمن "
            "تحديثها: بعد الأسئلة البحثية عن الأدوات والتطبيقات والشركات، "
            "تستطيع الانتقال إلى المواقع المعنية مباشرة من الإجابة — جسر "
            "بين جمع المعلومات والتنفيذ. تعمل على الويب و<strong>iOS</strong> "
            "ومتصفح <strong>Comet</strong> في الولايات المتحدة، إلى جانب "
            "إتاحة <strong>GPT-5.2</strong> و<strong>Seedream 4.5</strong> "
            "لمشتركي Pro وMax. للمسوّقين والمنصّات العربية: بِع «حزم "
            "اكتشاف أدوات» يبدأ العميل بها في Perplexity وينتهي بعرضك "
            "المهيكل."
        ),
        "why": (
            "لماذا يهمّك: رواد أعمال يقارنون حلولًا بسرعة؛ مدربون يوجّهون "
            "المتعلمين لمصادر موثوقة؛ مسوّقو منتجات يحتاجون ظهورًا في "
            "نتائج قرارية."
        ),
        "caps": (
            "القدرات الأساسية: Actionable Answers؛ روابط مباشرة؛ Comet؛ "
            "GPT-5.2؛ 11 ديسمبر 2025؛ بحث أدوات؛ مناسب للتجارة والتعليم."
        ),
        "creators": (
            "للمبدعين العرب: باقة «رحلة قرار أسبوعية» — 12 طلب بحث جاهز + "
            "دليل مقارنة عربي — خلال 3–5 أيام بـ950–4100 دولار لشركة ناشئة "
            "أو فريق مبيعات."
        ),
        "money_title": "💡 كيف تربح من Perplexity Actionable Answers Arabic؟",
        "money": [
            "<strong>تصميم رحلات بحث وعروض مقارنة عبر Perplexity:</strong> 3–5 أيام — 950–4100 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث قوائم أدوات ومراقبة ظهور العلامة:</strong> — 260–1150 دولار/شهر.",
            "<strong>ورشة «من السؤال إلى الشراء الذكي» للتجار:</strong> — 52–210 دولار/مقعد.",
            "<strong>حزمة طلبات عربية جاهزة (SaaS، تعليم، توظيف):</strong> — 42–170 دولار.",
        ],
        "tags": ["Perplexity", "Search", "Comet", "GPT-5.2", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Meta SAM Audio Arabic: افصل أي صوت بطلب نصي أو بصري "
            "— نموذج موحّد لتنقية الكلام والموسيقى والمؤثرات من المزيج!"
        ),
        "lead": (
            "«التسجيل رائع — لكن ضجيج الشارع قتل الحلقة». في 16 ديسمبر "
            "2025، أعلنت <strong>Meta</strong> عن "
            "<strong>Meta SAM Audio Arabic</strong>، امتدادًا لعائلة "
            "<strong>Segment Anything</strong> نحو الصوت: نموذج موحّد "
            "يفصل أي مصدر صوتي من مزيج معقّد عبر إشارات "
            "<strong>نصية</strong> (مثل «نباح كلب» أو «صوت غناء»)، أو "
            "<strong>بصرية</strong> بالنقر على متحدث أو آلة في الفيديو، أو "
            "<strong>زمنية</strong> بتحديد مقطع زمني — مع محرك "
            "<strong>PE-AV</strong> ومعيار <strong>SAM Audio-Bench</strong> "
            "وحَكَم آلي <strong>SAM Audio Judge</strong>. متاح التجربة في "
            "<strong>Segment Anything Playground</strong> مع رفع ملفاتك. "
            "لصنّاع المحتوى العرب: بِع «استوديو صوت منقى» للبودكاست "
            "والإعلان والدورات قبل أن يغرق كل مبدع في معالجة يدوية."
        ),
        "why": (
            "لماذا يهمّك: صنّاع بودكاست يُنقون الحلقات بسرعة؛ فرق فيديو "
            "تعزل أصوات المقابلات؛ مدربون يُنتجون مواد بدون استوديو باهظ."
        ),
        "caps": (
            "القدرات الأساسية: SAM Audio؛ فصل صوت؛ نص وبصر وزمن؛ Playground؛ "
            "PE-AV؛ 16 ديسمبر 2025؛ فيديو وصوت؛ مناسب للإعلام والتعليم."
        ),
        "creators": (
            "للمبدعين العرب: باقة «حلقة نظيفة في ساعة» — سير عمل Playground + "
            "قوالب تصدير — خلال 2–4 أيام بـ780–3600 دولار لقناة أو وكالة "
            "محتوى."
        ),
        "money_title": "💡 كيف تربح من Meta SAM Audio Arabic؟",
        "money": [
            "<strong>خدمة تنقية صوت وفيديو بـ SAM Audio لكل حلقة:</strong> 2–4 أيام — 780–3600 دولار/عميل.",
            "<strong>اشتراك شهري: معالجة دفعية وتسليم ملفات منقاة:</strong> — 220–980 دولار/قناة/شهر.",
            "<strong>ورشة «فصل الصوت دون استوديو احترافي» للمبدعين:</strong> — 45–180 دولار/مقعد.",
            "<strong>دليل عربي لاختيار نوع الإشارة (نص، بصر، زمن):</strong> — 38–155 دولار.",
        ],
        "tags": ["Meta", "SAM Audio", "Audio", "Video", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 23 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 23 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 23 ديسمبر 2026 — 08 صباحًا (UTC)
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