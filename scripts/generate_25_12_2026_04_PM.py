#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 378-25-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 378
FILE_STEM = f"{EDITION_NUM}-25-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AWS Frontier Agents Arabic · Opera Neon ODRA Arabic · "
    "Agentic AI Foundation AGENTS.md Arabic · Coforge EvolveOps AI Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من AWS Frontier Agents Arabic حيث يعمل Kiro كمطوّر افتراضي يحافظ على السياق عبر "
    "الجلسات ويُنهي مهامًا تمتدّ لساعات، وAWS Security Agent يراجع التصاميم والكود "
    "كمهندس أمن، وAWS DevOps Agent يُطفئ الحرائق التشغيلية قبل أن يستيقظ الفريق، إلى "
    "Opera Neon ODRA Arabic المتصفّح الوكيلي ببحث عميق في دقيقة واحدة ووكلاء Chat "
    "وDo وMake تحت اشتراك واحد، ومن Agentic AI Foundation AGENTS.md Arabic المعيار "
    "المفتوح الذي تبرعت به OpenAI تحت Linux Foundation ليُوجّه الوكلاء داخل كل "
    "مستودع، إلى Coforge EvolveOps AI Arabic بثمانية وعشرين شخصية وكيل لعمليات IT "
    "مستقلة — أربع قصص مسائية في 25 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء "
    "سهرة العيد قبل أول اجتماع بعد الإجازة!"
)

