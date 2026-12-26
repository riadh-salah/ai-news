#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 380-26-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 380
FILE_STEM = f"{EDITION_NUM}-26-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google ADK TypeScript Arabic · Google Cloud MCP Services Arabic · "
    "Vercel AI SDK 6 ToolLoopAgent Arabic · FactSet MCP Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google ADK TypeScript Arabic الذي يُحوّل بناء الوكلاء متعددي الأجسام إلى "
    "برمجة TypeScript قابلة للاختبار والنشر كأي تطبيق Node، إلى Google Cloud MCP "
    "Services Arabic الذي يفتح Maps وBigQuery وGKE كخوادم MCP مُدارة بلا تثبيت "
    "محلي هشّ، ومن Vercel AI SDK 6 ToolLoopAgent Arabic الذي يُغلق حلقة استدعاء "
    "الأدوات تلقائيًا مع موافقة تنفيذ وأدوات MCP كاملة، إلى FactSet MCP Arabic "
    "الذي يُدخّل بيانات السوق الحية مباشرة في وكلاء المؤسسة دون وسيط — أربع قصص "
    "صباحية في 26 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُوقظ الأسواق مع أول "
    "ضبابية!"
)

HERO_SUB = (
    "صباح المطوّرين ومحللي التمويل وروّاد الوكالات: الكود أصبح لغة الوكلاء، "
    "وGoogle Cloud أصبحت منفذ MCP موحّدًا، وVercel أعطى TypeScript حلقة أدوات "
    "إنتاجية جاهزة، وFactSet فتح خزانة البيانات المالية لوكلاء الذكاء. أربع "
    "أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى "
    "خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google ADK TypeScript Arabic: وكلاء متعددة دون برومبت هش — "
            "Agents وأدوات واختبارات وCI/CD بلغة JavaScript التي تعرفها!"
        ),
        "lead": (
            "«كتبت برومبتًا من ثلاثة آلاف كلمة — وتغيّر سطر واحد فسد كل شيء». "
            "في 17 ديسمبر 2025، أطلقت <strong>Google</strong> إطار "
            "<strong>Google ADK TypeScript Arabic</strong> مفتوح المصدر: "
            "<strong>Agent Development Kit</strong> لمجتمع <strong>TypeScript</strong> "
            "و<strong>JavaScript</strong> لبناء وكلاء وأنظمة متعددة الوكلاء "
            "بفلسفة <strong>code-first</strong> — تُعرّف المنطق والأدوات والتنسيق "
            "في كود قابل للمراجعة، مع اختبارات آلية ودمج في خطوط <strong>CI/CD</strong> "
            "كالتطبيقات التقليدية. المكوّنات معيارية: <strong>Agents</strong> و"
            "<strong>Instructions</strong> و<strong>Tools</strong> تُركّب في أنظمة "
            "معقّدة دون إعادة كتابة برومبتات ضخمة. الإطار متوافق مع "
            "<strong>Gemini 3 Pro</strong> و<strong>Gemini 3 Flash</strong> و"
            "<strong>Vertex AI</strong> ويدعم أيضًا مزوّدين خارجيين. للوكالات "
            "العربية على <strong>Next.js</strong>: بِع «حزمة وكيل إنتاجي» تُسلّم "
            "خلال أسبوعين بدل أشهر العشوائية."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل الاعتماد على برومبتات هشّة؛ يجعل الوكلاء قابلة "
            "للصيانة؛ يُسرّع التشغيل على Cloud Run أو الحاويات؛ يدعم Interactions "
            "API مع ADK؛ يفتح خدمات تدريب ونشر للفرق التي تعرف TypeScript أصلًا."
        ),
        "caps": (
            "القدرات الأساسية: ADK TypeScript؛ مفتوح المصدر؛ code-first؛ وكلاء "
            "متعددة؛ أدوات معيارية؛ اختبارات؛ CI/CD؛ Gemini 3؛ Vertex AI؛ "
            "نشر محلي أو سحابي؛ 17 ديسمبر 2025؛ متوافق مع Interactions API؛ "
            "للمطوّرين."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «من صفر إلى وكيل ADK» — مشروع نموذجي + "
            "نشر على Cloud Run — خلال 10–14 يومًا بـ1400–5600 دولار لشركة "
            "تقنية 30–80 مطوّرًا."
        ),
        "money_title": "💡 كيف تربح من Google ADK TypeScript Arabic؟",
        "money": [
            "<strong>تصميم ونشر وكيل ADK متعدد الأدوات:</strong> 10–14 يومًا — 1400–5600 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة الاختبارات والترقيات:</strong> — 280–1120 دولار/فريق/شهر.",
            "<strong>مكتبة 8 قوالب وكلاء (دعم، مبيعات، عمليات):</strong> — 55–220 دولار.",
            "<strong>تدريب ADK TypeScript لفرق الهندسة:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Google", "ADK", "TypeScript", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Cloud MCP Services Arabic: خوادم MCP مُدارة لـ Maps وBigQuery "
            "وGKE — اكتشاف عبر Cloud API Registry وحوكمة Apigee!"
        ),
        "lead": (
            "«ثبّتنا خادم MCP محليًا — وتعطّل بعد تحديث واحد». في 10 ديسمبر 2025، "
            "أعلنت <strong>Google Cloud</strong> عن <strong>Google Cloud MCP Services "
            "Arabic</strong>: خوادم <strong>MCP</strong> مُدارة عن بُعد تربط وكلاءك "
            "بخدمات Google وGoogle Cloud من نقطة نهاية موحّدة ومستقرة — دون تثبيت "
            "حزم مفتوحة المصدر هشّة على كل جهاز مطوّر. الإصدارات الأولى تشمل "
            "<strong>Google Maps</strong> (أماكن وطقس وتوجيه)، "
            "<strong>BigQuery</strong> (استعلامات وحوكمة البيانات في مكانها)، "
            "<strong>Google Compute Engine</strong> (توفير بنية تحتية)، و"
            "<strong>Google Kubernetes Engine</strong> (تشخيص وإصلاح حاويات). "
            "اكتشاف الأدوات عبر <strong>Cloud API Registry</strong>، وتوسيع "
            "المكدس المؤسسي عبر <strong>Apigee</strong> لتحويل واجهاتك إلى أدوات "
            "وكيلية. للمستشارين العرب: بِع «بوابة MCP مؤسسية» تربط CRM وERP "
            "بالوكلاء بصلاحيات IAM واضحة."
        ),
        "why": (
            "لماذا يهمّك: يقلّل الأعطال مقارنة بخوادم محلية؛ حوكمة IAM ومسارات "
            "تدقيق؛ BigQuery دون نقل بيانات إلى السياق؛ وكلاء تدير البنية "
            "بأمان؛ يكمّل Vertex Agent Builder؛ فرصة تكامل للبنوك واللوجستيات."
        ),
        "caps": (
            "القدرات الأساسية: MCP مُدار؛ Maps؛ BigQuery؛ GCE؛ GKE؛ Cloud API "
            "Registry؛ Apigee؛ IAM؛ Model Armor؛ 10 ديسمبر 2025؛ نقطة نهاية "
            "موحّدة؛ تكامل Vertex؛ للمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع MCP Cloud» — خريطة أدوات + 4 خوادم "
            "مفعّلة + تدريب أمني — خلال 8–12 يومًا بـ1600–6400 دولار لشركة "
            "خدمات مالية أو لوجستية."
        ),
        "money_title": "💡 كيف تربح من Google Cloud MCP Services Arabic؟",
        "money": [
            "<strong>تهيئة خوادم MCP وربط Apigee:</strong> 8–12 يومًا — 1600–6400 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة الأدوات وتحديث السياسات:</strong> — 400–1600 دولار/شهر.",
            "<strong>قوالب وكيل BigQuery + Maps لقطاع التجزئة:</strong> — 70–280 دولار.",
            "<strong>ورشة «وكيل يدير GKE بأمان»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Google Cloud", "MCP", "BigQuery", "GKE", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Vercel AI SDK 6 ToolLoopAgent Arabic: حلقة أدوات جاهزة — "
            "موافقة تنفيذ وMCP كامل وDevTools للوكلاء في Next.js!"
        ),
        "lead": (
            "«الوكيل طلب أداة — ونفّذناها قبل أن يراجع المدير». في 22 ديسمبر 2025، "
            "أصدرت <strong>Vercel</strong> <strong>Vercel AI SDK 6 ToolLoopAgent "
            "Arabic</strong> مع فئة <strong>Agent</strong> القابلة لإعادة الاستخدام "
            "وكلاس <strong>ToolLoopAgent</strong> الذي يُغلق حلقة استدعاء "
            "<strong>LLM</strong> وتنفيذ الأدوات وإعادة النتائج حتى اكتمال المهمة "
            "(حتى 20 خطوة افتراضيًا). ميزات جديدة تشمل <strong>موافقة تنفيذ "
            "الأدوات</strong> قبل الإجراءات الحساسة، ودعم <strong>MCP</strong> كامل "
            "عبر <strong>@ai-sdk/mcp</strong> مع OAuth، و<strong>AI SDK DevTools</strong> "
            "لتتبّع المحادثات في التطوير. للمطوّرين العرب: عرّف وكيلًا مرة واحدة "
            "واستخدمه في واجهة الدردشة ووظائف الخلفية وواجهة API دون تكرار الإعداد."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع بناء وكلاء إنتاجية؛ موافقة الأدوات تُرضي فرق "
            "الامتثال؛ تكامل MCP يقلّل طبقات التكامل؛ متوافق مع React وNext؛ "
            "مناسب لمنتجات SaaS عربية سريعة الإطلاق."
        ),
        "caps": (
            "القدرات الأساسية: AI SDK 6؛ ToolLoopAgent؛ Agent abstraction؛ موافقة "
            "تنفيذ؛ MCP OAuth؛ DevTools؛ streamText؛ generateText؛ 22 ديسمبر 2025؛ "
            "TypeScript؛ Next.js؛ إعادة استخدام الوكيل."
        ),
        "creators": (
            "للمبدعين العرب: منتج «دردشة مؤسسية آمنة» — ToolLoopAgent + موافقة "
            "أدوات + MCP للمحاسبة — خلال 12–18 يومًا بـ1500–6000 دولار لشركة "
            "خدمات B2B."
        ),
        "money_title": "💡 كيف تربح من Vercel AI SDK 6 ToolLoopAgent Arabic؟",
        "money": [
            "<strong>بناء تطبيق وكيل بـ ToolLoopAgent وMCP:</strong> 12–18 يومًا — 1500–6000 دولار/عميل.",
            "<strong>اشتراك شهري: تحسين الأدوات ومراجعة السجلات:</strong> — 300–1200 دولار/شهر.",
            "<strong>حزمة موافقة تنفيذ لفرق الامتثال:</strong> — 800–3200 دولار (مرة واحدة).",
            "<strong>ورشة «وكيل حي في 4 ساعات»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Vercel", "AI SDK 6", "ToolLoopAgent", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "FactSet MCP Arabic: بيانات مالية حية داخل وكيلك — "
            "تسع مجموعات بيانات إنتاجية دون وسيط أو مستودع وسيط!"
        ),
        "lead": (
            "«الوكيل اخترع رقمًا للإيرادات — والعميل كاد يوقّع على العقد الخطأ». "
            "في 16 ديسمبر 2025، أتاحت <strong>FactSet</strong> خادم "
            "<strong>FactSet MCP Arabic</strong> للإنتاج: أول خادم <strong>MCP</strong> "
            "مؤسسي يُقدّم وصولًا مباشرًا إلى ذكاء <strong>FactSet</strong> المالي "
            "لأنظمة الذكاء الاصطناعي — دون معاينات تجريبية أو تكاملات مخصّصة بطيئة. "
            "بعد تجربة «Explorer» شارك فيها أكثر من 800 مستخدم مؤسسي، تُتاح الآن "
            "تسع مجالات: أساسيات الشركات، تقديرات المحللين، الملكية، صفقات الاندماج "
            "والاستحواذ، التسعير، الملفات الشخصية، الفعاليات، سلاسل التوريد، "
            "وتعرّض الإيرادات الجغرافي. للوكالات العربية في التمويل والاستشارات: "
            "بِع «وكيل بحث مؤسسي» يُلخّص قطاعًا كل صباح بمصادر موثّقة لا بنماذج "
            "متخمّسة."
        ),
        "why": (
            "لماذا يهمّك: يقلّل هلوسة الأرقام المالية؛ بيانات حية لا لقطات قديمة؛ "
            "مناسب لصناديق ومصارف وشركات علاقات مستثمرين؛ يكمّل وكلاء البحث العميق؛ "
            "فرصة اشتراك خدمي فوق ترخيص FactSet."
        ),
        "caps": (
            "القدرات الأساسية: FactSet MCP؛ إنتاج؛ تسع مجموعات بيانات؛ أساسيات؛ "
            "تقديرات؛ M&amp;A؛ تسعير؛ سلاسل توريد؛ 16 ديسمبر 2025؛ بدون وسيط؛ "
            "حوكمة؛ للمؤسسات المالية."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «ملخص قطاع يومي» — وكيل + FactSet MCP + "
            "تقرير عربي PDF — خلال 10–15 يومًا بـ2200–8800 دولار لصندوق استثمار "
            "أو بنك استثماري."
        ),
        "money_title": "💡 كيف تربح من FactSet MCP Arabic؟",
        "money": [
            "<strong>ربط FactSet MCP ووكيل تقارير قطاعية:</strong> 10–15 يومًا — 2200–8800 دولار/عميل.",
            "<strong>اشتراك شهري: تقارير وقوالب استفسار عربية:</strong> — 550–2200 دولار/فريق/شهر.",
            "<strong>تدريب محللي مالي على وكلاء MCP:</strong> — 80–320 دولار/مقعد.",
            "<strong>15 استعلام MCP جاهز لقطاعات الخليج:</strong> — 65–260 دولار.",
        ],
        "tags": ["FactSet", "MCP", "Finance", "Enterprise", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 26 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 26 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 26 ديسمبر 2026 — 08 صباحاً (UTC)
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