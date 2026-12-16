#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 351-16-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 351
FILE_STEM = f"{EDITION_NUM}-16-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google CC Arabic · IAS Agent Arabic · "
    "Vidu Agent Arabic · Alteryx Copilot Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google CC Arabic الوكيل التجريبي من Google Labs الذي يُرسل لك كل صباح "
    "ملخص «يومك القادم» من البريد والتقويم والملفات ويُجهّز مسودات ردود قبل أن "
    "تفتح التطبيقات، إلى IAS Agent Arabic المساعد الشفّاف الذي يُشرح كل توصية "
    "حملة إعلانية ويُسرّع الرؤى خمس مرات، ومن Vidu Agent Arabic الذي يحوّل "
    "صورًا ووصفًا قصيرًا إلى فيديو إعلاني كامل خلال دقائق بنقرة واحدة، إلى "
    "Alteryx Copilot Arabic الذي يبني مسار تحليلات حوكمًا كاملًا من جملة "
    "عربية في أقل من تسعين ثانية — أربع قصص مسائية في 16 ديسمبر 2026 لمن "
    "يريد أدوات عالمية ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء المسوّقين وصنّاع المحتوى ومحللي البيانات: اليوم الذكاء لا يكتفي "
    "بأن يُجيب — بل يُنظّم يومك، يُحمي ميزانيتك الإعلانية، يُنتج فيديوهات "
    "جاهزة للنشر، ويُحوّل اللغة الطبيعية إلى أتمتة موثّقة. أربع أخبار عالمية "
    "بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى عرض خدمة قبل "
    "العشاء."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google CC Arabic: وكيل إنتاجية تجريبي — موجز «يومك القادم» "
            "ومسودات جاهزة من Gmail والتقويم وDrive!"
        ),
        "lead": (
            "«أفتح عشر تطبيقات كل صباح — وما زلت لا أعرف أولويتي». في 16 ديسمبر "
            "2025، أعلنت <strong>Google Labs</strong> عن <strong>Google CC "
            "Arabic</strong>: وكيل إنتاجية تجريبي مبني على <strong>Gemini</strong> "
            "يصل إلى <strong>Gmail</strong> و<strong>Google Calendar</strong> "
            "و<strong>Google Drive</strong> والويب لفهم يومك، ويُرسل إلى بريدك "
            "موجزًا صباحيًا «Your Day Ahead» يجمع المواعيد والمهام والتحديثات في "
            "ملخص واحد واضح. عند الحاجة يُجهّز مسودات بريد وروابط تقويم لتنفيذ "
            "سريع — دفع فاتورة أو التحضير لموعد — ويمكنك توجيهه بالرد على "
            "البريد أو مراسلته مباشرة لتذكّره بأفكار ومهام. الإطلاق مبكر "
            "للمستخدمين 18+ في الولايات المتحدة وكندا، بدءًا من مشتركي "
            "<strong>Google AI Ultra</strong> والخطط المدفوعة، مع قائمة انتظار "
            "للتسجيل — تجربة مبكرة لمن يريد مساعدًا يعمل في الخلفية لا نافذة "
            "دردشة إضافية."
        ),
        "why": (
            "لماذا يهمّك: موجة «وكلاء الصباح» قادمة للمكاتب العربية عند "
            "التوسع؛ فرصة تدريب وتخصيص prompts لفرق Executive Assistant؛ "
            "يناسب من يبيع إنتاجية للمديرين التنفيذيين؛ يكمّل Workspace Studio "
            "بتركيز على الفرد لا على الأتمتة المؤسسية؛ خدمة استشارية لتصميم "
            "طقوس صباحية رقمية."
        ),
        "caps": (
            "القدرات الأساسية: موجز يومي تلقائي؛ ربط Gmail وCalendar وDrive؛ "
            "مسودات بريد وتقويم؛ تعليمات عبر البريد؛ Gemini؛ Google Labs؛ "
            "وصول مبكر 2025؛ US/Canada؛ Ultra ومدفوعون أولًا."
        ),
        "creators": (
            "للمبدعين العرب: باقة «صباح بدون فوضى» — إعداد قوالب تعليمات CC "
            "وتدريب مدير تنفيذي واحد خلال 5–8 أيام بـ480–3840 دولار قبل أن "
            "يتوسع الوكيل عالميًا."
        ),
        "money_title": "💡 كيف تربح من Google CC Arabic؟",
        "money": [
            "<strong>إعداد وتخصيص CC لمدير تنفيذي (تعليمات + قوالب صباح):</strong> 5–8 أيام — 480–3840 دولار/عميل.",
            "<strong>مراجعة شهرية لملخصات اليوم وضبط الأولويات:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل الصباح — ليس بوت دردشة» للمساعدين التنفيذيين:</strong> — 38–152 دولار/مقعد.",
            "<strong>دليل prompts جاهز لـ5 قطاعات (عقارات، قانون، استشارات، طب، تقنية):</strong> — 42–168 دولار.",
        ],
        "tags": ["Google CC", "Google Labs", "Productivity", "Gemini", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "IAS Agent Arabic: مساعد إعلانات شفّاف — رؤى حملات أسرع بخمس مرات "
            "وحوكمة ماركة بلا صندوق أسود!"
        ),
        "lead": (
            "«لوحة الإعلانات مليئة بالأرقام — لكن القرار يتأخر أيامًا». في 16 "
            "ديسمبر 2025، أعلنت <strong>Integral Ad Science (IAS)</strong> عن "
            "<strong>IAS Agent Arabic</strong>: مساعد مدمج في واجهة IAS يعتمد على "
            "أكثر من 15 عامًا من بيانات القطاع ليُسرّع تفعيل الحملات ويكشف "
            "الرؤى ويُحسّن الأداء. يعمل وفق مبدأ <strong>الذكاء القابل "
            "للتفسير</strong>: تمرير الفأرة على أي توصية يعرض السبب والمنطق، "
            "مع إمكانية التخصيص أو التجاوز أو الاعتماد الكامل. اختبارات أولية "
            "تُشير إلى تحسين كفاءة إعداد <strong>brand safety</strong> بنحو "
            "<strong>50٪</strong>، ورؤى أداء أسرع حتى <strong>5 مرات</strong> عبر "
            "لوحات IAS دون تحليل يدوي. التفعيل عبر محادثة طبيعية قبل الإطلاق. "
            "العرض في <strong>CES 2026</strong>، والتوفر العالمي للعملاء مطلع "
            "الربع الأول 2026 دون تكلفة إضافية على الواجهة الحالية."
        ),
        "why": (
            "لماذا يهمّك: طلب متنامٍ في الخليج على شفافية الإعلان الرقمي؛ "
            "مناسب لوكالات media buying؛ يُميّزك عن من يبيع «AI أسود»؛ فرصة "
            "تدريب فرق التسويق على explainable AI؛ عقود مرافقة شهرية مع "
            "المعلنين الكبار."
        ),
        "caps": (
            "القدرات الأساسية: توصيات شفّافة؛ تحكم كامل؛ brand safety؛ رؤى "
            "فورية؛ تفعيل محادثي؛ بيانات IAS؛ 50٪ كفاءة؛ 5× سرعة رؤى؛ CES "
            "2026؛ Q1 2026 عالميًا؛ بدون تكلفة إضافية للواجهة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «أسبوع IAS Agent» — تدريب فريق media + إعداد "
            "قوالب حوكمة ماركة خلال 6–10 أيام بـ600–4800 دولار لعلامة تجارية "
            "إقليمية."
        ),
        "money_title": "💡 كيف تربح من IAS Agent Arabic؟",
        "money": [
            "<strong>تدريب وإعداد IAS Agent لفرق الإعلان والحوكمة:</strong> 6–10 أيام — 600–4800 دولار/عميل.",
            "<strong>مراجعة شهرية لتوصيات الحملات وضبط الإعدادات:</strong> — 150–600 دولار/عميل/شهر.",
            "<strong>ورشة «إعلانات قابلة للتفسير — ليس صندوقًا أسود»:</strong> — 40–160 دولار/مقعد.",
            "<strong>قائمة تحقق brand safety جاهزة لـ3 منصات:</strong> — 45–180 دولار.",
        ],
        "tags": ["IAS", "Ad Tech", "Explainable AI", "Marketing", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Vidu Agent Arabic: فيديو إعلاني بنقرة واحدة — من صور إلى 15–30 "
            "ثانية جاهزة للنشر في دقائق!"
        ),
        "lead": (
            "«المخرج مشغول — والحملة يجب أن تُطلق غدًا». في 16 ديسمبر 2025، "
            "أعلنت <strong>ShengShu Technology</strong> عن <strong>Vidu Agent "
            "Arabic</strong>: أداة إنشاء فيديو بنقرة واحدة تحوّل صورًا ووصفًا "
            "قصيرًا إلى فيديو احترافي كامل. يدعم صورة واحدة أو حتى <strong>7 "
            "صور</strong> لزوايا منتج مختلفة، مع ثبات هوية المنتج والشخصية عبر "
            "المشهد. النظام يُولّد السيناريو، يُرتّب اللقطات، ويُجمّع فيديو "
            "15–30 ثانية مناسبًا للمنصات القصيرة — إعلانات، TVC، موسيقى، أو "
            "قصص قصيرة. توليد النص عادةً خلال دقيقة والمسار الكامل نحو "
            "<strong>3 دقائق</strong>. بيتا عالمية من نفس اليوم مع مجتمع وصول "
            "مبكر و<strong>API</strong> على platform.vidu.com — فرصة ذهبية "
            "لوكالات المحتوى العربية قبل تشبع السوق."
        ),
        "why": (
            "لماذا يهمّك: سوق إعلانات فيديو قصير ينفجر في MENA؛ يختصر أيام "
            "إنتاج إلى دقائق؛ مناسب لوكالات social وe-commerce؛ API يفتح "
            "منتج SaaS أبيض التسمية؛ عقود «حزمة فيديوهات شهرية» بهامش مرتفع."
        ),
        "caps": (
            "القدرات الأساسية: نقرة واحدة؛ 7 صور مدخلات؛ ثبات منتج؛ سيناريو "
            "تلقائي؛ 15–30 ثانية؛ ~3 دقائق إنتاج؛ مهام متوازية (2)؛ بيتا "
            "16 ديسمبر 2025؛ API؛ إعلانات وTVC وموسيقى."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «10 فيديوهات منتج شهريًا» — سير عمل Vidu "
            "Agent + تعليق عربي + نشر — 680–5440 دولار/شهر لمتاجر تجارة "
            "إلكترونية خليجية."
        ),
        "money_title": "💡 كيف تربح من Vidu Agent Arabic؟",
        "money": [
            "<strong>إعداد سير عمل Vidu + 10 فيديوهات إطلاق:</strong> 5–9 أيام — 680–5440 دولار/عميل.",
            "<strong>اشتراك إنتاج فيديو شهري (8–20 فيديو):</strong> — 520–4160 دولار/عميل/شهر.",
            "<strong>ورشة «إعلان فيديو بنقرة — للمسوّقين العرب»:</strong> — 36–144 دولار/مقعد.",
            "<strong>قوالب prompts وصور جاهزة لـ4 فئات (أزياء، مأكولات، تقنية، جمال):</strong> — 48–192 دولار.",
        ],
        "tags": ["Vidu", "Video AI", "Ads", "Generative", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Alteryx Copilot Arabic: من جملة إلى مسار تحليلات حوكم — 90 ثانية "
            "وتدقيق كامل!"
        ),
        "lead": (
            "«محلل البيانات غارق في تكرار الخطوات — والذكاء بعيد عن البيانات "
            "الموثوقة». في 16 ديسمبر 2025، أعلنت <strong>Alteryx</strong> توفر "
            "<strong>Alteryx Copilot Arabic</strong> وأدوات GenAI عامة ضمن "
            "<strong>Alteryx One</strong>: مساعد داخل المنتج يُضخّم بناء "
            "مسارات التحليل من استفسارات لغة طبيعية. جملة واحدة يمكنها توليد "
            "مسار كامل في أقل من <strong>90 ثانية</strong> — بخلاف مساعدين عامّين، "
            "Copilot يعمل داخل بيئة <strong>حوكمة</strong>: كل prompt ومسار "
            "ومخرج آمن وقابل للتتبع والتدقيق. يدعم نماذج مؤسسية معتمدة "
            "(OpenAI وGemini وAnthropic أو نماذج داخلية)، ويُضمّن الاستدلال "
            "التوليدي داخل منطق البيانات — تلخيص آراء العملاء، تحويل مستندات "
            "غير منظمة إلى جداول، تقارير متوافقة، وتسريع فواتير وعقود. هدف "
            "Alteryx: نقل GenAI من التجارب إلى الإنتاج بثقة."
        ),
        "why": (
            "لماذا يهمّك: طلب مؤسسي على تحليلات + ذكاء في الخليج؛ فرصة "
            "استشارات Alteryx للبنوك والاتصالات؛ يقلّل وقت onboarding "
            "للمحللين الجدد؛ عقود صيانة مسارات شهرية؛ يكمّل فرق BI "
            "العربية لا يستبدلها."
        ),
        "caps": (
            "القدرات الأساسية: Copilot GA؛ توليد مسار ≤90 ثانية؛ حوكمة "
            "كاملة؛ تدقيق وتتبع؛ LLMs معتمدة؛ GenAI في Alteryx One؛ "
            "تلخيص واستخراج وتقارير؛ فواتير وعقود؛ إنتاج لا تجارب فقط."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «ثلاثة مسارات حوكماء» — استبيان عملاء، "
            "فواتير، وعقود — خلال 12–18 يومًا بـ750–6000 دولار لشركة خدمات "
            "مالية أو اتصالات."
        ),
        "money_title": "💡 كيف تربح من Alteryx Copilot Arabic؟",
        "money": [
            "<strong>تصميم 3 مسارات Copilot حوكماء + تدريب الفريق:</strong> 12–18 يومًا — 750–6000 دولار/عميل.",
            "<strong>صيانة وتحسين مسارات شهرية + تقارير تدقيق:</strong> — 190–760 دولار/عميل/شهر.",
            "<strong>ورشة «من prompt إلى إنتاج — Alteryx للمحللين»:</strong> — 44–176 دولار/مقعد.",
            "<strong>مكتبة prompts جاهزة لقطاعين (بنوك، اتصالات):</strong> — 52–208 دولار.",
        ],
        "tags": ["Alteryx", "Analytics", "Copilot", "Governed AI", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 16 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 16 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 16 ديسمبر 2026 — 04 مساءً (UTC)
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