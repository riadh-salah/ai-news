#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 384-27-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 384
FILE_STEM = f"{EDITION_NUM}-27-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI GPT-5.2 Arabic · Anthropic Skills Open Standard Arabic · "
    "NVIDIA Nemotron 3 Nano Bedrock Arabic · Amazon Kiro Autonomous Agent Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI GPT-5.2 Arabic حيث يُصمَّم نموذج الحدود الأقوى لساعات من العمل "
    "المهني وللوكلاء طويلي الأمد في ChatGPT وواجهة البرمجة، إلى Anthropic Skills "
    "Open Standard Arabic الذي يجعل مسارات Notion وFigma وCanva مهارات قابلة "
    "للنقل كـMCP، ومن NVIDIA Nemotron 3 Nano Bedrock Arabic حيث موديل مفتوح "
    "بسياق مليون رمز وسحابة أمازون للوكلاء الرخيصة، إلى Amazon Kiro "
    "Autonomous Agent Arabic الذي يتعلّم من طلبات الدمج ويُنجز عبر مستودعات "
    "متعددة كزميل برمجي — أربع قصص مسائية في 27 ديسمبر 2026 لمن يريد أدوات "
    "عالمية ودخلًا يُضيء نهاية يوم الأحد!"
)

HERO_SUB = (
    "مساء روّاد الوكالات ومديري المنتج وفرق الهندسة: الاستدلال أصبح منتجًا "
    "مؤسسيًا، والمهارات أصبحت سوقًا مفتوحًا، والنماذج أصبحت هجينة MoE على "
    "Bedrock، والكود أصبح مهمة يُسندها وكيل يحتفظ بالسياق بين الجلسات. أربع "
    "أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى "
    "خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI GPT-5.2 Arabic: عقل مؤسسي للمهام الطويلة — "
            "جداول وعروض وكود ووكلاء بخطوات متعددة في ChatGPT والـAPI!"
        ),
        "lead": (
            "«المدير يريد عرضًا وملف Excel وملخص اجتماع — والنموذج القديم يتشتت "
            "بعد ثلاث رسائل». في 11 ديسمبر 2025، أعلنت <strong>OpenAI</strong> عن "
            "<strong>GPT-5.2</strong> بإصدارات <strong>Instant</strong> و"
            "<strong>Thinking</strong> و<strong>Pro</strong>، مُصمّمة لساعات من "
            "العمل المعرفي وللوكلاء طويلي الأمد. النموذج يتفوّق في بناء "
            "<strong>جداول بيانات</strong> و<strong>عروض تقديمية</strong> وكتابة "
            "كود وفهم صور وسياقات طويلة واستدعاء أدوات — مع تحسينات على اختبار "
            "<strong>GDPval</strong> عبر 44 مهنة. يقول مستخدمو <strong>ChatGPT "
            "Enterprise</strong> إن الذكاء الاصطناعي يوفر لهم 40–60 دقيقة يوميًا. "
            "للوكالات العربية: GPT-5.2 يعني باقات «مكتب افتراضي» بجودة تنفيذ أقرب "
            "لمخرجات محترف — لا مجرد مسودات نصية."
        ),
        "why": (
            "لماذا يهمّك: يرفع جودة مخرجات B2B؛ يُقلّل دورات المراجعة البشرية؛ "
            "يدعم وكلاء متعددة الخطوات؛ متوافق مع خطط ChatGPT المدفوعة والـAPI؛ "
            "يفتح استشارات تهيئة مؤسسية للأسواق العربية."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2؛ Instant؛ Thinking؛ Pro؛ وكلاء؛ "
            "أدوات؛ رؤية؛ سياق طويل؛ GDPval؛ ChatGPT؛ API؛ 11 ديسمبر 2025؛ "
            "عمل مهني."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مكتب GPT-5.2 للقطاع» — قوالب عروض وجداول "
            "عربية + حوكمة بيانات — خلال 7–10 أيام بـ1200–4800 دولار لشركة "
            "استشارات أو جهة حكومية رقمية."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-5.2 Arabic؟",
        "money": [
            "<strong>تهيئة GPT-5.2 لفرق داخلية (سياسات + قوالب مخرجات):</strong> 7–10 أيام — 1200–4800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة جودة مخرجات وتحسين برومبتات:</strong> — 400–1600 دولار/شهر.",
            "<strong>مكتبة 25 مهمة مهنية (مالية، قانونية، تسويق):</strong> — 60–240 دولار.",
            "<strong>ورشة «من مسودة إلى تسليم عميل» على GPT-5.2:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "GPT-5.2", "Agents", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Anthropic Skills Open Standard Arabic: المهارات معيار مفتوح — "
            "Notion وFigma وCanva كحزم يعمل سير عملها على Claude وغيره!"
        ),
        "lead": (
            "«كل منصة لها برومبتاتها السرّية — ولا نستطيع نقلها بين الأدوات». "
            "في ديسمبر 2025، حوّلت <strong>Anthropic</strong> قدرة <strong>Skills</strong> "
            "إلى <strong>معيار مفتوح</strong>، على غرار فلسفة <strong>MCP</strong>: "
            "المهارة نفسها تُنفَّذ سواء على <strong>Claude</strong> أو منصّات أخرى "
            "تدعم المواصفة. أُطلق <strong>دليل مهارات جاهزة</strong> من شركات مثل "
            "<strong>Notion</strong> و<strong>Canva</strong> و<strong>Figma</strong> "
            "و<strong>Atlassian</strong>، مع أدوات إدارة للمسؤولين لتوفير المهارات "
            "مركزيًا وتحريرها بسهولة أكبر. للفرق العربية التي تبني عمليات تكرارية "
            "(تقارير، تصميم، تذاكر): يمكنك بيع «حزمة مهارات قطاعية» كمنتج رقمي "
            "بدل إعادة شرح نفس السير يدويًا في كل جلسة تدريب."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد المعرفة التشغيلية؛ يقلّل قفل المورّد؛ "
            "يفتح سوق حزم مهارات؛ يُكمّل MCP بسلوك متكرّر؛ يناسب مؤسسات "
            "متعددة الأدوات."
        ),
        "caps": (
            "القدرات الأساسية: Skills؛ معيار مفتوح؛ Notion؛ Figma؛ Canva؛ "
            "Atlassian؛ إدارة مركزية؛ Claude؛ ديسمبر 2025؛ سير عمل؛ "
            "قابلية نقل."
        ),
        "creators": (
            "للمبدعين العرب: «10 مهارات عربية لقطاعك» — موثّقة ومختبرة على Claude "
            "— خلال 5–8 أيام بـ900–3600 دولار لوكالة عمليات أو مركز تدريب."
        ),
        "money_title": "💡 كيف تربح من Anthropic Skills Open Standard Arabic؟",
        "money": [
            "<strong>تصميم حزمة مهارات مؤسسية (عربي + إنجليزي):</strong> 5–8 أيام — 900–3600 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث مهارات ومراجعتها:</strong> — 250–1000 دولار/شهر.",
            "<strong>متجر مهارات قطاعية (قانون، تعليم، تجزئة):</strong> — 40–160 دولار/حزمة.",
            "<strong>تدريب «ابنِ مهارتك الأولى في ساعة»:</strong> — 45–180 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Skills", "Open Standard", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "NVIDIA Nemotron 3 Nano Bedrock Arabic: موديل مفتوح على أمازون — "
            "سياق ضخم وأدوات وMoE لمسارات وكلاء بأقل تكلفة استدلال!"
        ),
        "lead": (
            "«نريد وكيلًا رخيصًا لكنه يتذكّر ملف العميل بالكامل — والفاتورة "
            "تنفجر». في 15 ديسمبر 2025، أعلنت <strong>NVIDIA</strong> عائلة "
            "<strong>Nemotron 3</strong> مفتوحة المصدر، وبحلول 23 ديسمبر أصبح "
            "<strong>Nemotron 3 Nano</strong> متاحًا على <strong>Amazon Bedrock</strong> "
            "مدعومًا بمحرك <strong>Project Mantle</strong> للاستدلال على نطاق واسع. "
            "النموذج الهجين <strong>MoE</strong> بـ30 مليار معاملًا يفعّل 3 مليارات "
            "فقط لكل استعلام، مع نافذة سياق تصل إلى مليون رمز، واستدعاء أدوات "
            "أصلي، وتحكمًا صريحًا في التفكير. للشركات العربية على AWS: مسار "
            "واضح لمنتجات وكلاء متعددة مع تكلفة أقل وتوافق <strong>OpenAI API</strong> "
            "عبر نقاط Bedrock."
        ),
        "why": (
            "لماذا يهمّك: يخفّض تكلفة الاستدلال؛ يدعم وكلاء متعددة؛ "
            "متوافق مع بنية سحابية شائعة في المنطقة؛ مفتوح + مدارس NeMo للتخصيص؛ "
            "يفتح استضافة وكلاء كخدمة."
        ),
        "caps": (
            "القدرات الأساسية: Nemotron 3 Nano؛ Bedrock؛ MoE؛ مليون رمز؛ "
            "أدوات؛ Mantle؛ مفتوح المصدر؛ NeMo؛ 23 ديسمبر 2025؛ "
            "وكلاء؛ AWS."
        ),
        "creators": (
            "للمبدعين العرب: نشر وكيل Bedrock على Nemotron 3 Nano — مراقبة تكلفة "
            "وتخصيص قطاع — خلال 10–14 يومًا بـ1800–7200 دولار لشركة ناشئة "
            "أو مزود SaaS."
        ),
        "money_title": "💡 كيف تربح من NVIDIA Nemotron 3 Nano Bedrock Arabic؟",
        "money": [
            "<strong>نشر وكيل إنتاج على Bedrock + Nemotron:</strong> 10–14 يومًا — 1800–7200 دولار/مشروع.",
            "<strong>اشتراك شهري: تحسين أداء وتقليل توكنات:</strong> — 350–1400 دولار/شهر.",
            "<strong>دليل ضبط MoE للوكلاء العربية:</strong> — 50–200 دولار.",
            "<strong>ورشة NeMo Agent Toolkit + Bedrock:</strong> — 70–280 دولار/مقعد.",
        ],
        "tags": ["NVIDIA", "Nemotron 3", "Amazon Bedrock", "MoE", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Amazon Kiro Autonomous Agent Arabic: زميل برمجي يعمل ساعات — "
            "سياق دائم من GitHub ويتعلّم من مراجعات الدمج عبر مستودعات!"
        ),
        "lead": (
            "«المهندس مشغول والـbacklog ممتلئ — والوكيل السابق ينسى المستودع "
            "بعد كل جلسة». في ديسمبر 2025، ضمن إطلاق <strong>وكلاء AWS "
            "الحدودية</strong>، قدّمت <strong>Amazon</strong> <strong>Kiro Autonomous "
            "Agent</strong>: وكيل يحتفظ بسياق مستمر بين الجلسات ويتعلّم من "
            "<strong>طلبات الدمج</strong> وملاحظات الفريق. يمكن تعيين مهام من "
            "<strong>GitHub</strong> — من فرز الأعطال إلى رفع تغطية الاختبارات — "
            "وقد يمتد التغيير الواحد عبر مستودعات متعددة. الوكيل يعمل بشكل "
            "مستقل لساعات أو أيام كعضو فريق. لشركات البرمجيات العربية وفرق "
            "المنتج البعيدة: Kiro مسار دخل لـ«ضبط وتشغيل وكيل هندسي» مع عقود "
            "صيانة شهرية — لا مجرد تجربة لمرة واحدة."
        ),
        "why": (
            "لماذا يهمّك: يقلّل ضغط الـbacklog؛ يُحسّن جودة الكود تدريجيًا؛ "
            "يناسب فرق متعددة المستودعات؛ يفتح استشارات DevOps/AI؛ "
            "يُكمّل أدوات مثل Codex بسياق AWS."
        ),
        "caps": (
            "القدرات الأساسية: Kiro؛ وكيل مستقل؛ GitHub؛ سياق دائم؛ "
            "طلبات دمج؛ مستودعات متعددة؛ AWS؛ ديسمبر 2025؛ هندسة؛ "
            "عمل لساعات."
        ),
        "creators": (
            "للمبدعين العرب: تشغيل Kiro لفرقة 5–15 مطوّرًا — سياسات، قوالب مهام، "
            "وتدريب مراجعة — خلال 12–18 يومًا بـ2200–8800 دولار لشركة تقنية "
            "أو مقاول حكومي."
        ),
        "money_title": "💡 كيف تربح من Amazon Kiro Autonomous Agent Arabic؟",
        "money": [
            "<strong>إعداد Kiro لمنظمة (سياسات + تكامل GitHub):</strong> 12–18 يومًا — 2200–8800 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة مهام الوكيل وضبط الأداء:</strong> — 500–2000 دولار/شهر.",
            "<strong>مكتبة 20 قالب مهمة هندسية (أعطال، اختبارات، توثيق):</strong> — 55–220 دولار.",
            "<strong>يوم تدريب «الوكيل كزميل في Sprint»:</strong> — 600–2400 دولار/يوم.",
        ],
        "tags": ["Amazon", "Kiro", "GitHub", "Autonomous Agent", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 27 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 27 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 27 ديسمبر 2026 — 04 مساءً (UTC)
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