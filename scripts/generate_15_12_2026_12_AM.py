#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 346-15-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 346
FILE_STEM = f"{EDITION_NUM}-15-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "HiMarket Arabic · AtScale MCP Arabic · "
    "Google Remote MCP Arabic · Keyfactor Command MCP Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من HiMarket Arabic الذي يُحوّل مكتبك إلى سوق عالمي للوكلاء وخوادم MCP والنماذج "
    "مع حوكمة وتقسيم تكلفة بين الفرق، إلى AtScale MCP Arabic الذي يُغذّي وكلاء "
    "Databricks بمقاييس أعمال موثوقة بدل جداول خام، ومن خوادم Google MCP المُدارة "
    "عن بُعد التي تربط Maps وBigQuery وGKE بوكلائك دون تثبيت محلي هش، إلى "
    "Keyfactor Command MCP Arabic الذي يُؤمّن شهادات الوكلاء عبر AWS Marketplace — "
    "أربع قصص ليلية في 15 ديسمبر 2026 لمن يريد بنية تحتية عالمية ودخلًا يُضيء "
    "منتصف الليل!"
)

HERO_SUB = (
    "ليل المهندسين والمستشارين والمبدعين: عام الوكلاء لم يعد سؤال «هل نبني؟» بل "
    "«من يملك السوق والبيانات الموثوقة والأمان؟». اليوم أربع أخبار عالمية حول "
    "منصات يمكنك بيعها كخدمة في الخليج ومصر والمغرب — مع صندوق ذهبي لكل خبر، "
    "أسلوب يشدّ من السطر الأول وخطط يمكن عرضها على عميل قبل الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "HiMarket Arabic: سوق مفتوح للوكلاء وMCP والنماذج — "
            "حوكمة، اشتراكات، وتجربة Chat للشركات!"
        ),
        "lead": (
            "«عندنا عشرون وكيلًا وخمسين أداة MCP — لكن لا أحد يعرف أيهما يُستخدم أو "
            "من يدفع الفاتورة». في 12 ديسمبر 2025، أعلنت Alibaba عن "
            "<strong>HiMarket Arabic</strong> الإصدار <strong>v0.5.0</strong>: منصة "
            "مفتوحة المصدر لبناء <strong>سوق AI</strong> داخل المؤسسة يجمع "
            "<strong>Agent</strong> و<strong>MCP Server</strong> و<strong>Model</strong> "
            "في مكان واحد. يمكن للمطوّرين نشر وكلاء من أطر مثل AgentScope بلغة "
            "واحدة، وتحويل واجهات API القديمة إلى MCP قياسي، وربط النماذج السحابية "
            "والخاصة عبر بوابة Higress مع حماية المحتوى وحدّ المعدّل. المستخدمون "
            "يشترون عبر البوابة، يحصلون على مفاتيح استدعاء، ويجرّبون الأدوات من "
            "مركز تجربة Chat — بينما الإدارة تُقسّم التكلفة وتُدير الصلاحيات. "
            "للوكالات العربية هذا يعني منتجًا جاهزًا: «سوق AI داخلي» لعميل خلال "
            "أسابيع بدل بناء ماركت بليس من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد الفوضى الشائعة في مشاريع الوكلاء؛ يفتح خط خدمات "
            "«تنفيذ HiMarket + تدريب» للشركات الكبرى؛ يدعم تحويل API إلى MCP كعرض "
            "سريع الربح؛ مناسب للقطاعات المنظّمة التي تحتاج تتبّع استخدام؛ مفتوح "
            "المصدر يُسهّل التخصيص والعلامة البيضاء."
        ),
        "caps": (
            "القدرات الأساسية: سوق Agent وMCP وModel؛ مركز تجربة Chat؛ تحويل API "
            "إلى MCP؛ Higress كبوابة؛ حدّ معدّل وأمان محتوى؛ اشتراك ومفاتيح؛ إدارة "
            "حسابات وتقسيم تكلفة؛ AgentScope وتكاملات متعددة؛ دورة حياة للأصول."
        ),
        "creators": (
            "للمبدعين العرب: باقة «سوق AI مؤسسي في 14 يومًا» — تثبيت HiMarket، "
            "رفع 3 وكلاء و5 أدوات MCP، وسياسات صلاحيات خلال أسبوعين بـ620–4960 "
            "دولار لمجموعات صناعية وبنوك في السعودية والإمارات."
        ),
        "money_title": "💡 كيف تربح من HiMarket Arabic؟",
        "money": [
            "<strong>تنفيذ سوق HiMarket + 3 وكلاء + 5 MCP:</strong> 10–16 يومًا — 620–4960 دولار/عميل.",
            "<strong>تحويل واجهات API قديمة إلى MCP ونشرها على السوق:</strong> — 72–288 دولار/واجهة.",
            "<strong>صيانة حوكمة وتقارير استخدام شهرية:</strong> — 155–620 دولار/عميل/شهر.",
            "<strong>ورشة «من فوضى الوكلاء إلى سوق واحد»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["Alibaba", "HiMarket", "MCP", "Agent Market", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "AtScale MCP Arabic: طبقة دلالية على Databricks — "
            "وكلاء Agent Bricks يفهمون الإيراد والهامش لا الجداول!"
        ),
        "lead": (
            "«الوكيل قرأ الجداول — فاخترع تعريفًا خاطئًا للإيراد». في 1 ديسمبر 2025، "
            "أعلنت <strong>AtScale</strong> عن توفر <strong>AtScale MCP Arabic</strong> "
            "في <strong>Databricks MCP Marketplace</strong>: خادم MCP يحوّل البيانات "
            "الخام إلى سياق دلالي جاهز للأعمال، ليعمل مع <strong>Agent Bricks</strong> "
            "دون هلوسة في التعريفات. الوكلاء يستدعون مقاييس محكومة مثل الإيراد "
            "والانسحاب والهامش والإسناد عبر <strong>Unity Catalog</strong> مع تدقيق "
            "كامل. التكامل يُمكّن بناء وكلاء توريد وتحسين سلسلة توريد وخدمات "
            "تحليلية بدون لوحات تقليدية — والنتائج تتطابق مع Excel وPower BI لأن "
            "المصدر واحد: الطبقة الدلالية. للمستشارين العرب في البيانات هذا منتج "
            "«طبقة ثقة» يُباع لفرق CIO التي تخاف من وكلاء تلخص بيانات خاطئة."
        ),
        "why": (
            "لماذا يهمّك: يقلّل مخاطر الهلوسة في التحليلات المؤسسية؛ يُسرّع نشر "
            "وكلاء Databricks من أيام إلى ساعات؛ يجمع الحوكمة مع بروتوكول MCP "
            "المفتوح؛ فرصة وكالة «وكلاء مالية وسلسلة توريد»؛ يستهدف مؤسسات لديها "
            "استثمار Databricks بالفعل."
        ),
        "caps": (
            "القدرات الأساسية: AtScale Semantic Layer؛ Databricks MCP Marketplace؛ "
            "Agent Bricks؛ مقاييس محكومة؛ Unity Catalog؛ تدقيق وصلاحيات؛ وكلاء "
            "توريد وتحليل؛ تكامل دقائق؛ توافق مع أدوات BI؛ خادم MCP مؤسسي."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل مبيعات يقرأ الإيراد الصحيح» — ربط AtScale "
            "مع Agent Bricks + 5 أسئلة عمل محكومة خلال 8–12 يومًا بـ580–4640 دولار "
            "لشركات التجزئة والاتصالات في الخليج."
        ),
        "money_title": "💡 كيف تربح من AtScale MCP Arabic؟",
        "money": [
            "<strong>ربط AtScale + Agent Bricks + 5 مقاييس محكومة:</strong> 8–12 يومًا — 580–4640 دولار/عميل.",
            "<strong>مراجعة حوكمة دلالية وتوثيق شهري:</strong> — 145–580 دولار/عميل/شهر.",
            "<strong>حزمة وكلاء سلسلة توريد جاهزة (3 سيناريوهات):</strong> — 890–3560 دولار/حزمة.",
            "<strong>ندوة «وكلاء بلا هلوسة مالية» لفرق البيانات:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["AtScale", "Databricks", "MCP", "Semantic Layer", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Remote MCP Arabic: خوادم مُدارة لـ Maps وBigQuery وGKE — "
            "نقطة نهاية عالمية بأمان IAM وModel Armor!"
        ),
        "lead": (
            "«كل فريق يثبّت خادم MCP محليًا مختلفًا — والإنتاج ينهار عند التحديث». "
            "في 10 ديسمبر 2025، أعلنت <strong>Google Cloud</strong> عن "
            "<strong>Google Remote MCP Arabic</strong>: خوادم <strong>MCP</strong> "
            "مُدارة عن بُعد على البنية التحتية لـ Google، بحيث يشير الوكيل أو "
            "Gemini CLI إلى نقطة نهاية موحّدة بدل إدارة حزم مفتوحة المصدر هشة. "
            "الإصدارات الأولى تشمل <strong>Google Maps Grounding Lite</strong> "
            "(أماكن، طقس، مسارات)، و<strong>BigQuery</strong> (استعلامات مع "
            "توقعات دون نقل البيانات للسياق)، و<strong>GCE</strong> و<strong>GKE</strong> "
            "لإدارة البنية والحاويات كأدوات قابلة للاكتشاف. مع <strong>Apigee</strong> "
            "يمكن تحويل واجهاتك الداخلية إلى أدوات للوكلاء، ومع <strong>Cloud API "
            "Registry</strong> و<strong>IAM</strong> و<strong>Model Armor</strong> "
            "تحصل على اكتشاف وحوكمة ودفاع ضد حقن الأوامر غير المباشرة. فرصة "
            "الربح: تكامل «وكيل سفر + خريطة» أو «وكيل مالي + BigQuery» للبنوك "
            "العربية خلال أيام."
        ),
        "why": (
            "لماذا يهمّك: يُزيل عبء تشغيل MCP محليًا؛ يجمع خدمات Google الشائعة "
            "في طبقة واحدة؛ أمان مؤسسي جاهز؛ مناسب لوكلاء دعم عملاء ومالية ولوجستيات؛ "
            "يُكمّل استراتيجيات Apigee لدى المؤسسات الكبرى."
        ),
        "caps": (
            "القدرات الأساسية: MCP مُدار عن بُعد؛ Maps Grounding Lite؛ BigQuery؛ "
            "GCE وGKE؛ Apigee كأدوات وكيل؛ Cloud API Registry؛ IAM وتدقيق؛ "
            "Model Armor؛ Gemini CLI؛ نشر تدريجي لخدمات إضافية."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل خرائط + طقس للسياحة» أو «وكيل تقارير BigQuery "
            "للمالية» — تصميم حوكمة و3 حالات استخدام خلال 7–11 يومًا بـ540–4320 "
            "دولار لوكالات التحول الرقمي في مصر والأردن والإمارات."
        ),
        "money_title": "💡 كيف تربح من Google Remote MCP Arabic؟",
        "money": [
            "<strong>تصميم 3 وكلاء على Google MCP (خرائط/بيانات/بنية):</strong> 7–11 يومًا — 540–4320 دولار/عميل.",
            "<strong>ربط Apigee واجهات داخلية كأدوات وكيل:</strong> — 95–380 دولار/واجهة.",
            "<strong>مراجعة أمان Model Armor وIAM ربع سنوية:</strong> — 160–640 دولار/مراجعة.",
            "<strong>ورشة «من CLI هش إلى MCP مُدار»:</strong> — 46–184 دولار/مقعد.",
        ],
        "tags": ["Google Cloud", "MCP", "BigQuery", "Apigee", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Keyfactor Command MCP Arabic: PKI للوكلاء على AWS Marketplace — "
            "شهادات متعددة المستخدمين وثقة رقمية للذكاء الاصطناعي!"
        ),
        "lead": (
            "«الوكيل طلب شهادة — فأعطيناه مفتاحًا شخصيًا في ملف نصّي». في 16 ديسمبر "
            "2025، أعلنت <strong>Keyfactor</strong> عن إتاحة <strong>Keyfactor "
            "Command MCP Arabic</strong> في <strong>AWS Marketplace</strong>: خادم "
            "MCP مُعاد هندسته لدعم <strong>عدة مستخدمين</strong> وعدة عملاء وكيل "
            "(ويب وسطح مكتب وجوال) يتصلون بنشر مركزي واحد — خطوة نحو "
            "<strong>PKI للذكاء الاصطناعي</strong> والثقة الرقمية للوكلاء. الصورة "
            "جاهزة للحاويات على AWS، مع إدارة مركزية ورؤية موحّدة لعمليات الشهادات "
            "التي تُسرّع نشر الصفر ثقة وتؤمّن بنية الوكلاء. للمستشارين الأمنيين "
            "العرب: هذا منتج تجريبي عالي القيمة — «تدقيق شهادات الوكلاء + نشر MCP "
            "آمن» — يبيع للبنوك والاتصالات التي تختبر Agentic AI تحت ضوابط صارمة."
        ),
        "why": (
            "لماذا يهمّك: يربط الأمان بالوكلاء لا بالبشر فقط؛ نشر سهل عبر AWS "
            "Marketplace؛ بنية متعددة المستخدمين للفرق الكبيرة؛ موضوع نادر يُميّز "
            "عرضك عن وكالات الذكاء الاصطناعي العامة؛ يتوافق مع اتجاه الثقة "
            "الرقمية في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: Keyfactor Command؛ MCP Server؛ AWS Marketplace؛ "
            "معمارية متعددة المستخدمين؛ حاوية جاهزة؛ إدارة مركزية؛ دعم عملاء وكيل "
            "متعددين؛ PKI للوكلاء؛ عمليات شهادات؛ نشر تجريبي آمن."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «نشر MCP شهادات للوكلاء في أسبوع» — تقييم مخاطر، "
            "نشر على AWS، وسياسات استخدام للفرق خلال 6–10 أيام بـ510–4080 دولار "
            "لمكاتب الأمن السيبراني في السعودية وقطر والكويت."
        ),
        "money_title": "💡 كيف تربح من Keyfactor Command MCP Arabic؟",
        "money": [
            "<strong>تقييم + نشر Keyfactor MCP على AWS للفرق:</strong> 6–10 أيام — 510–4080 دولار/عميل.",
            "<strong>سياسات شهادات وكيل ومراجعات امتثال شهرية:</strong> — 128–512 دولار/عميل/شهر.",
            "<strong>حزمة تدريب «PKI للوكلاء» للمهندسين:</strong> — 62–248 دولار/مقعد.",
            "<strong>تقرير جاهزية Agentic AI للبنوك (شهادات + حوكمة):</strong> — 380–1520 دولار/تقرير.",
        ],
        "tags": ["Keyfactor", "PKI", "AWS", "MCP", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 15 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 15 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 15 ديسمبر 2026 — 12 منتصف الليل (UTC)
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