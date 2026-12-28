#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 387-28-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 387
FILE_STEM = f"{EDITION_NUM}-28-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "IBM CUGA Arabic · Videotok 2.0 Arabic · "
    "Powtoon Enterprise AI Video Arabic · Adwave Agentic Editing Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من IBM CUGA Arabic حيث يُطلق أبحاث IBM وكيلًا مؤسسيًا قابلاً للتهيئة "
    "على Hugging Face بترخيص Apache 2.0 ويُتصدر AppWorld وWebArena، إلى Videotok 2.0 "
    "Arabic الذي يعيد البناء بالكامل كوكلاء إنتاج فيديو تضبط الهوية مرة واحدة "
    "ثم تُنجز السيناريو والصور والأفاتار والمونتاج، ومن Powtoon Enterprise AI "
    "Video Arabic المنصّة الموحّدة التي تجمع HeyGen وGemini وElevenLabs وGoogle "
    "Veo في بيئة حوكمة ISO27001، إلى Adwave Agentic Editing Arabic المحرّر "
    "الوكيلي الذي يقترح الخطوات قبل أن تسأل — أربع قصص مسائية في 28 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء ما قبل العشاء!"
)

HERO_SUB = (
    "مساء صنّاع المحتوى ومديري التسويق والوكالات: الوكلاء أصبحت إطارات مفتوحة "
    "قابلة للاستضافة، والفيديو أصبح خط إنتاج وكيليًا لا أداة لقطات، والمؤسسات "
    "أصبحت تريد منصة واحدة بدل عشر اشتراكات، والمونتاج أصبح زميلًا يقود "
    "المشهد لا بوتًا ينتظر أوامر. أربع أخبار عالمية بأسلوب عربي جذّاب، مع "
    "صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "IBM CUGA Arabic: وكيل عام قابل للتهيئة — دفتر مهام ديناميكي "
            "واستعادة من الفشل وApache 2.0 على Hugging Face!"
        ),
        "lead": (
            "«الوكيل نجح في الخطوة الأولى — ثم تعطّل عند استدعاء الأداة الخاطئة "
            "ولا يعرف كيف يعود». في 21 ديسمبر 2025، أطلقت "
            "<strong>IBM Research</strong> إطار <strong>IBM CUGA Arabic</strong> "
            "(Configurable Generalist Agent) علنًا عبر <strong>Hugging Face Spaces</strong> "
            "ومستودع <strong>GitHub</strong> تحت رخصة <strong>Apache 2.0</strong>. "
            "CUGA وكيل مؤسسي لمهام متعددة الخطوات عبر الويب وواجهات البرمجة: "
            "يُفسّر النية إلى هدف، يُقسّمها إلى مهام فرعية في "
            "<strong>دفتر مهام ديناميكي</strong> يسمح بإعادة التخطيط عند الفشل، "
            "ويُشغّل وكلاء متخصصين (مثل وكيل API) داخل حلقة تفكير تُولّد شبه-كود "
            "قبل التنفيذ في <strong>ساندبوكس آمن</strong>. يتكامل مع "
            "<strong>OpenAPI</strong> و<strong>MCP</strong> و<strong>LangChain</strong> "
            "ويظهر في <strong>Langflow</strong> كويدجت جاهز. على معايير "
            "<strong>AppWorld</strong> و<strong>WebArena</strong> يُظهر أداءً قويًا "
            "في المهام طويلة الأفق واستخدام الأدوات. للوكالات العربية: بِع نشر "
            "CUGA مُستضافًا مع سياسات أدوات لقطاع العملاء بدل بناء وكيل من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل هشاشة الأطر المقترنة بأداة واحدة؛ يوفّر أوضاع "
            "استدلال تُوازن التكلفة والدقة؛ يدعم الاستعادة التلقائية في الوضع "
            "الدقيق؛ مفتوح المصدر للتخصيص؛ يتصل ببنية الوكلاء الحالية عبر MCP."
        ),
        "caps": (
            "القدرات الأساسية: IBM CUGA؛ Apache 2.0؛ Hugging Face؛ دفتر مهام؛ "
            "إعادة تخطيط؛ ساندبوكس؛ AppWorld؛ WebArena؛ Langflow؛ OpenAPI؛ MCP؛ "
            "21 ديسمبر 2025؛ وكلاء مؤسسية؛ أتمتة عمليات."
        ),
        "creators": (
            "للمبدعين العرب: مسار «CUGA + 5 أدوات CRM عربية» مع مراقبة وتسليم "
            "إنتاج — خلال 10–16 يومًا بـ2100–8400 دولار لشركة خدمات أو بنك إقليمي."
        ),
        "money_title": "💡 كيف تربح من IBM CUGA Arabic؟",
        "money": [
            "<strong>نشر CUGA مُستضاف مع سجل أدوات وسياسات قطاعية:</strong> 10–16 يومًا — 2100–8400 دولار/مشروع.",
            "<strong>اشتراك شهري: ضبط أوضاع الاستدلال ومراقبة فشل المهام:</strong> — 480–1900 دولار/شهر.",
            "<strong>مكتبة 15 سيناريو CUGA (خدمة عملاء، تقارير، تكامل API):</strong> — 80–320 دولار.",
            "<strong>ورشة «من Langflow إلى وكيل CUGA إنتاجي»:</strong> — 70–280 دولار/مقعد.",
        ],
        "tags": ["IBM", "CUGA", "Open Source", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Videotok 2.0 Arabic: وكلاء فيديو وليس أداة مونتاج — "
            "هوية العلامة مرة واحدة ثم إنتاج تلقائي للبراندات العالمية!"
        ),
        "lead": (
            "«كل فيديو يحتاج أسبوع تنسيق بين الكاتب والمصمم والمونتير — والحملة "
            "تنتهي غدًا». في 17 ديسمبر 2025، أطلق فريق <strong>Videotok</strong> "
            "<strong>Videotok 2.0 Arabic</strong> مع إعادة بناء كاملة للمنتج: لم "
            "يعُد مجرد مولّد فيديو، بل <strong>وكلاء إنتاج إبداعي</strong> للعلامات "
            "والتجارة الإلكترونية والمبدعين. تضبط نمط العلامة والألوان والنبرة مرة "
            "واحدة، ثم يتولى الوكلاء السيناريو والمشاهد والأفاتار والتعليق الصوتي "
            "والمونتاج — مع تحكم يدوي لكل إطار. العلامات مثل <strong>Bosch</strong> "
            "و<strong>Desigual</strong> و<strong>Mondadori</strong> تستخدم المنصّة "
            "بالفعل، ما يُشير إلى نضج المسار الوكيلي في التسويق. للوكالات العربية: "
            "بِع «خط إنتاج فيديو شهري» مبني على Videotok بدل فرق مونتاج متفرقة."
        ),
        "why": (
            "لماذا يهمّك: يُخفّض تكلفة الفيديو المتكرر للمتاجر؛ يُوحّد الهوية "
            "البصرية؛ يُسرّع حملات السوشيال؛ يُناسب التجارة الإلكترونية والدروب "
            "شيبينغ؛ يفتح اشتراكات إنتاج لا مشاريع لمرة واحدة."
        ),
        "caps": (
            "القدرات الأساسية: Videotok 2.0؛ وكلاء فيديو؛ هوية علامة؛ سيناريو؛ "
            "أفاتار؛ صوت؛ مونتاج؛ 17 ديسمبر 2025؛ Product Hunt؛ علامات عالمية؛ "
            "تجارة إلكترونية؛ محتوى تسويقي."
        ),
        "creators": (
            "للمبدعين العرب: باقة «30 ريل شهريًا» لمتجر إلكتروني خليجي — سير عمل "
            "Videotok + تعليق عربي — خلال 5–7 أيام إعداد أولي بـ800–6500 دولار/شهر."
        ),
        "money_title": "💡 كيف تربح من Videotok 2.0 Arabic؟",
        "money": [
            "<strong>تهيئة هوية Videotok + خط إنتاج 4 تنسيقات (ريل، ستوري، إعلان، شرح):</strong> 5–9 أيام — 1200–4800 دولار/عميل.",
            "<strong>اشتراك شهري: إنتاج فيديوهات مع مراجعة بشرية:</strong> — 650–5200 دولار/شهر.",
            "<strong>قالب 12 سيناريو فيديو لقطاعات عربية (عطور، تقنية، عقار):</strong> — 65–260 دولار.",
            "<strong>دورة «وكلاء فيديو للتسويق بدون استوديو»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Videotok", "Video Agents", "Marketing", "E-commerce", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Powtoon Enterprise AI Video Arabic: منصّة واحدة لـ HeyGen "
            "وGemini وElevenLabs وGoogle Veo — ائتمان موحّد وحوكمة ISO27001!"
        ),
        "lead": (
            "«كل قسم اشترى أداة فيديو مختلفة — والأمن والميزانية في فوضى». في "
            "12 ديسمبر 2025، أطلقت <strong>Powtoon</strong> منصّة "
            "<strong>Powtoon Enterprise AI Video Arabic</strong> الموحّدة بعد "
            "18 شهرًا من البحث والتطوير: بيئة مؤسسية واحدة تجمع محركات "
            "<strong>HeyGen</strong> و<strong>Gemini</strong> و<strong>ElevenLabs</strong> "
            "و<strong>Google Veo</strong> و<strong>Nano Banana</strong> في نظام "
            "مرن بدل انتشار عشر اشتراكات منفصلة. الإطار متوافق مع "
            "<strong>ISO27001</strong> و<strong>GDPR</strong> لفرق الامتثال، مع "
            "<strong>أفاتار واقعية</strong> وتوليد فيديو سينمائي وترجمة آلية "
            "وتحرير كامل تحت <strong>تحكم مركزي للعلامة</strong> وائتمان موحّد "
            "للموظفين. للمؤسسات العربية الكبيرة: فرصة بيع «تشغيل وإدارة Powtoon "
            "مؤسسي» كبديل لتتبع عشرات عقود الذكاء الاصطناعي."
        ),
        "why": (
            "لماذا يهمّك: يُقلّص تكرار الشراء والتدقيق الأمني؛ يُوحّد تجربة "
            "الموظفين؛ يجمع أفضل محركات في مكان واحد؛ يُناسب التدريب والتواصل "
            "الداخلي والتسويق؛ يفتح عقود تنفيذ طويلة مع فرق الموارد البشرية."
        ),
        "caps": (
            "القدرات الأساسية: Powtoon؛ منصّة موحّدة؛ HeyGen؛ Gemini؛ ElevenLabs؛ "
            "Google Veo؛ ISO27001؛ GDPR؛ أفاتار؛ ترجمة؛ ائتمان موحّد؛ 12 ديسمبر "
            "2025؛ مؤسسات؛ حوكمة علامة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «مركز فيديو ذكاء اصطناعي داخلي» على Powtoon "
            "مع دليل موظفين عربي — خلال 14–21 يومًا بـ3500–14000 دولار لشركة "
            "قطاعية أو جامعة."
        ),
        "money_title": "💡 كيف تربح من Powtoon Enterprise AI Video Arabic؟",
        "money": [
            "<strong>تنفيذ Powtoon مؤسسي (علامة + أدوار + تدريب):</strong> 14–21 يومًا — 3500–14000 دولار/مشروع.",
            "<strong>اشتراك شهري: إنتاج فيديوهات تدريب وتواصل داخلي:</strong> — 900–3600 دولار/شهر.",
            "<strong>مكتبة 20 قالب فيديو عربي متوافق مع Powtoon:</strong> — 90–360 دولار.",
            "<strong>ورشة «حوكمة فيديو الذكاء الاصطناعي للمؤسسات»:</strong> — 85–340 دولار/مقعد.",
        ],
        "tags": ["Powtoon", "Enterprise", "Video", "Compliance", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Adwave Agentic Editing Arabic: محرّر فيديو وكيلي يقودك — "
            "أدوات متخصصة للنص واللون والصوت قبل أن تطلب التعديل!"
        ),
        "lead": (
            "«المحرّر القديم ينتظر أمرك — وأنت لا تعرف ماذا تطلب». في 18 ديسمبر "
            "2025، أعلنت <strong>Adwave</strong> عن "
            "<strong>Adwave Agentic Editing Arabic</strong>: الجيل التالي بعد "
            "محرّر الدردشة التفاعلي نحو <strong>تحرير وكيلي</strong> يملك "
            "المبادرة. الذكاء الاصطناعي لا يُجيب فقط، بل يُفكّر مسبقًا ويُجزّئ "
            "الطلبات المعقّدة ويختار الأداة المناسبة ويقترح خيارات قبل أن يفتح "
            "المستخدم الفم. خلف المشهد: أدوات متخصصة للنص والألوان والصوت "
            "والموسيقى وتحليل المشاهد — ما يُحوّل إعلانات قصيرة من لعبة تخمين "
            "إلى سير عمل موجّه. الإطلاق متاح لجميع مستخدمي Adwave في محرّر "
            "الإعلانات. لوكالات الأداء العربية: بِع حزمة «تحسين إعلان فيديو "
            "وكيلي» كخدمة أسبوعية سريعة."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع تعديلات الإعلانات المتكررة؛ يُقلّل اعتماد العميل "
            "على خبرة المونتير؛ يُحسّن معدلات الاختبار A/B؛ يُناسب فرق الأداء "
            "الصغيرة؛ يفتح اشتراكات تحسين مستمر."
        ),
        "caps": (
            "القدرات الأساسية: Adwave؛ تحرير وكيلي؛ أدوات متخصصة؛ نص؛ لون؛ صوت؛ "
            "موسيقى؛ تحليل مشاهد؛ 18 ديسمبر 2025؛ إعلانات فيديو؛ واجهة جديدة؛ "
            "مستخدمون حاليون."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «5 إعلانات مُحسّنة أسبوعيًا» عبر Adwave وكيلي "
            "— خلال 3–5 أيام إعداد أولي بـ1100–4400 دولار/شهر لمتجر أو مطعم سلسلة."
        ),
        "money_title": "💡 كيف تربح من Adwave Agentic Editing Arabic؟",
        "money": [
            "<strong>إعداد حساب Adwave + سير تحسين وكيلي لحملة فيديو:</strong> 3–6 أيام — 950–3800 دولار/عميل.",
            "<strong>اشتراك شهري: اختبارات A/B وكيلية على إعلانات قصيرة:</strong> — 550–2200 دولار/شهر.",
            "<strong>قائمة 25 طلب تحرير وكيلي جاهز للإعلانات العربية:</strong> — 50–200 دولار.",
            "<strong>ورشة «من ردّ فعل إلى قيادة: تحرير وكيلي»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Adwave", "Agentic", "Video Ads", "Creative", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 28 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 28 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 28 ديسمبر 2026 — 04 مساءً (UTC)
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