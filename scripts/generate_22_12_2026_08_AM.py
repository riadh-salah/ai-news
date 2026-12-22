#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 368-22-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 368
FILE_STEM = f"{EDITION_NUM}-22-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"

TOPICS = (
    "Microsoft GPT-5.2 Foundry Arabic · Google Interactions API Arabic · "
    "Anthropic Bun Claude Code Arabic · Google Gemini Video SynthID Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Microsoft GPT-5.2 Foundry Arabic الذي يُحوّل Azure إلى شريك استدلال "
    "مؤسسي يُنتج مستندات تصميم وشيفرة قابلة للتشغيل بأقل تكرار، إلى Google "
    "Interactions API Arabic الذي يُضمّن وكيل Gemini Deep Research في تطبيقك "
    "بنقرة واجهة برمجية واحدة، ومن Anthropic Bun Claude Code Arabic حيث "
    "يصبح تشغيل جافاسكريبت داخل مساعد البرمجة أسرع وأكثر استقرارًا، إلى "
    "Google Gemini Video SynthID Arabic الذي يكشف لك ما إذا كان الفيديو "
    "مُولَّدًا بالذكاء الاصطناعي قطعةً قطعة في التطبيق — أربع قصص صباحية "
    "في 22 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع أول فنجان قهوة!"
)

