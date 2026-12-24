#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 374-24-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 374
FILE_STEM = f"{EDITION_NUM}-24-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Zencoder Zenflow Arabic · Patronus Generative Simulators Arabic · "
    "Kilo App Builder Arabic · Trimble SketchUp AI Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Zencoder Zenflow Arabic الذي يحوّل فوضى «البرمجة بالإحساس» إلى خط تجميع هندسي "
    "— تخطيط وتنفيذ واختبار ومراجعة متعددة النماذج في ساندبوكسات معزولة، إلى "
    "Patronus Generative Simulators Arabic وعوالم تدريب حيّة تُولّد مهامًا وقواعد "
    "وتقييمًا دون تشبع المعايير الثابتة، ومن Kilo App Builder Arabic الذي ينتج "
    "تطبيقات ويب حية من محادثة ثم ينشرها بضغطة واحدة قبل نقل الكود إلى IDE، إلى "
    "Trimble SketchUp AI Arabic بأدوات AI Render وAI Assistant لتحويل النموذج "
    "ثلاثي الأبعاد إلى صور واقعية وأجسام قابلة للتحرير — أربع قصص صباحية في 24 "
    "ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع أول فنجان!"
)

HERO_SUB = (
    "صباح فرق الهندسة والمعماريين وروّاد المنتجات: اليوم الجودة لا تُشترى بالسرعة "
    "وحدها بل بالتنسيق والتحقق، ووكلاء التدريب يحتاجون «عالمًا يتغيّر» لا امتحانًا "
    "مكررًا، ومولّدو التطبيقات يصبحون جسرًا بين الفكرة والإنتاج لا عرضًا خاليًا، "
    "ومصممو الواقع ثلاثي الأبعاد يكسبون وقتًا أمام العميل بصور جاهزة من نفس "
    "الملف. أربع أخبار عالمية بأسلوب عربي يشدّ الانتباه، مع صندوق ذهبي لكل خبر "
    "يُحوّل الخبر إلى خطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Zencoder Zenflow Arabic: منطقة تنسيق برمجي مجانية — وكلاء يخطّطون "
            "ويختبرون ويراجعون بعضهم عبر OpenAI وClaude وGemini!"
        ),
        "lead": (
            "«الكود يبدو صحيحًا — ثم ينهار في الإنتاج بعد أسبوع من التعديلات». "
            "في 16 ديسمبر 2025، أطلقت <strong>Zencoder</strong> تطبيق سطح المكتب "
            "<strong>Zencoder Zenflow Arabic</strong> مجانًا: منصة تنسيق تهدف لنقل "
            "الفرق من البرمجة العشوائية بالمطالبات إلى هندسة مدعومة بالذكاء "
            "الاصطناعي. يعتمد Zenflow على أربع ركائز: سير عمل منظّم "
            "(تخطيط ← تنفيذ ← اختبار ← مراجعة)، تطويرًا موجّهًا بالمواصفات "
            "Technical Spec يمنع انحراف التكرارات، <strong>تحققًا متعدد الوكلاء</strong> "
            "حيث يراجع نموذج مختلف كودًا كتبه آخر (مثلاً Claude يراجع مخرجات OpenAI)، "
            "وتنفيذًا متوازيًا في ساندبوكسات معزولة لعدة ميزات دفعة واحدة. بيانات "
            "داخلية تتحدث عن تحسّن نحو 20٪ في صحة الكود ورفع نحو 54٪ في نجاح "
            "المهام عند المراجعة عبر نماذج متنوعة. للوكالات العربية: بِع «خط تجميع "
            "Zenflow» كحوكمة جودة قبل أن يغرق العميل في ديون تقنية."
        ),
        "why": (
            "لماذا يهمّك: فرق تطوير تضرب سقف الإنتاجية بلا هيكل؛ CTO يطلب "
            "قابلية تدقيق؛ عملاء حساسون للبيانات يريدون نماذج متعددة لا اعتمادًا "
            "على بوت واحد؛ إضافات VS Code وIntelliJ تجلب التنسيق داخل بيئة المطوّر."
        ),
        "caps": (
            "القدرات الأساسية: Zenflow Desktop؛ تنسيق AI؛ SDD؛ تحقق متعدد النماذج؛ "
            "تنفيذ متوازٍ؛ OpenAI وAnthropic وGoogle؛ مجاني؛ 16 ديسمبر 2025؛ "
            "zencoder.ai/zenflow؛ مناسب للوكالات والفرق المؤسسية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع Zenflow» — مواصفات + خط أنابيب مراجعة "
            "+ تدريب فريق 8–15 مطوّرًا — خلال 7–10 أيام بـ1950–8400 دولار لشركة "
            "تقنية أو فنتك."
        ),
        "money_title": "💡 كيف تربح من Zencoder Zenflow Arabic؟",
        "money": [
            "<strong>تصميم سير عمل Zenflow مخصّص مع مواصفات وبوابات جودة:</strong> 7–12 يومًا — 1950–8400 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة دورية وضبط قوالب SDD للمشاريع العربية:</strong> — 320–1380 دولار/فريق/شهر.",
            "<strong>ورشة «من مطالبة عشوائية إلى خط تجميع» لقادة الهندسة:</strong> — 62–248 دولار/مقعد.",
            "<strong>حزمة قوالب مواصفات عربية (إصلاح أخطاء، ميزة، إعادة هيكلة):</strong> — 48–192 دولار.",
        ],
        "tags": ["Zencoder", "Zenflow", "Orchestration", "SDD", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Patronus Generative Simulators Arabic: عوالم تدريب تتجدّد — مهام "
            "وأدوات ومكافآت تُولَّد مع صعوبة متكيّفة لتجنّب «غش المعايير»!"
        ),
        "lead": (
            "«الوكيل يحصل على 95٪ في الاختبار — ثم يفشل في 63٪ من المهام المعقّدة "
            "في الواقع». في 17 ديسمبر 2025، أعلنت <strong>Patronus AI</strong> عن "
            "<strong>Patronus Generative Simulators Arabic</strong>: بيئات محاكاة "
            "تكيّفية تُنشئ مهامًا وسيناريوهات وقواعد عالمٍ افتراضي ودوال مكافأة "
            "قابلة للتحقق على الطاير — بدل معايير ثابتة تتشبع عندما تتحسّن "
            "النماذج. معمارية متعددة الوكلاء تحدّد الصعوبة، تولّد جداول زمنية "
            "وأدوات مطابقة، تفلتر المهام بمنهج تعليمي، ثم تُقيّم مسارات التنفيذ. "
            "تقدّم الشركة أيضًا مفهوم <strong>ORSI</strong> (تحسين ذاتي تكراري "
            "مفتوح) حيث يتعلّم الوكيل من التفاعل دون إعادة تدريب كاملة بين كل "
            "محاولة. نتائج أولية تظهر رفعًا بنحو 10–20٪ في إنجاز مهام هندسة "
            "برمجيات وخدمة عملاء وتحليل مالي. للمستشارين العرب في الذكاء "
            "الاصطناعي: بِع «مختبر تدريب وكيل» قبل أن تشتري المؤسسة وكيلًا "
            "لم يُختبر إلا على أسئلة قديمة."
        ),
        "why": (
            "لماذا يهمّك: مختبرات النماذج تحتاج بيئات بلاستيكية؛ شركات تبني "
            "وكلاء قطاعية تريد تقييمًا يعكس انقطاعات ومتطلبات متغيّرة؛ تجنّب "
            "reward hacking عبر أهداف متحركة؛ تكامل مع Glider كحكم وPercival "
            "للتحسين."
        ),
        "caps": (
            "القدرات الأساسية: Generative Simulators؛ RL Environments؛ ORSI؛ "
            "منهج تكيّفي؛ توليد مهام وأدوات؛ مكافآت قابلة للتحقق؛ 17 ديسمبر "
            "2025؛ هندسة برمجيات وخدمة عملاء ومالية؛ مناسب للمختبرات والمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «عالم تدريب قطاعك» — تعريف صعوبة + 30 مهمة "
            "مولّدة + تقرير مكافآت — خلال 12–18 يومًا بـ2600–10800 دولار لبنك "
            "أو اتصالات أو منصة SaaS."
        ),
        "money_title": "💡 كيف تربح من Patronus Generative Simulators Arabic؟",
        "money": [
            "<strong>بناء بيئة تدريب وتقييم وكيل لقطاع عربي (دعم، مالية، تقنية):</strong> 12–18 يومًا — 2600–10800 دولار/عميل.",
            "<strong>اشتراك ربع سنوي: تحديث صعوبة المهام ومراقبة تشبع المعايير:</strong> — 880–3200 دولار/مشروع/ربع.",
            "<strong>ورشة «لماذا يفشل وكيلك خارج الاختبار» لفرق المنتج:</strong> — 68–265 دولار/مقعد.",
            "<strong>دليل عربي لتصميم مكافآت قابلة للتحقق في محاكاة الوكلاء:</strong> — 55–210 دولار.",
        ],
        "tags": ["Patronus", "RL", "Simulators", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Kilo App Builder Arabic: من وصف بالعربية إلى تطبيق ويب حيّ — "
            "معاينة فورية ونشر وURL إنتاجي ثم تصدير إلى Kilo Code!"
        ),
        "lead": (
            "«المولّد أعطاني واجهة جميلة — لكن المهندس رفض الكود». في 22 ديسمبر "
            "2025، أطلقت <strong>Kilo</strong> (Kilo Code) منتج "
            "<strong>Kilo App Builder Arabic</strong> ضمن منصة الهندسة الوكيلية: "
            "تبني مواقع وتطبيقات ويب عبر محادثة لغة طبيعية مع <strong>معاينة "
            "حية</strong> تتحدّث مع كل رسالة — ليس mockupًا بل التطبيق الفعلي "
            "قابل النقر. بعد التكرار («اجعل التنقل ثابتًا»، «أضف وضعًا ليليًا»، "
            "«اربط API واعرض جدولًا»)، تضغط <strong>Deploy</strong> فتحصل على "
            "رابط إنتاجي. الفارق التسويقي: نفس الكود يُصدَّر إلى <strong>Kilo "
            "Code</strong> في VS Code أو JetBrains أو CLI مع Orchestrator وManaged "
            "Indexing دون فقدان السياق — من الفكرة إلى كود قابل للصيانة. تسعير "
            "استهلاكي بالاعتمادات يبدأ بحد أدنى منخفض. للمستقلين العرب: بِع "
            "«حزمة MVP في 48 ساعة» لروّاد أعمال قبل عرض المستثمر."
        ),
        "why": (
            "لماذا يهمّك: بديل عملي لـ Lovable وBolt مع مسار هندسي لاحق؛ وكالات "
            "تقلّل زمن النماذج الأولية؛ مؤسسون يريدون كودًا يُسلَّم لفريق داخلي؛ "
            "أكثر من 750 ألف مهندس على منصة Kilo Code كقاعدة مستخدمين."
        ),
        "caps": (
            "القدرات الأساسية: App Builder؛ معاينة حية؛ نشر بنقرة؛ تصدير Kilo "
            "Code؛ Orchestrator؛ لوحات وصفحات هبوط؛ أدوات تفاعلية؛ 22 ديسمبر "
            "2025؛ تسعير استهلاكي؛ مناسب للوكالات والمؤسسين."
        ),
        "creators": (
            "للمبدعين العرب: عرض «فكرة إلى إنتاج في 3 أيام» — واجهة عربية + "
            "نشر + تسليم مستودع — بـ1400–6200 دولار لشركة ناشئة أو قسم رقمي."
        ),
        "money_title": "💡 كيف تربح من Kilo App Builder Arabic؟",
        "money": [
            "<strong>بناء وتسليم تطبيق ويب من App Builder مع تصدير لمتابعة هندسية:</strong> 3–7 أيام — 1400–6200 دولار/عميل.",
            "<strong>اشتراك شهري: توسعات وميزات جديدة ومراقبة النشر:</strong> — 290–1180 دولار/منتج/شهر.",
            "<strong>دورة «من المحادثة إلى MVP قابل للتسليم» للمؤسسين العرب:</strong> — 55–220 دولار/مقعد.",
            "<strong>مكتبة مطالبات عربية لصفحات هبوط ولوحات بيانات:</strong> — 42–165 دولار.",
        ],
        "tags": ["Kilo", "App Builder", "Deploy", "Vibe to Prod", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Trimble SketchUp AI Arabic: AI Render وAI Assistant — صور واقعية "
            "من المشهد ثلاثي الأبعاد وأجسام مولّدة من نص أو صورة في ثوانٍ!"
        ),
        "lead": (
            "«العميل يريد صورة واقعية غدًا — والرندر التقليدي يحتاج أسبوعًا». "
            "في 9–10 ديسمبر 2025، أطلقت <strong>Trimble</strong> حزمة "
            "<strong>Trimble SketchUp AI Arabic</strong> مع إصدار Desktop "
            "<strong>2026.1</strong>: <strong>AI Render</strong> (تطور أداة Diffusion "
            "سابقًا) يجمع منظر النموذج النشط مع مطالبة نصية أو أنماط جاهزة "
            "لتوليد صور فوتو واقعية خلال ثوانٍ — مع صور مرجعية، إعادة رسم "
            "Inpainting، ومطالبات سلبية. <strong>AI Assistant</strong> يتضمن "
            "مساعد مساعدة داخل التطبيق و<strong>Generate Object</strong> لتحويل "
            "نص أو صورة إلى جسم ثلاثي الأبعاد بقوام PBR داخل SketchUp. نظام "
            "<strong>AI Credits</strong>: خطة Go نحو 100 رصيد شهريًا، Pro نحو 150، "
            "Studio نحو 200؛ AI Render يستهلك نحو 5 رصيد للصورة وGenerate Object "
            "نحو 30. إضافة اختيارية تمنح نحو 1500 رصيد إضافي شهريًا. للمعماريين "
            "والمصممين العرب: بِع «باقة عرض عميل» — نموذج + 12 صورة نهائية "
            "بأنماط متعددة قبل اجتماع المراجعة."
        ),
        "why": (
            "لماذا يهمّك: تقليل برامج الرندر المنفصلة؛ تسريع عروض المفاهيم "
            "للمكاتب الصغيرة؛ تعليم هندسة معمارية وتصميم داخلي؛ فرصة إدارة "
            "رصيد AI للعملاء كخدمة."
        ),
        "caps": (
            "القدرات الأساسية: SketchUp 2026.1؛ AI Render؛ AI Assistant؛ "
            "Generate Object؛ AI Credits؛ Inpainting؛ Reference Images؛ "
            "9–10 ديسمبر 2025؛ Trimble؛ مناسب للمعماريين والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «يوم عرض» — جلسة SketchUp + 20 صورة AI Render "
            "منسّقة — خلال 1–2 أيام بـ650–2800 دولار لمكتب تصميم أو مطوّر عقاري."
        ),
        "money_title": "💡 كيف تربح من Trimble SketchUp AI Arabic؟",
        "money": [
            "<strong>تسليم حزمة تصوير AI لمشروع عميل (مفاهيم + نهائي):</strong> 1–3 أيام — 650–2800 دولار/مشروع.",
            "<strong>اشتراك شهري: إدارة رصيد AI Render وتنسيق أنماط العلامة:</strong> — 220–920 دولار/مكتب/شهر.",
            "<strong>ورشة «رندر بالذكاء الاصطناعي داخل SketchUp» للمصممين العرب:</strong> — 48–195 دولار/مقعد.",
            "<strong>مكتبة أنماط مطالبات عربية (داخلي، خارجي، ضيافة، تجزئة):</strong> — 38–155 دولار.",
        ],
        "tags": ["Trimble", "SketchUp", "AI Render", "3D", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 24 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 24 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 24 ديسمبر 2026 — 08 صباحًا (UTC)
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