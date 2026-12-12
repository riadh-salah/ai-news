#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 339-12-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 339
FILE_STEM = f"{EDITION_NUM}-12-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Appwrite Imagine Arabic · Evalyze AI Investor Matching Arabic · "
    "Basedash Autopilot Arabic · Claude Opus 4.5 Microsoft Foundry Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Appwrite Imagine Arabic الذي يحوّل فكرتك إلى تطبيق إنتاجي على Appwrite Cloud "
    "بوكلاء متخصّصين يبنون الواجهة وقاعدة البيانات والصلاحيات دفعة واحدة، إلى Evalyze AI "
    "Investor Matching Arabic الذي يقيّم عرضك الاستثماري ويطابقك مع أكثر من 12 ألف مستثمر "
    "مدرّب على 8 آلاف طلب ناجح، ومن Basedash Autopilot Arabic الوكيل الذي يراقب بياناتك "
    "يوميًا ويرسل لك فقط ما يستحق قرارًا قبل أن تضيع إيرادات أو مستخدمين، إلى Claude Opus "
    "4.5 Microsoft Foundry Arabic الذي يجلب أقوى نموذج Anthropic إلى Azure مع تحكّم Effort "
    "Parameter وتضمين سياق طويل — أربع قصص مسائية في 12 ديسمبر 2026 لمن يريد دخلًا من "
    "بناء التطبيقات وجذب الاستثمار وتحليلات استباقية ووكلاء مؤسسية!"
)