HERO_SUB = (
    "مساء صنّاع البنية والمنتجات: الوكلاء لم تعد مساعدات لجلسة واحدة — أصبحت زملاء "
    "يُنجزون مشاريعًا كاملة، والمتصفّح أصبح مختبرًا لأحدث النماذج والبحث الموثّق، "
    "والمعايير المفتوحة تُحوّل تعليمات المشروع إلى أصل قابل للبيع. أربع أخبار عالمية "
    "بأسلوب عربي يأسر من العنوان، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "AWS Frontier Agents Arabic: ثلاثة وكلاء حدّ — Kiro يبرمج، Security "
            "يختبر، DevOps يُصلح — يعملون أيامًا دون إشراف مستمر!"
        ),
        "lead": (
            "«المهمة تحتاج أسبوعًا والفريق يريد أربع ساعات فقط لكل مشروع جانبي». في 2 "
            "ديسمبر 2025، أعلنت <strong>AWS</strong> عن فئة جديدة: <strong>AWS Frontier "
            "Agents Arabic</strong> — وكلاء مستقلون، قابلون للتوسّع، يعملون ساعات أو "
            "أيام دون تدخل مستمر. الأول <strong>Kiro autonomous agent</strong>: مطوّر "
            "افتراضي يحتفظ بسياق دائم عبر الجلسات، يتعلّم من طلبات السحب وتعليقاتك، "
            "يُعالج الأخطاء ويُحسّن تغطية الاختبارات، ويمتدّ التغيير الواحد عبر "
            "مستودعات متعددة — تُسند المهام من <strong>GitHub</strong> فيرجع بمسودات "
            "وتعديلات مقترحة. الثاني <strong>AWS Security Agent</strong>: يراجع "
            "وثائق التصميم وطلبات السحب وفق معايير أمن مؤسستك وليس قوائم عامة، "
            "ويُجرّي اختبار اختراق كجزء من دورة التطوير. الثالث <strong>AWS "
            "DevOps Agent</strong>: يستجيب للحوادث، يتتبّع علاقات المكوّنات، ويمنع "
            "تكرارها — للشركات العربية التي تبني على السحابة وتريد إنتاجية بشرية "
            "مركّزة على الابتكار لا على الإطفاء الليلي."
        ),
        "why": (
            "لماذا يهمّك: يُحرّر المهندسين من مهام متعددة المستودعات الطويلة؛ يُدمج "
            "الأمن من التصميم لا من مراجعة لاحقة؛ يقلّل زمن الحوادث قبل أن يراه "
            "العميل؛ يفتح خدمات «فريق وكلاء كخدمة» للشركات الناشئة؛ مناسب لمن يبيع "
            "استشارات AWS وممارسات DevSecOps."
        ),
        "caps": (
            "القدرات الأساسية: Kiro autonomous agent؛ AWS Security Agent؛ AWS DevOps "
            "Agent؛ سياق دائم؛ مهام متعددة المستودعات؛ معايير أمن مخصّصة؛ اختبار "
            "اختراق؛ استجابة حوادث؛ استقلالية ساعات وأيام؛ 2 ديسمبر 2025؛ GitHub؛ "
            "AWS."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «تشغيل أول Frontier Agent لشركتك الناشئة» — "
            "تقييم، إعداد معايير أمن، وثلاث مهام تجريبية — خلال 12–18 يومًا "
            "بـ1100–4400 دولار لشركة SaaS على AWS."
        ),
        "money_title": "💡 كيف تربح من AWS Frontier Agents Arabic؟",
        "money": [
            "<strong>ورشة وتشغيل Kiro على backlog حقيقي (3 مهام متقاطعة):</strong> 12–18 يومًا — 1100–4400 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة مخرجات الوكلاء وضبط السياسات الأمنية:</strong> — 275–1100 دولار/فريق/شهر.",
            "<strong>تدريب «DevOps Agent ليلة الإنتاج» لفرق SRE:</strong> — 48–192 دولار/مقعد.",
            "<strong>قوالب عربية لمعايير AWS Security Agent (قطاعات مالية، صحة، تجارة):</strong> — 60–240 دولار.",
        ],
        "tags": ["AWS", "Frontier Agents", "Kiro", "DevSecOps", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Opera Neon ODRA Arabic: متصفّح وكيلي بلا قائمة انتظار — بحث عميق "
            "بدقيقة واحدة وGemini 3 Pro وGPT-5.1 باشتراك واحد!"
        ),
        "lead": (
            "«أربع اشتراكات نماذج ومتصفّح لا يفعل شيئًا سوى عرض الصفحات». في 11 "
            "ديسمبر 2025، فتحت <strong>Opera</strong> الوصول العام لـ<strong>Opera "
            "Neon ODRA Arabic</strong> — متصفّح وكيلي تجريبي لمحترفي الذكاء "
            "الاصطناعي بـ19.90 دولارًا شهريًا يشمل أحدث النماذج دون شراء منفصل: "
            "<strong>Gemini 3 Pro</strong> و<strong>GPT-5.1</strong> و<strong>Veo "
            "3.1</strong> و<strong>Nano Banana Pro</strong>. وكلاء <strong>Neon "
            "Chat</strong> و<strong>Do</strong> و<strong>Make</strong> يحجزون رحلات "
            "ويُنشئون مواقعًا ويُحرّرون مستندات؛ و<strong>Opera Deep Research Agent "
            "(ODRA)</strong> يُجري بحثًا عميقًا مع مصادر موثّقة، ووضع «بحث في "
            "دقيقة» يُوازي توظيف عدة باحثين متوازيين — يتصنّف عاليًا في "
            "<strong>DeepResearch Bench</strong> إلى جانب أدوات Google وOpenAI. "
            "محرك <strong>LLM-agnostic</strong> يضيف نماذج جديدة بسرعة؛ للمبدعين "
            "العرب: استوديو «تقرير سوق سريع» قبل كل عرض تقديمي."
        ),
        "why": (
            "لماذا يهمّك: يُجمّع تكلفة النماذج في فاتورة واحدة؛ يُسرّع البحث "
            "الموثّق للاستشاريين والصحفيين؛ يُناسب من يختبر الوكلاء قبل بناء منتج "
            "مخصّص؛ فرصة إعادة بيع «جلسات بحث» للعملاء؛ واجهة عربية عبر المتصفّح "
            "للفرق التي لا تبرمج بعد."
        ),
        "caps": (
            "القدرات الأساسية: Opera Neon؛ ODRA؛ بحث دقيقة واحدة؛ Chat/Do/Make؛ "
            "Gemini 3 Pro؛ GPT-5.1؛ Veo 3.1؛ Nano Banana Pro؛ محرك LLM-agnostic؛ "
            "19.90 دولار/شهر؛ وصول عام 11 ديسمبر 2025؛ DeepResearch Bench؛ "
            "Opera."
        ),
        "creators": (
            "للمبدعين العرب: باقة «10 تقارير بحث شهرية» للمديرين التنفيذيين — "
            "برومبتات عربية + تنسيق + تسليم PDF — خلال 7–12 يوم إعداد أولي "
            "بـ520–2080 دولار لصندوق استثمار أو مكتب إعلام."
        ),
        "money_title": "💡 كيف تربح من Opera Neon ODRA Arabic؟",
        "money": [
            "<strong>خدمة تقارير أسبوعية بـ ODRA (سوق، منافسون، تنظيمات):</strong> 7–12 يوم إعداد — 520–2080 دولار/عميل.",
            "<strong>اشتراك شهري: 4 تقارير «دقيقة واحدة» + 2 عميقة شهريًا:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>ورشة «متصفّح وكيلي لغير المبرمجين» للتسويق والعلاقات العامة:</strong> — 40–160 دولار/مقعد.",
            "<strong>مكتبة 15 برومبت عربي جاهز لبحث القطاعات الخليجية:</strong> — 35–140 دولار.",
        ],
        "tags": ["Opera", "Neon", "ODRA", "Deep Research", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Agentic AI Foundation AGENTS.md Arabic: ملف واحد يُعلّم الوكيل "
            "مشروعك — OpenAI وAnthropic وBlock تحت Linux Foundation!"
        ),
        "lead": (
            "«الوكيل ذكي لكنه يُكرّر أخطاء أمس لأن تعليمات المشروع مبعثرة». في 9 "
            "ديسمبر 2025، شاركت <strong>OpenAI</strong> في تأسيس <strong>Agentic AI "
            "Foundation (AAIF)</strong> تحت <strong>Linux Foundation</strong> مع "
            "<strong>Anthropic</strong> و<strong>Block</strong> وبدعم Google "
            "وMicrosoft وAWS وBloomberg وCloudflare. التبرع الرئيسي من OpenAI: "
            "<strong>Agentic AI Foundation AGENTS.md Arabic</strong> — تنسيق مفتوح "
            "وبسيط يضع تعليمات المشروع وسياقه في ملف <code>AGENTS.md</code> "
            "موحّد يقرأه أي وكيل ترميز بشكل متسق، إلى جانب مساهمات <strong>MCP</strong> "
            "و<strong>goose</strong> لبنية تحتية وكيلية متشابكة. الهدف: حوكمة "
            "محايدة عندما تنتقل الوكلاء من التجارب إلى الإنتاج — للمطوّرين العرب "
            "ووكالات البرمجيات التي تريد بيع «حزمة AGENTS.md احترافية» مع كل مشروع "
            "بدل إعادة شرح القواعد في كل أداة."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد تعليمات الوكيل عبر Cursor وCopilot وClaude Code؛ "
            "يُقلّل تكلفة onboarding للفرق الجديدة؛ يجعل المستودع «قابلًا للبيع» "
            "كمنتج قوالب؛ يعزّز ثقة المؤسسات في معيار مجتمعي؛ فرصة تدريب على "
            "كتابة AGENTS.md للقطاعات المنظّمة."
        ),
        "caps": (
            "القدرات الأساسية: AAIF؛ Linux Foundation؛ AGENTS.md؛ تبرع OpenAI؛ "
            "Anthropic؛ Block؛ MCP؛ goose؛ حوكمة محايدة؛ تعليمات مشروع موحّدة؛ "
            "9 ديسمبر 2025؛ دعم Google/Microsoft/AWS."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «AGENTS.md لمستودعك خلال 48 ساعة» — مقابلة فريق، "
            "توثيق معمارية، قواعد اختبار ونشر — بـ380–1520 دولار لشركة ناشئة أو "
            "مستودع مفتوح المصدر."
        ),
        "money_title": "💡 كيف تربح من Agentic AI Foundation AGENTS.md Arabic؟",
        "money": [
            "<strong>كتابة ومراجع AGENTS.md لثلاثة مستودعات نشطة:</strong> 5–8 أيام — 380–1520 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث AGENTS.md مع كل إصدار رئيسي:</strong> — 95–380 دولار/مستودع/شهر.",
            "<strong>ورشة «معيار الوكلاء في مؤسستك» لقادة الهندسة:</strong> — 55–220 دولار/مقعد.",
            "<strong>قوالب AGENTS.md بالعربية (فنتك، تجارة إلكترونية، SaaS B2B):</strong> — 45–180 دولار.",
        ],
        "tags": ["AAIF", "AGENTS.md", "OpenAI", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Coforge EvolveOps AI Arabic: 28 شخصية وكيل لعمليات IT — خفض "
            "التوقف 25٪ وتكاليف التشغيل 40٪ على السحابة المختلطة!"
        ),
        "lead": (
            "«المنبهات تفيض والفريق يُعالج نفس الحادث للمرة الثالثة هذا الشهر». في 24 "
            "ديسمبر 2025، أطلقت <strong>Coforge</strong> <strong>Coforge EvolveOps AI "
            "Arabic</strong> — منصة عمليات IT وكيلية من الجيل التالي، مبنية على "
            "تقنيات مفتوحة المصدر، تُضخّم استثمارات المراقبة وأتمتة البيانات عبر "
            "أكثر من <strong>28 شخصية وكيل</strong>: SRE، هندسة البنية والسحابة، "
            "الشبكات، Kubernetes، مركز القيادة، إدارة الخدمات، وFinOps — تحلل وتستدل "
            "وتُقرر وتتصرف عبر سيناريوهات معقّدة. تجمع بين نماذج لغوية صغيرة مُضبطة "
            "وديناميكية حتمية؛ تتكامل مع AWS وAzure وGCP وOCI والسحابة الخاصة؛ "
            "وتقدّم حواجز للتبديل بين وضع «إنسان في الحلقة» ووضع مستقل. عملاء "
            "أوليون يُبلغون عن خفض توقف الأنظمة نحو <strong>25٪</strong> وتكاليف "
            "تشغيل IT نحو <strong>40٪</strong> وتسريع كشف الحوادث وحلها نحو "
            "<strong>60٪</strong> — فرصة للمستشارين العرب في التحوّل الرقمي لبيع "
            "«عمليات وكيلية» دون استبدال منصات المراقبة الحالية."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل الإطفاء المتكرر؛ يعمل فوق أدوات المؤسسة الحالية؛ "
            "مفتوح المصدر يُسهّل النشر السريع؛ شخصيات متعددة تغطي دورة حياة IT كاملة؛ "
            "مناسب لشركات الخدمات المُدارة والاستشارات السحابية في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: EvolveOps.AI؛ 28+ شخصية وكيل؛ SLM مُضبط؛ Hybrid Cloud "
            "Manager؛ AWS/Azure/GCP/OCI؛ تكامل observability وITSM؛ حواجز حوكمة؛ "
            "24 ديسمبر 2025؛ Coforge؛ مفتوح المصدر؛ FinOps؛ SRE."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «90 يومًا نحو عمليات وكيلية» — تقييم نضج، نشر "
            "ثلاث شخصيات وكيل، وتقرير عائد — خلال 30–45 يومًا بـ2400–9600 دولار "
            "للمؤسسة متوسطة الحجم."
        ),
        "money_title": "💡 كيف تربح من Coforge EvolveOps AI Arabic؟",
        "money": [
            "<strong>تقييم ونشر 3 شخصيات EvolveOps على بيئة العميل:</strong> 30–45 يومًا — 2400–9600 دولار/عميل.",
            "<strong>اشتراك شهري: ضبط الحواجز ومراجعة قرارات الوكلاء:</strong> — 600–2400 دولار/عميل/شهر.",
            "<strong>تدريب NOC/SRE على «وضع وكيل ليلة العطلة»:</strong> — 50–200 دولار/مقعد.",
            "<strong>دليل عربي لربط EvolveOps مع أدوات المراقبة الشائعة:</strong> — 55–220 دولار.",
        ],
        "tags": ["Coforge", "EvolveOps", "IT Operations", "Agentic", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 25 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 25 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 25 ديسمبر 2026 — 04 مساءً (UTC)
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