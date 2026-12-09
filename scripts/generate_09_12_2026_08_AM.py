#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 329-09-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 329
FILE_STEM = f"{EDITION_NUM}-09-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI GPT-5.2 Arabic · Gemini 3 Flash Arabic · "
    "Microsoft Foundry GPT-5.2 Arabic · Google Antigravity Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI GPT-5.2 Arabic الذي يُنجز جداول بيانات وعروضًا وكودًا طويل السياق كأنّه محلّل أول لديك في المكتب، "
    "إلى Gemini 3 Flash Arabic الذي يجمع ذكاء Gemini 3 بسرعة Flash وتكلفة أقل لكل وكيل وكل بحث، "
    "ومن Microsoft Foundry GPT-5.2 Arabic الذي يُحوّل سحابة Azure إلى شريك تنفيذ متعدد الوكلاء مع مخرجات قابلة للتدقيق، "
    "إلى Google Antigravity Arabic الذي يفتح منصة تطوير وكيلية مع Gemini CLI وواجهات vibe coding — "
    "أربع قصص صباحية في 9 ديسمبر 2026 لمن يريد دخلًا من نماذج ديسمبر الحقيقية لا من الحديث فقط!"
)

HERO_SUB = (
    "صباح المؤسسات والمطوّرين العرب: GPT-5.2 يبيع ساعات المحترفين، Flash يُشغّل وكلاءك بميزانية أخف، "
    "Foundry يُرضي قانوني الشركة بمسارات واضحة، وAntigravity يقلّص المسافة بين الفكرة والتطبيق الوكيلي. "
    "أربع أخبار عالمية مع صندوق ذهبي لكل خبر — نثر عربي جذّاب وأفكار ربح قابلة للتنفيذ مع أول فنجان قهوة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "OpenAI GPT-5.2 Arabic: عرضك التالي وكود الإنتاج — النموذج الذي صُمّم لساعات العمل الحقيقية!",
        "lead": (
            "«النموذج السابق جميل في الدردشة لكنه يتعثر في مشروع من أسبوعين». في 11 ديسمبر 2025، أطلقت "
            "<strong>OpenAI</strong> عائلة <strong>OpenAI GPT-5.2 Arabic</strong> عبر ChatGPT وواجهة المطوّرين: "
            "إصدارات Instant وThinking وPro تستهدف العمل المعرفي والوكلاء طويلة المدى. يُحسّن إنشاء جداول "
            "البيانات وبناء العروض التقديمية وكتابة الشيفرة وفهم الصور والسياقات الطويلة واستدعاء الأدوات "
            "وتنفيذ مشاريع متعددة الخطوات. في اختبارات GDPval يتفوّق على محترفين في مهام محددة عبر "
            "44 مهنة — ما يعني للمؤسسات العرب أن «مساعد الدردشة» أصبح شريك إنتاج. يبدأ الإطلاق لخطط "
            "Plus وPro وBusiness وEnterprise تدريجيًا، ومتاح فورًا في API لكل المطوّرين."
        ),
        "why": (
            "لماذا يهمّك: جودة أعلى في المخرجات الجاهزة للتسليم؛ سياق أطول يقلّل إعادة الشرح؛ استدعاء أدوات "
            "أقوى للوكلاء؛ رؤية أفضل لملفات PDF ومخططات؛ مناسب لفرق قانونية ومالية وتقنية تريد أتمتة بلا عار."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2 Instant/Thinking/Pro؛ سياق طويل؛ رؤية؛ أدوات وكيلية؛ جداول وعروض؛ "
            "كود إنتاجي؛ API فوري؛ ChatGPT Enterprise؛ مسار legacy لـ GPT-5.1 مؤقتًا."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مكتب معرفة على GPT-5.2» — توجيهات قطاعية + قوالب مخرجات + اختبار "
            "15 مهمة حقيقية بـ880–7040 دولار للمؤسسة + 220–880 دولار/شهر لضبط المطالبات يخدم بنوك "
            "ومكاتب استشارات وشركات برمجيات."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-5.2 Arabic؟",
        "money": [
            "<strong>ورشة مهام + توجيهات قطاعية + قوالب مخرجات:</strong> 6–14 يومًا — 880–7040 دولار/عميل.",
            "<strong>مراجعة جودة المخرجات وتحديث المكتبة شهريًا:</strong> — 220–880 دولار/عميل/شهر.",
            "<strong>حزمة 12 مطالبة جاهزة (تقرير مجلس، تحليل عقد، كود مراجعة):</strong> — 62–248 دولار/حزمة.",
            "<strong>دورة «من دردشة إلى تسليم احترافي»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "GPT-5.2", "Agents", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Gemini 3 Flash Arabic: ذكاء Gemini 3 بسرعة Flash — وكلاءك يعملون دون إفلاس الميزانية!",
        "lead": (
            "«نريد منطق Gemini 3 Pro في كل وكيل لكن الفاتورة تتضاعف». في 17 ديسمبر 2025، أطلقت "
            "<strong>Google</strong> <strong>Gemini 3 Flash Arabic</strong> ضمن عائلة Gemini 3: نموذج "
            "حدودي مبني للسرعة بجزء بسيط من التكلفة، يحتفظ بقدرات الاستدلال المتعدد الوسائط وفهم "
            "الصور والـ vibe coding والتدفقات الوكيلية. يتوفر للمطوّرين عبر Gemini API وGoogle AI Studio "
            "وGemini CLI ومنصة Google Antigravity الوكيلية، وللجميع عبر تطبيق Gemini وAI Mode في البحث، "
            "وللمؤسسات عبر Vertex AI وGemini Enterprise. بعد معالجة أكثر من تريليون توكن يوميًا على API "
            "منذ إطلاق Gemini 3، تضع Google Flash كخيار افتراضي أذكى للمهام اليومية والوكلاء المتوازية."
        ),
        "why": (
            "لماذا يهمّك: تكلفة أقل لكل استدعاء وكيل؛ زمن استجابة مناسب للواجهات الحية؛ نفس جيل الذكاء "
            "3 للمهام اليومية؛ تكامل عميق مع أدوات Google؛ مثالي لنشرات أبحاث ودعم ومحتوى بكميات عالية."
        ),
        "caps": (
            "القدرات الأساسية: Gemini 3 Flash؛ استدلال؛ متعدد الوسائط؛ وكلاء؛ vibe coding؛ AI Studio؛ "
            "Vertex؛ Gemini CLI؛ Antigravity؛ بحث AI Mode؛ كفاءة تكلفة."
        ),
        "creators": (
            "للمبدعين العرب: منتج «وكيل Flash اقتصادي» — اختيار المهام + ضبط API + مراقبة تكلفة + تقرير "
            "أسبوعي بـ640–5120 دولار إعداد + 160–640 دولار/شهر لكل عميل يشغّل عشرات الوكلاء في تسويق "
            "وتعليم وتجارة."
        ),
        "money_title": "💡 كيف تربح من Gemini 3 Flash Arabic؟",
        "money": [
            "<strong>تصميم وكلاء + تكامل API + حدود تكلفة:</strong> 5–12 يومًا — 640–5120 دولار/عميل.",
            "<strong>تحسين المطالبات ومراقبة الاستهلاك شهريًا:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>حزمة 10 قوالب وكيل (ملخص، ترجمة، فحص جودة):</strong> — 55–220 دولار/حزمة.",
            "<strong>ورشة «وكلاء بسرعة Flash وتكلفة ذكية»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Google", "Gemini", "Flash", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Microsoft Foundry GPT-5.2 Arabic: من Azure إلى مخرجات قابلة للشحن — وثائق وكود واختبارات!",
        "lead": (
            "«المدير التقني يريد سجل تدقيق لكل قرار يتخذه الوكيل». في 11 ديسمبر 2025، أتاحت "
            "<strong>Microsoft</strong> <strong>Microsoft Foundry GPT-5.2 Arabic</strong> في "
            "<strong>Microsoft Foundry</strong> و<strong>Microsoft 365 Copilot</strong>: سلسلة نماذج "
            "GPT-5.2 وGPT-5.2-Chat مبنية لسياقات مؤسسية عميقة، وتنفيذ وكيلي يُنتج وثائق تصميم وشيفرة "
            "قابلة للتشغيل واختبارات وحزم نشر بأقل دورات تكرار. تستفيد من بنية Azure للأمان والامتثال "
            "والتكامل مع بيانات المؤسسة. للفرق العرب التي تبني تدفقات متعددة الوكلاء — تخطيط ثم تنفيذ "
            "ثم مراجعة — يصبح Foundry قاعدة موحّدة بدل تجميع واجهات متفرقة."
        ),
        "why": (
            "لماذا يهمّك: توفر مؤسسي مع حوكمة Azure؛ سلاسل استدلال أطول للمهام الغامضة؛ مخرجات هندسية "
            "قابلة للمراجعة؛ تكامل Copilot يرفع الإنتاجية اليومية؛ مناسب لقطاعات منظّمة تحتاج مسارًا واضحًا."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2 في Foundry؛ GPT-5.2-Chat؛ وكلاء متعددة؛ مخرجات هندسية؛ Azure؛ "
            "Copilot؛ سياق غني؛ أمان مؤسسي؛ مقارنة مع GPT-5.1."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «حوكمة وكيل Foundry» — سياسات استخدام + قوالب مراجعة + تدريب ثلاث فرق "
            "بـ960–7680 دولار + 240–960 دولار/شهر لمراجعة السجلات يخدم حكومة رقمية واتصالات وبنوك."
        ),
        "money_title": "💡 كيف تربح من Microsoft Foundry GPT-5.2 Arabic؟",
        "money": [
            "<strong>سياسات + قوالب مراجعة + نشر Foundry لثلاث فرق:</strong> 7–16 يومًا — 960–7680 دولار/عميل.",
            "<strong>مراجعة سجلات الوكلاء وتحديث السياسات شهريًا:</strong> — 240–960 دولار/عميل/شهر.",
            "<strong>حزمة 8 قوالب تدفق (تصميم، كود، اختبار، نشر):</strong> — 72–288 دولار/حزمة.",
            "<strong>ندوة «وكلاء مؤسسية بثقة Azure»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Microsoft", "Foundry", "Azure", "GPT-5.2", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Google Antigravity Arabic: منصة تطوير وكيلية — Gemini CLI وواجهات تبني التطبيق معك!",
        "lead": (
            "«الفكرة عظيمة لكن ربط الوكيل بالأدوات يأخذ شهرًا». مع إطلاق Gemini 3 Flash،وسّعت Google "
            "منصة <strong>Google Antigravity Arabic</strong> كبيئة تطوير وكيلية جديدة: تعمل مع "
            "<strong>Gemini CLI</strong> وواجهات برمجة تفاعلية بحيث يخطّط النموذج وينفّذ ويُعيد المحاولة "
            "داخل سير عمل واحد. تستهدف فرق المنتج والمطوّرين الذين يريدون vibe coding بمعنى عملي — "
            "محاكاات تعليمية، ألعاب تفاعلية، ووكلاء يتعاملون مع محتوى متعدد الوسائط — دون بناء بنية "
            "وكيلة من الصفر. تتكامل مع AI Studio وVertex لمسار من التجربة إلى الإنتاج. للمبدعين العرب: "
            "بِع «أسبوع Antigravity» يُسلّم نموذج أولي وكيلي جاهز للعرض على المستثمر أو العميل."
        ),
        "why": (
            "لماذا يهمّك: يختصر وقت ربط الأدوات؛ يستفيد من Flash للتكرار السريع؛ مسار واضح إلى Vertex؛ "
            "مناسب للتعليم والتسويق التفاعلي؛ يقلّل اعتماد الفريق على مطوّر واحد للنماذج الأولية."
        ),
        "caps": (
            "القدرات الأساسية: Antigravity؛ Gemini CLI؛ vibe coding؛ وكلاء؛ AI Studio؛ Vertex؛ نماذج "
            "تفاعلية؛ محتوى متعدد الوسائط؛ تكامل Flash."
        ),
        "creators": (
            "للمبدعين العرب: معسكر «نموذج أولي وكيلي في 5 أيام» — ورشة + بناء + عرض + توثيق بـ560–4480 "
            "دولار للفريق + عقد صيانة 140–560 دولار/شهر لتحديث السيناريوهات يخدم شركات ناشئة ووكالات "
            "رقمية وجامعات."
        ),
        "money_title": "💡 كيف تربح من Google Antigravity Arabic؟",
        "money": [
            "<strong>معسكر 5 أيام: فكرة → نموذج أولي وكيلي:</strong> 5 أيام — 560–4480 دولار/فريق.",
            "<strong>تحديث سيناريوهات ومراجعة أمان شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>حزمة 6 عروض تعليمية تفاعلية جاهزة:</strong> — 45–180 دولار/حزمة.",
            "<strong>ورشة «من الفكرة إلى وكيل حيّ بـ Antigravity»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Google", "Antigravity", "Gemini", "CLI", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — OpenAI GPT-5.2 Arabic، Gemini 3 Flash Arabic، "
        "Microsoft Foundry GPT-5.2 Arabic، Google Antigravity Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 9 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 9 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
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
          📰 #{EDITION_NUM} — 9 ديسمبر 2026 — 8 صباحًا (UTC)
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