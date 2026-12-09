#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 328-09-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 328
FILE_STEM = f"{EDITION_NUM}-09-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Gentoro OneMCP Arabic · Mistral Devstral 2 Arabic · "
    "ToolHive vMCP Arabic · Google Interactions Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Gentoro OneMCP Arabic الذي يحوّل دليل واجهاتك إلى خطط تنفيذ قابلة لإعادة الاستخدام "
    "فتنخفض التوكنات وترتفع دقة استدعاء الـ API، "
    "إلى Mistral Devstral 2 Arabic ومحرّك Vibe CLI المفتوح الذي يقرأ مشروعك كاملاً ويُقصّر دورة الدمج، "
    "ومن ToolHive vMCP Arabic الذي يجمع عشرات خوادم MCP خلف نقطة واحدة مع سير عمل وموافقات، "
    "إلى Google Interactions API Arabic الذي يدير حالة المحادثة على الخادم ويُشغّل Deep Research في الخلفية — "
    "أربع قصص ليلية في 9 ديسمبر 2026 لمن يريد دخلًا من طبقات MCP والبرمجة المفتوحة والبحث العميق المؤتمت!"
)

HERO_SUB = (
    "منتصف الليل لمطوّري الوكلاء والاستشاريين: Gentoro يبيع «خريطة تنفيذ» لا مجرد أدوات، "
    "وMistral يمنحك نموذجًا مفتوح الترخيص وواجهة طرفية جاهزة للعميل، "
    "وToolHive يحلّ فوضى أسماء الأدوات في المؤسسات، "
    "وGoogle تُبسّط بناء وكلاء طويلة الأمد عبر واجهة واحدة. أربع أخبار عالمية مع صندوق ذهبي "
    "لكل خبر — نثر عربي جذّاب وأفكار ربح قابلة للتنفيذ فورًا."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Gentoro OneMCP Arabic: وكيلك يتعلّم واجهتك مرة — ثم ينفّذ بخطط مخزّنة وبأقل توكن!",
        "lead": (
            "«كل طلب يعيد شرح الـ API من الصفر». في 9 ديسمبر 2025، أعلنت <strong>Gentoro</strong> النسخة "
            "مفتوحة المصدر من <strong>Gentoro OneMCP Arabic</strong>: طبقة تشغيل فوق "
            "<strong>Model Context Protocol</strong> تحوّل تعليماتك الطبيعية إلى خطط تنفيذ منظّمة "
            "قابلة للتخزين وإعادة الاستخدام. تزوّد OneMCP كل خدمة بـ«كتيب» يجمع OpenAPI والوثائق "
            "وتفاصيل المصادقة؛ عند طلب مثل «حدّث سقف الائتمان لهذا العميل» يسترجع الخطة المناسبة "
            "أو يولّد واحدة جديدة تصف النقاط النهائية والتحقق من المعاملات وسلسلة الاستدعاءات. "
            "مع تغيّر المخطط تُبطل الخطط القديمة وتُعاد الكتابة تلقائيًا. قاعدة معرفة مدمجة، "
            "محرّك تخطيط، طبقة تنفيذ مع TypeScript خفيف، ومراقبة قياسية للتتبّع. للمستشارين العرب "
            "في FinTech والتجارة: بِع «طبقة OneMCP فوق واجهات العميل» كضمان اتساق وتخفيض تكلفة."
        ),
        "why": (
            "لماذا يهمّك: إعادة استخدام الخطط تقلّل التوكنات والأخطاء؛ الكتيب يُقرّب القانوني من التقنية؛ "
            "مراقبة جاهزة لعقود SLA؛ مفتوح المصدر يسهّل نشرًا في Kubernetes؛ يعمل مع عدة نماذج دون "
            "تغيير منطق الأعمال."
        ),
        "caps": (
            "القدرات الأساسية: كتيب API؛ خطط تنفيذ مخزّنة؛ إبطال عند تغيّر المخطط؛ نقل بين staging "
            "وproduction؛ قاعدة معرفة؛ CLI وDocker؛ متعدد الكتيبات؛ مراقبة وقياس؛ نموذج-محايد؛ MCP runtime."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «كتيب + 15 خطة» — ورشة مع فريق العميل + نشر OneMCP + اختبار عشرة "
            "سيناريوهات بـ720–5760 دولار للمؤسسة + 180–720 دولار/شهر لصيانة الخطط يخدم بنوك رقمية "
            "ومتاجر SaaS."
        ),
        "money_title": "💡 كيف تربح من Gentoro OneMCP Arabic؟",
        "money": [
            "<strong>ورشة كتيب + 15 خطة + نشر OneMCP:</strong> 5–11 يومًا — 720–5760 دولار/عميل.",
            "<strong>مراجعة خطط ومطابقة مخططات شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>حزمة 10 قوالب كتيب (مدفوعات، عملاء، مخزون):</strong> — 65–260 دولار/حزمة.",
            "<strong>دورة «وكيل ينفّذ API بثقة» للفرق التقنية:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Gentoro", "OneMCP", "MCP", "API", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Mistral Devstral 2 Arabic: نموذج برمجة مفتوح — وVibe CLI ينسّق الملفات من الطرفية!",
        "lead": (
            "«الوكيل ذكي لكن الترخيص يمنعنا من بيعه للعميل». في 9 ديسمبر 2025، أطلقت "
            "<strong>Mistral</strong> عائلة <strong>Mistral Devstral 2 Arabic</strong>: "
            "<strong>Devstral 2</strong> بحجم 123 مليار معرّمة (ترخيص MIT معدّل) و<strong>Devstral Small 2</strong> "
            "بحجم 24 مليار (Apache 2.0)، مع إتاحة Devstral 2 مجانًا عبر واجهة Mistral مؤقتًا. "
            "بالتوازي، <strong>Mistral Vibe CLI</strong> مفتوح المصدر (Apache 2.0): مساعد برمجة تفاعلي "
            "يفهم هيكل المشروع وحالة Git، يُشير للملفات بـ @، ينفّذ أوامر بـ !، وينسّق تعديلات "
            "متعددة الملفات بمنطق معماري. يدعم الموافقة التلقائية للأدوات، وconfig.toml للنماذج "
            "المحلية، وبروتوكول Agent Communication Protocol للدمج مع IDE. لوكالات تطوير عرب ومراكز "
            "تدريب: بِع «حزمة Vibe + Devstral محلي» كبديل Codex للعملاء الحساسين للبيانات."
        ),
        "why": (
            "لماذا يهمّك: تراخيص مفتوحة تسمح بإعادة البيع والتضمين؛ حجم صغير 24B يعمل على خوادم "
            "متوسطة؛ CLI جاهز يقلّل وقت البناء؛ مجاني على API لمرحلة التجربة؛ مناسب لدورات تدريب "
            "ومشاريع حكومية تطلب شفافية المصدر."
        ),
        "caps": (
            "القدرات الأساسية: Devstral 2 123B؛ Devstral Small 2 24B؛ Vibe CLI؛ @ ملفات؛ ! أوامر؛ "
            "سياق مشروع كامل؛ تاريخ محادثة؛ ثيمات؛ ACP للـ IDE؛ نماذج محلية؛ أتمتة سطر أوامر."
        ),
        "creators": (
            "للمبدعين العرب: باقة «إعداد Vibe للفريق» — تثبيت + سياسات أدوات + 3 سيناريوهات ref "
            "بـ520–4160 دولار + 130–520 دولار/شهر لتحديث التوجيهات يخدم شركات برمجيات وقطاع تعليم "
            "تقني."
        ),
        "money_title": "💡 كيف تربح من Mistral Devstral 2 Arabic؟",
        "money": [
            "<strong>تثبيت Vibe + سياسات أدوات + 3 سيناريوهات ref:</strong> 4–9 أيام — 520–4160 دولار/عميل.",
            "<strong>تحديث توجيهات ومراجعة صلاحيات أسبوعيًا:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل طرفية آمن للمطورين»:</strong> — 36–144 دولار/مقعد.",
            "<strong>حزمة 8 قوالب config.toml لقطاعات (فينتك، تجارة):</strong> — 48–192 دولار/حزمة.",
        ],
        "tags": ["Mistral", "Devstral", "Vibe", "Open", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "ToolHive vMCP Arabic: عشرون خادم MCP خلف باب واحد — وسير عمل بموافقات وتدقيق!",
        "lead": (
            "«كل فريق ثبّت خادم MCP مختلفًا والأسماء تتصادم». في 8 ديسمبر 2025،وسّعت <strong>Stacklok</strong> "
            "منصة <strong>ToolHive</strong> بثلاث قدرات لـ<strong>ToolHive vMCP Arabic</strong>: "
            "<strong>Registry Server</strong> يوحّد مصادر السجل ويكتشف خوادم MCP على "
            "<strong>Kubernetes</strong>؛ واجهة تثبيت من السجل مع تخصيص الأدوات؛ و<strong>Virtual MCP "
            "Server</strong> يجمع عدة خوادم خلف نقطة نهاية واحدة مع حل تعارض أسماء الأدوات. "
            "تُعرَّف سير عمل متعددة الخطوات مع تنفيذ متوازٍ وشروط ومعالجة أخطاء وبوابات موافقة؛ "
            "يُصفى ويُعاد تسمية الأدوات؛ العميل يصادق مرة واحدة بينما vMCP يدير أسرار الخلفية "
            "للتدقيق وSSO. لمكاتب استشارات حوكمة عرب: بِع «بوابة MCP المؤسسية» بدل عشرات التكاملات "
            "المنفصلة."
        ),
        "why": (
            "لماذا يهمّك: نقطة دخول واحدة تُبسّط الأمان؛ سير العمل التصريحي يُرضي الامتثال؛ تكامل K8s "
            "مناسب للبنوك والاتصالات؛ تخصيص الأدوات يُخفّف تعقيد الواجهة؛ Registry يمنح فريقًا مركزيًا "
            "سيطرة على ما يُثبَّت."
        ),
        "caps": (
            "القدرات الأساسية: Registry Server؛ اكتشاف K8s؛ مزامنة مصادر؛ فلترة include/exclude؛ vMCP؛ "
            "سير عمل متوازٍ؛ موافقات؛ تغليف أدوات؛ قيم افتراضية؛ SSO؛ تدقيق؛ UI سحابي مصادق."
        ),
        "creators": (
            "للمبدعين العرب: عرض «vMCP لثلاثة أنظمة» — تصميم سير عمل + نشر Registry + أسبوع تدريب "
            "بـ800–6400 دولار للمؤسسة + 200–800 دولار/شهر لمراجعة السياسات يخدم جهات حكومية "
            "ومؤسسات اتصالات."
        ),
        "money_title": "💡 كيف تربح من ToolHive vMCP Arabic؟",
        "money": [
            "<strong>تصميم سير عمل + نشر Registry/vMCP:</strong> 6–13 يومًا — 800–6400 دولار/عميل.",
            "<strong>مراجعة سياسات أدوات وسجلات شهريًا:</strong> — 200–800 دولار/عميل/شهر.",
            "<strong>حزمة 6 قوالب سير عمل (موافقة، تصعيد، موازاة):</strong> — 70–280 دولار/حزمة.",
            "<strong>ندوة «MCP المؤسسي بلا فوضى»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["ToolHive", "vMCP", "Kubernetes", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Google Interactions API Arabic: حالة المحادثة على الخادم — وDeep Research يعمل وأنت نائم!",
        "lead": (
            "«الوكيل طويل الجلسة يكسر التخزين المؤقت كلما أعدت بناء السياق». في 11 ديسمبر 2025، "
            "أعلنت Google عن <strong>Google Interactions API Arabic</strong> في معاينة عامة عبر "
            "<strong>Gemini API</strong> و<strong>Google AI Studio</strong>: واجهة موحّدة للنماذج "
            "مثل Gemini 3 Pro والوكلاء المدمجة. تدعم إدارة الحالة اختياريًا على الخادم لتقليل أخطاء "
            "السياق ورفع احتمال نجاح التخزين المؤقت؛ نموذج بيانات يفصل الرسائل والتفكير ونتائج "
            "الأدوات للتصحيح والتدفق؛ تنفيذ في الخلفية دون إبقاء اتصال العميل مفتوحًا؛ ودعم "
            "<strong>Remote MCP</strong> لاستدعاء خوادم MCP كأدوات مباشرة. أول وكيل مدمج: "
            "<strong>Gemini Deep Research</strong> يخطّط ويبحث ويُعيد البحث ويُجمّع تقارير عميقة. "
            "لمكاتب أبحاث وتسويق عرب: بِع «تقرير أسبوعي مؤتمت» مبني على Deep Research داخل تطبيقكم."
        ),
        "why": (
            "لماذا يهمّك: تقليل تعقيد العميل؛ بحث عميق جاهز يختصر أيام عمل محلل؛ MCP عن بُعد يربط "
            "أدواتكم دون بناء وكيل من الصفر؛ معاينة باكرة تمنح ميزة تنافسية؛ مناسب لتقارير سوق "
            "ومناقصات واستخبارات تنافسية."
        ),
        "caps": (
            "القدرات الأساسية: Interactions API؛ حالة خادمية؛ بث وتصحيح؛ تنفيذ خلفي؛ Remote MCP؛ "
            "Deep Research؛ Gemini 3 Pro؛ معاينة عامة؛ تكامل AI Studio؛ تقارير طويلة؛ تخطيط متكرر للبحث."
        ),
        "creators": (
            "للمبدعين العرب: منتج «نشرة عميقة أسبوعية» — تكامل Deep Research + قالب تقرير عربي + "
            "جدولة بـ640–5120 دولار إعداد + 160–640 دولار/شهر لكل عميل يخدم صناديق استثمار "
            "ووكالات علاقات عامة."
        ),
        "money_title": "💡 كيف تربح من Google Interactions API Arabic؟",
        "money": [
            "<strong>تكامل Deep Research + قالب تقرير + جدولة:</strong> 5–10 أيام — 640–5120 دولار/عميل.",
            "<strong>8 تقارير مخصّصة شهريًا مع مراجعة محلل:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>حزمة 12 موجّه بحث لقطاعات (طاقة، صحة، تجزئة):</strong> — 58–232 دولار/حزمة.",
            "<strong>ورشة «وكيل بحث دون إرهاق السياق»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Google", "Interactions", "Deep", "Research", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Gentoro OneMCP Arabic، Mistral Devstral 2 Arabic، "
        "ToolHive vMCP Arabic، Google Interactions API Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 9 ديسمبر 2026 | منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 9 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 9 ديسمبر 2026 — 12 منتصف الليل (UTC)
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