HERO_SUB = (
    "مساء المؤسسين والمستشارين والعاملين لحسابهم: لم يعد بناء المنتج حكرًا على فريق كامل، "
    "والتمويل أصبح عملية قابلة للقياس قبل أول بريد للمستثمر، واللوحات الثابتة تُستبدل "
    "بوكلاء يطرقون بابك بالرؤية الصحيحة، وAzure يفتح خيار Claude لمن يبني وكلاء على "
    "مئات الأدوات. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — لغة عربية جذّابة من العنوان "
    "وخطط ربح يمكن عرضها على عميل أو شريك اليوم."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Appwrite Imagine Arabic: من الفكرة إلى تطبيق حقيقي — مصادقة وقواعد بيانات ونشر على Appwrite Cloud دون طبقة لاصقة!"
        ),
        "lead": (
            "«المولّد أعطاني واجهة جميلة لكن لا أحد يعرف أين تذهب البيانات». في 16 ديسمبر 2025، أعلنت <strong>Appwrite</strong> عن <strong>Appwrite Imagine Arabic</strong>: منصة وكيلية لبناء تطبيقات جاهزة للإنتاج مدعومة بـ<strong>Appwrite Cloud</strong>، وليس مجرد مقاطع كود معزولة. <strong>Imagine</strong> يشغّل سير عملًا من وكلاء متخصّصين — هيكل المنتج، معمارية الواجهة، نمذجة البيانات، الصلاحيات، والبنية التحتية — يتحقّقون من الاتساق قبل التجميع. كل تطبيق يُنشأ كمشروع Appwrite حقيقي: جداول وفهارس، دوال، مصادقة، buckets تخزين، صلاحيات، وأهداف نشر، دون طبقة ترجمة هشّة. الهدف: إزالة البنية التحتية كعائق في أسوأ مرحلة من البناء، مع بقاء التطبيق قابلًا للتطوير بعد أول مطالبة."
        ),
        "why": (
            "لماذا يهمّك: يختصر زمن MVP لشركات ناشئة عربية في التجارة والتعليم والخدمات؛ يقلّل ديون التكامل بين «مولّد AI» وbackend حقيقي؛ فرصة وكالات رقمية لبيع حزم تطبيقات داخلية وسوقية؛ مناسب لمؤسس يريد نموذجًا يعمل قبل جولة تمويل؛ يكمّل مهارات لا تملكها لوحدك كمصمم أو مسوّق."
        ),
        "caps": (
            "القدرات الأساسية: Imagine؛ وكلاء متعدّدون؛ Appwrite Cloud أصلي؛ مصادقة؛ قواعد بيانات؛ تخزين؛ دوال؛ صلاحيات؛ نشر؛ أدوات داخلية؛ لوحات؛ مواقع؛ دعم جوال قريبًا."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع Imagine» — فكرة + تطبيق منشور + تدريب فريق بـ640–5120 دولار + 160–640 دولار/شهر لتحديث الميزات يخدم متاجر ومدارس وشركات خدمات في الخليج ومصر."
        ),
        "money_title": "💡 كيف تربح من Appwrite Imagine Arabic؟",
        "money": [
            "<strong>ورشة فكرة → تطبيق Imagine منشور + توثيق:</strong> 7–18 يومًا — 640–5120 دولار/عميل.",
            "<strong>صيانة ميزات وصلاحيات شهريًا:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>قوالب قطاعية (تجارة، موارد بشرية، حجوزات):</strong> — 55–220 دولار/قالب.",
            "<strong>ندوة «من البرومبت إلى منتج على Appwrite»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ['Appwrite', 'Imagine', 'App Builder', 'Agents', 'Arabic'],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Evalyze AI Investor Matching Arabic: درجة جاهزية استثمارية وقائمة مستثمرين مطابقة في دقائق — لا أشهر من البريد البارد!"
        ),
        "lead": (
            "«أرسلنا مئة بريد ولم يُفتح أحد لأننا لم نكن على مرحلتهم أو قطاعهم». في 5 ديسمبر 2025، أطلقت <strong>Evalyze</strong> محرك <strong>Evalyze AI Investor Matching Arabic</strong>: منصة ترفع عرضك الاستثماري وتفاصيل الشركة، تُصدر <strong>درجة جاهزية للمستثمر</strong>، وتقترح قائمة مختصرة من مستثمرين متجانسين مع مرحلتك وقطاعك وحجم الشيك والمنطقة. النموذج مدرّب على بيانات من أكثر من <strong>8,000</strong> طلب تمويل ناجح وقاعدة تضم أكثر من <strong>12,000</strong> مستثمر موثّق — صناديق، ملائكة، ومسرّعات. المراجعة الذكية تُبرز فجوات يكرّرها المستثمرون: حجم السوق، خطة الوصول للسوق، أو القصة المالية — دون إعادة كتابة رؤيتك، بل تحسين عملي قبل الإرسال الواسع."
        ),
        "why": (
            "لماذا يهمّك: يوفّر وقتًا هائلاً لروّاد أعمال عرب في مرحلة pre-seed وseed؛ يحوّل التمويل من حدس إلى قائمة إجراءات؛ فرصة مستشارين لبيع «تجهيز جاهزية استثمارية»؛ مناسب لمسرّعات ومجتمعات ريادة أعمال؛ يكمّل دورات pitch في الجامعات والحاضنات."
        ),
        "caps": (
            "القدرات الأساسية: رفع عرض؛ درجة جاهزية؛ توصيات مستثمرين؛ مراجعة AI؛ 8K+ طلبات ناجحة؛ 12K+ مستثمر؛ مرحلة pre-seed/seed؛ برمجيات وAI عالميًا؛ أدوات للمسرّعات قادمة."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «تدقيق عرض + تقرير Evalyze + قائمة تواصل» — 520–4160 دولار للدفعة + 130–520 دولار/شهر لمتابعة التحديث يخدم شركات ناشئة في الرياض ودبي والقاهرة."
        ),
        "money_title": "💡 كيف تربح من Evalyze AI Investor Matching Arabic؟",
        "money": [
            "<strong>تجهيز عرض + تشغيل Evalyze + قائمة مستثمرين مخصّصة:</strong> 5–10 أيام — 520–4160 دولار/شركة.",
            "<strong>تحديث العرض وإعادة المطابقة شهريًا:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>ورشة «pitch يفتح الباب وليس يرسله»:</strong> — 36–144 دولار/مقعد.",
            "<strong>حزمة حاضنة: 20 شركة + تقارير جماعية:</strong> — 1200–4800 دولار/دفعة.",
        ],
        "tags": ['Evalyze', 'Fundraising', 'Investors', 'Startup', 'Arabic'],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Basedash Autopilot Arabic: وكيل تحليلات دائم التشغيل — يكتشف الشذوذ ويُرسل الرؤى قبل أن تسأل!"
        ),
        "lead": (
            "«اللوحة موجودة لكن لا أحد يراجعها حتى ينهار التفعيل». في 10 ديسمبر 2025، قدّمت <strong>Basedash</strong> <strong>Basedash Autopilot Arabic</strong> — تطوّر Reports إلى وكيل ذكاء اصطناعي يعمل على جدول تحددّه: يومي، أسبوعي، أو شهري. كل دورة يحلّل مصادر البيانات المتصلة، يكتشف أنماطًا وشذوذًا وارتباطات، يلخّص أهم الرؤى، يقترح خطوات تالية ملموسة، ويُسلّم التقرير عبر البريد أو <strong>Slack</strong>. الفريق في Basedash يقول إنّ اتباع توصيات Autopilot رفع معدل تفعيل المنتج لديهم من نحو 5٪ إلى أكثر من 50٪ — دليل أن «التحليل الاستباقي» ليس شعارًا بل إيرادات محفوظة."
        ),
        "why": (
            "لماذا يهمّك: يحل مشكلة الفرق الصغيرة بلا محلل بيانات بدوام كامل؛ مناسب لمنتجات SaaS وتجارة إلكترونية عربية؛ يقلّل زمن اكتشاف مشاكل الاحتفاظ؛ فرصة مستشارين نمو لبيع «نشرة KPI أوتوماتيكية»؛ يعمل مع قاعدة بيانات منظّمة ومتسقة."
        ),
        "caps": (
            "القدرات الأساسية: Autopilot؛ جدولة؛ تحليل استباقي؛ شذوذ؛ Slack/email؛ ملخص شركة أسبوعي؛ تفعيل يومي؛ مبيعات؛ احتفاظ؛ changelog من GitHub؛ تخصيص مقاييس."
        ),
        "creators": (
            "للمبدعين العرب: إعداد «ثلاثة تقارير Autopilot» لمتجر أو تطبيق — ربط بيانات + مطالبات + تدريب 480–3840 دولار + 120–480 دولار/شهر للضبط يخدم شركات Series A وفرق نمو في المنطقة."
        ),
        "money_title": "💡 كيف تربح من Basedash Autopilot Arabic؟",
        "money": [
            "<strong>ربط بيانات + 3 تقارير Autopilot مجدولة:</strong> 6–14 يومًا — 480–3840 دولار/عميل.",
            "<strong>ضبط مطالبات ومراجعة شذوذ شهريًا:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>قالب «نشرة نمو أسبوعية» جاهز:</strong> — 45–180 دولار/قالب.",
            "<strong>دورة «تحليلات بلا محلل بدوام كامل»:</strong> — 34–136 دولار/مقعد.",
        ],
        "tags": ['Basedash', 'Autopilot', 'Analytics', 'Growth', 'Arabic'],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Claude Opus 4.5 Microsoft Foundry Arabic: أقوى Claude على Azure — استدعاء أدوات برمجي وبحث أدوات وتكلفة أقل!"
        ),
        "lead": (
            "«نريد Claude في بنية Azure لكن الحوكمة والفوترة والأدوات كانت متفرقة». في 2 ديسمبر 2025، أتاحت <strong>Microsoft</strong> في معاينة عامة نموذج <strong>Claude Opus 4.5 Microsoft Foundry Arabic</strong> عبر <strong>Microsoft Foundry</strong> (سابقًا Azure AI Foundry)، مع إتاحة على خطط GitHub Copilot المدفوعة و<strong>Microsoft Copilot Studio</strong>. يُقدَّم Opus 4.5 للبرمجة والتدفقات الوكيلية والإنتاجية المؤسسية مع <strong>استدعاء أدوات برمجي</strong> داخل Python لمسارات حتمية، و<strong>بحث أدوات</strong> لاكتشاف الأدوات من مكتبات ضخمة دون استهلاك نافذة السياق، ومعامل <strong>Effort Parameter</strong> التجريبي للتحكم بجهد التفكير مقابل التكلفة والزمن، وتضمين سياق لجلسات وكلاء طويلة. التسعير المعلَن في Foundry: نحو 5 دولارات لكل مليون رمز إدخال و25 للمخرجات — أرخص من أجيال Opus السابقة."
        ),
        "why": (
            "لماذا يهمّك: خيار نموذج قوي لشركات عربية ملتزمة بـAzure؛ يدعم وكلاء متعددة الأدوات في أمن سيبراني وهندسة مالية؛ فرصة شركاء Microsoft لبيع نشر Opus؛ يقلّل الاعتماد على نموذج واحد؛ مناسب لفرق تبني وكلاء على مئات الأدوات عبر MCP."
        ),
        "caps": (
            "القدرات الأساسية: Opus 4.5؛ Microsoft Foundry؛ Copilot Studio؛ GitHub Copilot؛ programmatic tool calling؛ tool search؛ Effort Parameter؛ compaction؛ SWE-bench؛ أمن مؤسسي؛ East US 2؛ Sweden Central."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل Opus على Foundry» — تصميم + اختبار قبول + تدريب 820–6560 دولار + 205–820 دولار/شهر للمراقبة يخدم بنوك وتقنية مالية في الإمارات والسعودية."
        ),
        "money_title": "💡 كيف تربح من Claude Opus 4.5 Microsoft Foundry Arabic؟",
        "money": [
            "<strong>نشر Opus 4.5 + أدوات MCP + حوكمة Foundry:</strong> 12–24 يومًا — 820–6560 دولار/عميل.",
            "<strong>مراجعة Effort وتكلفة الاستدعاءات شهريًا:</strong> — 205–820 دولار/عميل/شهر.",
            "<strong>حزمة 8 مطالبات وكيل قطاعية (بنوك، تجزئة):</strong> — 62–248 دولار/حزمة.",
            "<strong>ورشة «Claude + GPT على سحابة واحدة»:</strong> — 46–184 دولار/مقعد.",
        ],
        "tags": ['Microsoft', 'Foundry', 'Claude Opus 4.5', 'Agents', 'Arabic'],
    }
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Anaplan CoModeler Arabic، "
        "Salesforce Agentforce 360 for AWS Arabic، ThoughtSpot Spotter Agents Arabic، "
        "ChatGPT Images GPT Image 1.5 Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 12 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 12 ديسمبر 2026</span>
        <span>☀️ 04 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 12 ديسمبر 2026 — 4 مساءً (UTC)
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