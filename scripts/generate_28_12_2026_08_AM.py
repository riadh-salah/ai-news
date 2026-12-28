#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 386-28-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 386
FILE_STEM = f"{EDITION_NUM}-28-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "DeepSeek V3.2 Agent Reasoning Arabic · Qwen3 Coder 30B Arabic · "
    "Warp Agents 3.0 Arabic · Trigger.dev Series A Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من DeepSeek V3.2 Agent Reasoning Arabic حيث يُدمج التفكير مع استدعاء الأدوات "
    "في نموذج مفتوح بـ685 مليار معامل يُنافس GPT-5، إلى Qwen3 Coder 30B Arabic "
    "الذي يضغط وكيل البرمجة في 3.3 مليار معامل نشط مع سياق 256 ألف رمز، ومن "
    "Warp Agents 3.0 Arabic الذي يُشغّل gdb وPostgreSQL وtop من الطرفية كزميل بشري، "
    "إلى Trigger.dev Series A Arabic البنية التحتية التي نفّذت مئات الملايين من "
    "تشغيلات الوكلاء الشهر الماضي — أربع قصص صباحية في 28 ديسمبر 2026 لمن يريد "
    "نماذج عالمية وبنية إنتاج ودخلًا يُضيء بداية اليوم!"
)

HERO_SUB = (
    "صباح المطوّرين وروّاد الأعمال والوكالات: الاستدلال أصبح وكيلًا يُفكّر "
    "ويستدعي الأدوات، والبرمجة أصبحت MoE خفيفًا بسياق مستودع كامل، والطرفية "
    "أصبحت مسرحًا تفاعليًا للوكيل، والإنتاج أصبح طوابير ومراقبة وتدخل بشري "
    "جاهزة. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل "
    "الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "DeepSeek V3.2 Agent Reasoning Arabic: تفكير داخل استدعاء الأدوات "
            "— 1800 بيئة تدريب و85 ألف مهمة وكيل بأوزان مفتوحة MIT!"
        ),
        "lead": (
            "«الوكيل يتوقّف لأن وضع التفكير لا يستدعي الأدوات — فيفقد نصف المهمة». "
            "في 1 ديسمبر 2025، أطلقت <strong>DeepSeek</strong> رسميًا "
            "<strong>DeepSeek-V3.2</strong> و<strong>DeepSeek-V3.2-Speciale</strong>: "
            "نموذجان بـ<strong>685 مليار معامل</strong> وترخيص <strong>MIT</strong> "
            "مفتوح على Hugging Face. V3.2 هو أول نموذج للشركة يُدمج "
            "<strong>التفكير مباشرةً في استخدام الأدوات</strong>، مع دعم وضعي "
            "التفكير وغير التفكير لاستدعاء الأدوات. بُني عبر خط توليد بيانات وكيل "
            "ضخم يغطي أكثر من <strong>1800 بيئة</strong> و<strong>85 ألف تعليمات "
            "معقّدة</strong>، ما يُحسّن التعميم في المهام التفاعلية. على معايير "
            "الاستدلال يقترب من أداء <strong>GPT-5</strong>، بينما نسخة Speciale "
            "تُنافس <strong>Gemini 3 Pro</strong> في المسائل الرياضية والأولمبيادات. "
            "للوكالات العربية: فرصة بيع «وكيل DeepSeek مُ host محليًا» للبنوك "
            "والجهات التي تُريد نموذجًا مفتوحًا بقدرات وكيل حقيقية."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل تكلفة الوكلاء مقارنة بنماذج مغلقة؛ يُتيح "
            "استضافة خاصة؛ يُحسّن مهام متعددة الخطوات بالتفكير + أدوات؛ يفتح "
            "تدريبًا مخصّصًا فوق أوزان مفتوحة؛ يُسرّع منتجات RAG وبحث وكود عربية."
        ),
        "caps": (
            "القدرات الأساسية: DeepSeek-V3.2؛ تفكير في الأدوات؛ 1800+ بيئة؛ "
            "85k+ مهام؛ MIT؛ Sparse Attention؛ GRPO؛ Hugging Face؛ API؛ "
            "1 ديسمبر 2025؛ وكلاء؛ استدلال."
        ),
        "creators": (
            "للمبدعين العرب: نشر V3.2 على GPU سحابة العميل مع بوابة وكيل عربية "
            "— خلال 12–18 يومًا بـ2200–8800 دولار لشركة مالية أو منصّة تعليم."
        ),
        "money_title": "💡 كيف تربح من DeepSeek V3.2 Agent Reasoning Arabic؟",
        "money": [
            "<strong>نشر وكيل DeepSeek V3.2 (RAG + أدوات + حوكمة):</strong> 12–18 يومًا — 2200–8800 دولار/مشروع.",
            "<strong>اشتراك شهري: مراقبة تكلفة وضبط سياق الوكيل:</strong> — 500–2000 دولار/شهر.",
            "<strong>مكتبة 20 مهمة وكيل عربية جاهزة لـ V3.2:</strong> — 75–300 دولار.",
            "<strong>ورشة «تفكير + أدوات في نموذج مفتوح»:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["DeepSeek", "V3.2", "Agents", "Open Weights", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Qwen3 Coder 30B Arabic: وكيل برمجة بـ3.3 مليار معامل نشط "
            "— سياق 256 ألف رمز وApache 2.0 للفرق العربية!"
        ),
        "lead": (
            "«العميل يريد مراجعة مستودع ضخم — والنموذج يختنق عند 32 ألف رمز». "
            "في 3 ديسمبر 2025، أطلقت <strong>Alibaba Qwen</strong> "
            "<strong>Qwen3-Coder-30B-A3B-Instruct</strong>: نموذج برمجة "
            "<strong>Mixture-of-Experts</strong> بـ<strong>30.5 مليار معامل</strong> "
            "إجماليًا و<strong>3.3 مليار نشط</strong> لكل رمز، تحت رخصة "
            "<strong>Apache 2.0</strong>. يدعم سياقًا أصليًا "
            "<strong>256 ألف رمز</strong> (قابل للتمديد نحو مليون عبر YaRN)، "
            "ومُحسَّن لـ<strong>البرمجة الوكيلية</strong> واستخدام المتصفح "
            "واستدعاء الدوال مع <strong>Qwen Code</strong> و<strong>CLINE</strong>. "
            "يبرز في مهام الوكيل على مستوى المستودعات دون حرق ميزانية نموذج ضخم "
            "كامل. للمستقلين العرب: قالب «مهندس وكيل برمجة» يُشغَّل محليًا أو على "
            "سحابة رخيصة ويُباع كاشتراك لفرق ناشئة."
        ),
        "why": (
            "لماذا يهمّك: تكلفة استدلال منخفضة؛ سياق طويل لمراجعة كود حقيقي؛ "
            "رخصة تجارية واضحة؛ تكامل مع أدوات وكيل شائعة؛ منافس قوي لنماذج "
            "برمجة مغلقة في MENA."
        ),
        "caps": (
            "القدرات الأساسية: Qwen3-Coder-30B؛ MoE؛ 3.3B نشط؛ 256K سياق؛ "
            "وكيل برمجة؛ أدوات؛ Apache 2.0؛ 3 ديسمبر 2025؛ Hugging Face؛ "
            "مستودعات؛ browser-use."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «Qwen Coder وكيل لقطاعك» (قوالب + CI) "
            "— خلال 7–10 أيام بـ1500–6000 دولار لشركة SaaS أو وكالة تطوير."
        ),
        "money_title": "💡 كيف تربح من Qwen3 Coder 30B Arabic؟",
        "money": [
            "<strong>تهيئة وكيل برمجة Qwen3 على مستودع العميل:</strong> 7–10 أيام — 1500–6000 دولار/مشروع.",
            "<strong>اشتراك شهري: مراجعات PR آلية + سياسات أمان:</strong> — 400–1600 دولار/شهر.",
            "<strong>دليل نشر Qwen3-Coder محليًا للفرق العربية:</strong> — 55–220 دولار.",
            "<strong>بوت تدريب «وكيل برمجة بسياق 256K»:</strong> — 70–280 دولار/مقعد.",
        ],
        "tags": ["Qwen", "Coder", "MoE", "Open Source", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Warp Agents 3.0 Arabic: طرفية تفاعلية كاملة و/plan ومراجعة كود "
            "— الوكيل يتحدث مع gdb وSlack كزميل!"
        ),
        "lead": (
            "«الوكيل شغّل أمرًا وانتظر — بينما postgres ينتظر إدخالك أنت». "
            "في 18 نوفمبر 2025، أطلقت <strong>Warp</strong> "
            "<strong>Agents 3.0</strong> بأربع قدرات تُغيّر سير عمل المطوّرين: "
            "<strong>Full Terminal Use</strong> يتيح للوكيل التعامل مع REPLs "
            "ومُصحّحات الأخطاء وتطبيقات ملء الشاشة مثل <strong>top</strong> "
            "و<strong>gdb</strong> كما يفعل المطوّر؛ و<strong>/plan</strong> "
            "لتطوير مُوجَّه بالمواصفات حيث تُصادق على خطة تنفيذ قابلة للحفظ "
            "والإصدارات وإرفاقها بطلب دمج؛ و<strong>Interactive Code Review</strong> "
            "لتعليقات مباشرة على فرق الوكيل؛ وتكاملات "
            "<strong>Slack</strong> و<strong>Linear</strong> و<strong>GitHub "
            "Actions</strong> لتشغيل الوكلاء من أدوات الفريق. Warp صنّفت #1 على "
            "<strong>Terminal-Bench 2.0</strong> بفضل هذه القدرات. للوكالات: "
            "بيع «يوم تشغيل Warp وكيل» يُختصر أسابيع DevOps للعملاء."
        ),
        "why": (
            "لماذا يهمّك: يُنهي مهام طرفية كانت تتعطّل سابقًا؛ يوثّق القرارات "
            "في خطط قابلة للمشاركة؛ يُقرب تجربة المراجعة البشرية؛ يُشغّل الوكلاء "
            "من قنوات الفريق اليومية؛ يفتح تدريبًا للمطوّرين العرب على وكلاء إنتاج."
        ),
        "caps": (
            "القدرات الأساسية: Warp؛ Agents 3.0؛ Full Terminal Use؛ /plan؛ "
            "مراجعة تفاعلية؛ Slack؛ Linear؛ GitHub Actions؛ Terminal-Bench 2.0؛ "
            "18 نوفمبر 2025؛ REPL؛ gdb؛ postgres."
        ),
        "creators": (
            "للمبدعين العرب: إعداد ملف وكيل Warp + 3 خطط /plan لفرق العميل "
            "— خلال 5–8 أيام بـ1200–4800 دولار لشركة تقنية أو مسرّع."
        ),
        "money_title": "💡 كيف تربح من Warp Agents 3.0 Arabic؟",
        "money": [
            "<strong>تدقيق سير عمل Warp ونشر Agents 3.0 (خطط + تكاملات):</strong> 5–8 أيام — 1200–4800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة جلسات الوكيل وتحسين الخطط:</strong> — 350–1400 دولار/شهر.",
            "<strong>مكتبة 12 خطة /plan جاهزة (إصلاح، ترحيل، مراقبة):</strong> — 60–240 دولار.",
            "<strong>ورشة «من الطرفية إلى إنتاج بوكيل Warp»:</strong> — 80–320 دولار/مقعد.",
        ],
        "tags": ["Warp", "Terminal", "Agents 3.0", "DevTools", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Trigger.dev Series A Arabic: 16 مليون دولار لبنية وكلاء TypeScript "
            "— مئات الملايين من التشغيلات الشهرية!"
        ),
        "lead": (
            "«النموذج يعمل في العرض — وفي الإنتاج تنهار الطوابير والمهام تضيع». "
            "في 17 ديسمبر 2025، أعلنت <strong>Trigger.dev</strong> عن جولة "
            "<strong>Series A بقيمة 16 مليون دولار</strong> بقيادة "
            "<strong>Standard Capital</strong> مع مشاركة <strong>Y Combinator</strong> "
            "وصناديق أخرى. المنصّة بنية تحتية لبناء وتشغيل "
            "<strong>وكلاء ومهام إنتاجية</strong> بلغة <strong>TypeScript</strong>: "
            "طوابير، إعادة محاولة، توسّع، تنسيق متعدد الخطوات، "
            "<strong>إنسان في الحلقة</strong>، ومراقبة تفصيلية. أكثر من "
            "<strong>30 ألف مطوّر</strong> يستخدمونها، مع تنفيذ "
            "<strong>مئات الملايين</strong> من تشغيلات الوكلاء شهريًا لعملاء "
            "مثل <strong>MagicSchool</strong> و<strong>Icon.com</strong>. الخطة "
            "التالية: MicroVMs لبدء أسرع، صناديق رمل لتنفيذ كود غير موثوق، "
            "وأدوات هندسة سياق. للمستقلين العرب: بيع «طبقة إنتاج الوكيل» فوق "
            "أي MVP ذكاء اصطناعي."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل النموذج التجريبي إلى SaaS موثوق؛ يُقلّل بناء "
            "بنية مخصّصة؛ يوفر شفافية عند فشل المهام؛ يدعم TypeScript المألوف؛ "
            "يفتح استضافة مُدارة أو مفتوحة المصدر حسب العميل."
        ),
        "caps": (
            "القدرات الأساسية: Trigger.dev؛ 16M Series A؛ TypeScript؛ طوابير؛ "
            "retries؛ observability؛ human-in-the-loop؛ 30k+ مطوّرين؛ "
            "17 ديسمبر 2025؛ MicroVMs؛ sandboxes؛ MagicSchool؛ Icon.com."
        ),
        "creators": (
            "للمبدعين العرب: نقل وكيل عميل إلى Trigger.dev مع لوحات مراقبة "
            "— خلال 8–12 يومًا بـ1800–7200 دولار لشركة ناشئة أو منصّة محتوى."
        ),
        "money_title": "💡 كيف تربح من Trigger.dev Series A Arabic؟",
        "money": [
            "<strong>ترحيل وكيل إلى Trigger.dev (مهام + مراقبة + تنبيهات):</strong> 8–12 يومًا — 1800–7200 دولار/مشروع.",
            "<strong>اشتراك شهري: تشغيل وصيانة مهام الإنتاج:</strong> — 450–1800 دولار/شهر.",
            "<strong>قالب TypeScript: 5 مهام وكيل جاهزة للسوق العربي:</strong> — 85–340 دولار.",
            "<strong>دورة «من سكربت إلى وكيل إنتاجي بـ Trigger.dev»:</strong> — 90–360 دولار/مقعد.",
        ],
        "tags": ["Trigger.dev", "Series A", "TypeScript", "Infrastructure", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 28 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 28 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 28 ديسمبر 2026 — 08 صباحًا (UTC)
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