HERO_SUB = (
    "صباح المؤسسات ووكالات الذكاء الاصطناعي والمبدعين العرب: اليوم "
    "المؤسسات لا تبحث عن دردشة بل عن شيفرة وعروض قابلة للتدقيق، والبحث "
    "العميق أصبح مكوّنًا تُباعه كخدمة داخل منتجك، وسرعة Claude Code "
    "تُفتح بشراء Bun وليس بكتابة runtime من الصفر، والثقة في المحتوى "
    "المرئي أصبحت منتجًا للصحفيين والعلامات. أربع أخبار عالمية بأسلوب عربي "
    "جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل "
    "انتهاء اجتماعك الأول."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Microsoft GPT-5.2 Foundry Arabic: ذكاء مؤسسي في Azure "
            "— مستندات وشيفرة واختبارات بأقل تكرار واستدلال أعمق للعمل المحترف!"
        ),
        "lead": (
            "«النموذج يكتب كلامًا جميلًا — لكن التسليم للعميل يتأخر». في "
            "11 ديسمبر 2025، أعلنت <strong>Microsoft</strong> أن "
            "<strong>GPT-5.2</strong> أصبح متاحًا بشكل عام في "
            "<strong>Microsoft Foundry</strong> عبر <strong>Azure</strong>، "
            "ضمن سلسلة <strong>Microsoft GPT-5.2 Foundry Arabic</strong> "
            "المُصمَّمة لعمل المعرفة المحترف: سلاسل استدلال أطول، سياق "
            "أغنى، وتنفيذ وكيلي يُقربك من <strong>مستندات تصميم</strong> "
            "وشيفرة قابلة للتشغيل و<strong>اختبارات وحدات</strong> وسكربتات "
            "نشر بأقل جولات مراجعة. يتوفر <strong>GPT-5.2</strong> و"
            "<strong>GPT-5.2-Chat</strong> للمطوّرين الذين يبنون تطبيقات "
            "مؤسسية لا دردشة عامة. للوكالات العربية: بِع «ترحيل تدفقات "
            "Copilot الداخلية إلى Foundry مع حوكمة Azure» قبل أن تطلب "
            "الإدارة تقريرًا عن العائد على الاستثمار."
        ),
        "why": (
            "لماذا يهمّك: مديرو تقنية يُوحّدون النماذج تحت عقد Azure؛ "
            "مستشارون يُصممون حوكمة بيانات؛ فرق منتج تُسرّع عروض العملاء "
            "المبنية على استدلال."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2؛ Foundry؛ Azure؛ استدلال مؤسسي؛ "
            "وكلاء؛ مستندات؛ اختبارات؛ 11 ديسمبر 2025؛ مناسب للمؤسسات "
            "والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع Foundry» — تقييم تدفقات + ترحيل "
            "نموذج + لوحة تكلفة — خلال 7–11 يومًا بـ2400–10500 دولار لشركة "
            "متوسطة."
        ),
        "money_title": "💡 كيف تربح من Microsoft GPT-5.2 Foundry Arabic؟",
        "money": [
            "<strong>ترحيل تطبيقات الذكاء الاصطناعي إلى Foundry مع حوكمة Azure:</strong> 7–11 يومًا — 2400–10500 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة استخدام النماذج وتقارير العائد على الاستثمار:</strong> — 420–1850 دولار/فريق/شهر.",
            "<strong>ورشة «من دردشة إلى تسليم مؤسسي» لقادة المنتج:</strong> — 72–290 دولار/مقعد.",
            "<strong>قوالب عربية لسياسة بيانات Foundry واختبار القبول:</strong> — 58–225 دولار.",
        ],
        "tags": ["Microsoft", "Foundry", "Azure", "GPT-5.2", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Interactions API Arabic: واجهة واحدة للنماذج والوكلاء "
            "— ادمج Gemini Deep Research في منتجك واختبره بمعيار DeepSearchQA!"
        ),
        "lead": (
            "«العميل يريد باحثًا ذكيًا داخل التطبيق — وليس رابطًا لموقع آخر». "
            "في ديسمبر 2025، أطلقت <strong>Google</strong> نسخة تجريبية من "
            "<strong>Google Interactions API Arabic</strong>: واجهة تُبسّط "
            "التواصل مع نماذج <strong>Gemini</strong> ووكلاء مثل "
            "<strong>Gemini Deep Research</strong>، سواء بنيتَ وكيلك من الصفر "
            "بإطار مثل <strong>ADK</strong> أو ربطتَ وكلاء عبر "
            "<strong>A2A</strong>. يمكن للمطوّرين تضمين قدرات بحث متقدمة — "
            "تصفّح مواضيع معقدة وتلخيص النتائج — داخل تطبيقاتهم بمفتاح "
            "<strong>Google AI Studio</strong>. شاركت <strong>Google</strong> "
            "أيضًا معيار <strong>DeepSearchQA</strong> مفتوح المصدر لقياس "
            "شمولية وكلاء البحث. للمستقلين العرب: أول منتج «مساعد بحث قطاعي» "
            "(قانون، سياحة، تمويل) يُباع اشتراكًا شهريًا."
        ),
        "why": (
            "لماذا يهمّك: شركات ناشئة تبني مساعدين متخصصين؛ فرق بيانات "
            "تختبر جودة البحث؛ وكالات تُضيف طبقة «بحث مُدار» فوق "
            "تكاملات العملاء."
        ),
        "caps": (
            "القدرات الأساسية: Interactions API؛ Deep Research؛ ADK؛ A2A؛ "
            "DeepSearchQA؛ Google AI Studio؛ ديسمبر 2025؛ تجريبي؛ مناسب "
            "للمطوّرين والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «بحث عميق لقطاعك» — وكيل + واجهة + تقييم "
            "DeepSearchQA — خلال 10–14 يومًا بـ2800–11200 دولار لمنصة "
            "محتوى أو فنتك."
        ),
        "money_title": "💡 كيف تربح من Google Interactions API Arabic؟",
        "money": [
            "<strong>بناء وكيل Deep Research مخصّص لقطاع مع تكامل تطبيق:</strong> 10–14 يومًا — 2800–11200 دولار/عميل.",
            "<strong>اشتراك شهري: صيانة وكلاء ومراقبة جودة البحث:</strong> — 350–1580 دولار/مؤسسة/شهر.",
            "<strong>ورشة «تصميم وكيل بحث يُقاس ويُباع» للمطوّرين:</strong> — 68–275 دولار/مقعد.",
            "<strong>دليل عربي لربط Interactions API مع واجهات A2UI:</strong> — 52–195 دولار.",
        ],
        "tags": ["Google", "Interactions API", "Deep Research", "Gemini", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic Bun Claude Code Arabic: استحواذ على منصة جافاسكريبت "
            "الخارقة — runtime ومدير حزم ومُجمّع لمساعد Claude Code الأسرع!"
        ),
        "lead": (
            "«Claude Code رائع — لكن الانتظار يقتل التدفق». في ديسمبر 2025، "
            "أعلنت <strong>Anthropic</strong> عن استحواذها على <strong>Bun</strong> "
            "— مجموعة أدوات <strong>JavaScript</strong> و"
            "<strong>TypeScript</strong> و<strong>JSX</strong> تجمع "
            "<strong>التشغيل</strong> و<strong>مدير الحزم</strong> و"
            "<strong>المُجمّع</strong> و<strong>مشغّل الاختبارات</strong> — "
            "ضمن مبادرة <strong>Anthropic Bun Claude Code Arabic</strong> "
            "لدمجها في <strong>Claude Code</strong> ورفع الأداء والاستقرار "
            "وفتح قدرات جديدة. <strong>Bun</strong> أصبح بنية أساسية لفرق "
            "تبني بالذكاء الاصطناعي لأنه يُسرّع الحلقة الكاملة من التثبيت "
            "إلى الاختبار. للوكالات العربية: قدّم «مسار Claude Code على "
            "Bun» كحزمة تدريب + قوالب مشاريع للفرق التي تعيش على Node."
        ),
        "why": (
            "لماذا يهمّك: فرق ويب تنتقل لتدفقات أسرع؛ مستشارون يُقيّمون "
            "جاهزية مستودعات للوكلاء؛ مدربون يبيعون مسارات تطوير حديثة."
        ),
        "caps": (
            "القدرات الأساسية: Bun؛ Claude Code؛ JavaScript؛ TypeScript؛ "
            "اختبارات؛ حزم؛ ديسمبر 2025؛ Anthropic؛ مناسب للمطوّرين "
            "والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «أسبوع Bun + Claude Code» — إعداد بيئة + "
            "مشروع نموذجي + مراجعة أمان — خلال 4–7 أيام بـ1600–7200 دولار "
            "لفريق 8–20 مطوّرًا."
        ),
        "money_title": "💡 كيف تربح من Anthropic Bun Claude Code Arabic؟",
        "money": [
            "<strong>إعداد Bun وClaude Code لمستودع إنتاج مع تدريب الفريق:</strong> 4–7 أيام — 1600–7200 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة جلسات الوكيل وأداء الحلقة:</strong> — 290–1280 دولار/فريق/شهر.",
            "<strong>دورة مكثفة عبر الإنترنت «من Node إلى Bun مع الوكلاء»:</strong> — 55–220 دولار/مقعد.",
            "<strong>قوالب مشاريع جاهزة لمستقلي الواجهات الأمامية:</strong> — 38–155 دولار/حزمة.",
        ],
        "tags": ["Anthropic", "Bun", "Claude Code", "JavaScript", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google Gemini Video SynthID Arabic: تحقق من الفيديو في التطبيق "
            "— علامات مائية غير مرئية تُحدد المقاطع المُولَّدة بالذكاء الاصطناعي!"
        ),
        "lead": (
            "«الفيديو منتشر — ولا أحد يعرف ما هو حقيقي». في ديسمبر 2025، "
            "أضافت <strong>Google</strong> إلى تطبيق <strong>Gemini</strong> "
            "أدوات تحقق من الفيديو ضمن "
            "<strong>Google Gemini Video SynthID Arabic</strong>: ارفع مقطعًا "
            "حتى <strong>100 ميجابايت</strong> أو <strong>90 ثانية</strong> "
            "واسأل هل أُنشئ أو عُدّل باستخدام ذكاء Google الاصطناعي؛ يستخدم "
            "<strong>Gemini</strong> علامات <strong>SynthID</strong> "
            "غير المرئية لتحليل المسارين الصوتي والمرئي وتحديد المقاطع "
            "المُولَّدة. للعلامات والإعلام العربي: هذا ليس ميزة ترفيهية بل "
            "<strong>خدمة ثقة</strong> — غرفة عمليات تحرير + تقرير تحقق لكل "
            "حملة فيديو قبل النشر."
        ),
        "why": (
            "لماذا يهمّك: صحف ومؤثرون يقلّلون مخاطر التزييف؛ وكالات إعلان "
            "تُقدّم شهادة تحقق للعملاء؛ منصات محتوى تبني سياسة نشر أوضح."
        ),
        "caps": (
            "القدرات الأساسية: SynthID؛ تحقق فيديو؛ Gemini app؛ صوت ومرئي؛ "
            "100 ميجابايت؛ 90 ثانية؛ ديسمبر 2025؛ مناسب للإعلام والعلامات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مكتب تحقق فيديو» — سير عمل + قوالب تقارير "
            "عربية — خلال 3–6 أيام بـ950–4800 دولار لقناة إخبارية أو وكالة "
            "تسويق."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Video SynthID Arabic؟",
        "money": [
            "<strong>إعداد غرفة تحقق فيديو لقناة أو علامة مع تدريب التحرير:</strong> 3–6 أيام — 950–4800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة دفعات فيديو وتقارير SynthID:</strong> — 220–980 دولار/مؤسسة/شهر.",
            "<strong>ورشة «مكافحة التزييف للفرق الإعلامية»:</strong> — 80–320 دولار/مقعد.",
            "<strong>قوالب تقرير تحقق عربي جاهز للعملاء:</strong> — 35–140 دولار.",
        ],
        "tags": ["Google", "Gemini", "SynthID", "فيديو", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 22 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 22 ديسمبر 2026</span>
        <span>🌅 08 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 22 ديسمبر 2026 — 08 صباحًا (UTC)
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