#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 332-10-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 332
FILE_STEM = f"{EDITION_NUM}-10-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AWS Kiro Autonomous Agent Arabic · Amazon Nova Act Arabic · "
    "AWS Bedrock AgentCore Policy Arabic · Meta Metamate Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من AWS Kiro Autonomous Agent Arabic الذي يُغلق مهام المستودع ويُعدّ pull requests "
    "لساعات دون أن تفقد السياق، إلى Amazon Nova Act Arabic الذي يُشغّل أساطيل وكلاء موثوقة "
    "لأتمتة واجهات الويب في الإنتاج، ومن AWS Bedrock AgentCore Policy Arabic الذي يحدّد "
    "حدود الوكيل بلغة طبيعية ويُقيّم سلوكه ويُعلّمه من التجارب، إلى Meta Metamate Arabic "
    "الذي يُثبت أن كل مؤسسة كبيرة تحتاج ذكاءً داخليًا مخصّصًا — أربع قصص صباحية في "
    "10 ديسمبر 2026 لمن يريد دخلًا من الوكلاء الطويلة والحوكمة والمنتجات الداخلية!"
)

HERO_SUB = (
    "صباح المطورين ومدراء العمليات: الكود لم يعد «جلسة واحدة» بل مشروع يومي، والمتصفح "
    "أصبح ساحة إنتاج، والامتثال يُكتب بالعربية والإنجليزية قبل أن يُفعّل الوكيل. أربع "
    "أخبار عالمية مع صندوق ذهبي لكل خبر — أسلوب يشدّك من السطر الأول وأفكار ربح يمكن "
    "بيعها هذا الأسبوع."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "AWS Kiro Autonomous Agent Arabic: مطوّر افتراضي يعمل أيامًا — من GitHub إلى pull requests وأنت تختار ما يُدمَج!",
        "lead": (
            "«الـ backlog يكبر والمراجعات تتأخر ولا أحد يريد ترك الميزة نصف مكتملة». في 2 ديسمبر 2025، "
            "أعلنت <strong>AWS</strong> عن فئة جديدة: <strong>frontier agents</strong> — وكلاء "
            "مستقلون يعملون ساعات وأيامًا دون تدخل مستمر. أبرزها <strong>AWS Kiro Autonomous Agent Arabic</strong>: "
            "مطوّر افتراضي يحافظ على السياق عبر الجلسات، يتعلّم من مراجعاتك وتعليقاتك، "
            "يربط المستودعات وJira وSlack وخطوط CI، ويُنجز من معالجة الأخطاء إلى تحسين "
            "تغطية الاختبارات — حتى التغيير الواحد يمكن أن يمتد عبر عدة مستودعات. "
            "تُعيّن المهمة من GitHub، فيخطط الوكيل ويُقدّم التعديلات كـ pull requests مقترحة "
            "فيبقى القرار النهائي بيدك. للفريق: مورد مشترك يبني فهمًا جماعيًا للكود والمعايير."
        ),
        "why": (
            "لماذا يهمّك: انتقال من «مساعد لسطر واحد» إلى «عضو فريق»؛ تقليل وقت المطورين "
            "على المهام الخلفية؛ فرصة شركاء AWS لبيع الإعداد والحوكمة؛ شركات عربية تعوّض "
            "نقص الكوادر بتشغيل وكيل بإشراف بشري؛ تكامل أدوات العمل الحالية دون هجرة منصة."
        ),
        "caps": (
            "القدرات الأساسية: Kiro autonomous agent؛ معاينة؛ سياق دائم؛ multi-repo؛ GitHub/Jira/Slack؛ "
            "triaging bugs؛ coverage؛ PRs مقترحة؛ frontier agents؛ تعلّم من المراجعات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «Kiro في فريقك» — ربط مستودعات + سياسات مراجعة + 5 مهام "
            "متكررة + تدريب قادة تقنية بـ720–5760 دولار + 180–720 دولار/شهر لضبط السياسات "
            "يخدم شركات ناشئة ووكالات برمجيات تريد تسريع الإصدار دون توسيع الفريق."
        ),
        "money_title": "💡 كيف تربح من AWS Kiro Autonomous Agent Arabic؟",
        "money": [
            "<strong>ربط repos + سياسات + 5 مهام Kiro + تدريب:</strong> 6–18 يومًا — 720–5760 دولار/عميل.",
            "<strong>مراجعة PRs الوكيل وضبط المطالبات شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>قالب حوكمة «من يُوافق على دمج Kiro»:</strong> — 45–180 دولار/مستند.",
            "<strong>ورشة «وكيل برمجة طويل المدى بإشراف بشري»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["AWS", "Kiro", "Frontier", "DevAgents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Amazon Nova Act Arabic: أتمتة واجهات الويب في الإنتاج — أسطول وكلاء موثوقة بتكلفة منخفضة!",
        "lead": (
            "«الموظفون يكررون نفس النقرات في البوابات الحكومية والتأمين والتجارة الإلكترونية كل يوم». "
            "في 2 ديسمبر 2025، أصبحت <strong>Amazon Nova Act Arabic</strong> متاحة عامة في "
            "<strong>US East (N. Virginia)</strong>: خدمة لبناء وإدارة أساطيل وكلاء عالية "
            "الموثوقية لأتمتة سير عمل واجهة المستخدم في الإنتاج. مدعومة بنموذج "
            "<strong>Nova 2 Lite</strong> المخصّص، تُكمل المهام المتكررة في المتصفح، "
            "تستدعي أدواتًا أو واجهات برمجية، وتُصعّد للمشرف البشري عند الحاجة. "
            "يمكن الجمع بين لغة طبيعية وكود Python لمسارات دقيقة؛ التجريب على "
            "<strong>nova.amazon.com/act</strong>، ثم النشر عبر امتداد IDE إلى AWS في خطوات قليلة."
        ),
        "why": (
            "لماذا يهمّك: أتمتة RPA تقليدية كانت بطيئة وباهظة؛ Nova Act يستهدف موثوقية "
            "الإنتاج؛ فرصة قوية لشركات الخدمات في الخليج ومصر لأتمتة بوابات B2B؛ "
            "نموذج تسعير يفضّله أصحاب المشاريع الصغيرة؛ يكمّل الوكلاء النصية التي لا "
            "تلمس الشاشة فعليًا."
        ),
        "caps": (
            "القدرات الأساسية: Nova Act GA؛ Nova 2 Lite؛ UI workflows؛ Python + NL؛ playground؛ "
            "IDE extension؛ تصعيد بشري؛ US East؛ موثوقية عالية؛ تكلفة منخفضة."
        ),
        "creators": (
            "للمبدعين العرب: منتج «بوابة واحدة مؤتمتة» — تحليل خطوات + بناء سكربت Nova Act "
            "+ اختبار + تشغيل شهري بـ560–4480 دولار إعدادًا + 140–560 دولار/شهر للصيانة "
            "يخدم شركات تأمين وعقارات وموارد بشرية تعتمد على أنظمة ويب قديمة."
        ),
        "money_title": "💡 كيف تربح من Amazon Nova Act Arabic؟",
        "money": [
            "<strong>تحليل + سكربت Nova Act + اختبار + نشر:</strong> 5–15 يومًا — 560–4480 دولار/عميل.",
            "<strong>مراقبة تشغيل وتحديث selectors شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>حزمة 3 سير عمل جاهزة (تقارير، إدخال بيانات، متابعة طلبات):</strong> — 52–208 دولار/حزمة.",
            "<strong>دورة «أتمتة المتصفح للإنتاج بدون فوضى»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["AWS", "Nova Act", "RPA", "Browser", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "AWS Bedrock AgentCore Policy Arabic: حدود بلغة طبيعية — تقييم جودة وذاكرة تتعلّم من التجارب!",
        "lead": (
            "«الوكيل نفّذ أمرًا لم نكن نريده — واكتشفنا ذلك بعد أسبوع». في ديسمبر 2025، "
            "وسّعت <strong>AWS</strong> منصة <strong>Amazon Bedrock AgentCore</strong> بثلاث "
            "قدرات تحت مظلة <strong>AWS Bedrock AgentCore Policy Arabic</strong>: "
            "<strong>Policy</strong> يحدّد باللغة الطبيعية ما يمكن للوكيل الوصول إليه من أدوات "
            "وبيانات — ويُفحص القرار في أجزاء من الثانية عبر AgentCore Gateway؛ "
            "<strong>AgentCore Evaluations</strong> مع 13 مقيّمًا جاهزًا للصحة والسلامة ودقة "
            "اختيار الأدوات وتجميع عينات من الإنتاج؛ و<strong>ذاكرة episodic</strong> تلتقط "
            "السياق والاستدلال والنتائج لتعلّم الوكيل من تجارب سابقة وتحسين القرارات لاحقًا."
        ),
        "why": (
            "لماذا يهمّك: الحوكمة لم تعد بعد الإطلاق بل شرط الإطلاق؛ سياسات بلغة طبيعية "
            "تُسرّع الامتثال للفرق العربية؛ التقييم المستمر يقلّل مفاجآت الإنتاج؛ الذاكرة "
            "الإبيسودية تُقلّل تكرار التعليمات الطويلة — منتج استشاري «وكيل آمن» للبنوك "
            "والقطاع الحكومي."
        ),
        "caps": (
            "القدرات الأساسية: Policy NL؛ Gateway؛ Evaluations؛ 13 evaluators؛ عينات حية؛ "
            "تنبيهات؛ Episodic Memory؛ تعلّم من الحلقات؛ Salesforce/Slack/MCP tools."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل جاهز للتدقيق» — صياغة سياسات + إعداد evaluations "
            "+ ذاكرة + تقرير امتثال بـ640–5120 دولار + 160–640 دولار/شهر لمراجعة العينات "
            "يخدم بنوك رقمية وشركات اتصالات وفينتك في المنطقة."
        ),
        "money_title": "💡 كيف تربح من AWS Bedrock AgentCore Policy Arabic؟",
        "money": [
            "<strong>سياسات + evaluations + ذاكرة + تقرير امتثال:</strong> 7–20 يومًا — 640–5120 دولار/عميل.",
            "<strong>مراجعة عينات الإنتاج وتعديل السياسات شهريًا:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>مكتبة 8 سياسات جاهزة (مبيعات، دعم، مالية، موارد بشرية):</strong> — 55–220 دولار/حزمة.",
            "<strong>ندوة «الوكيل المستقل بحدود واضحة»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["AWS", "AgentCore", "Policy", "Governance", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Meta Metamate Arabic: درس من داخل Meta — كل مؤسسة كبيرة تحتاج ذكاءً داخليًا ووكلاء يُبنون في المتصفح!",
        "lead": (
            "«لماذا لا يعرف مساعد الذكاء سياستنا الداخلية لطلبات الإجازة؟». في ديسمبر 2025، "
            "عرض سوميث تشنتالا من <strong>Meta</strong> منتجًا داخليًا اسمه "
            "<strong>Meta Metamate Arabic</strong> — مساعد توليدي مبني على ضخامة وثائق الشركة "
            "الداخلية، أقرب لتجربة بحث ذكي لكنه يتجاوزها: تلخيص مستندات، استرجاع من wikis، "
            "تصوّر بيانات، متابعة مشاريع، وتحليل تغييرات برمجية. الميزة الحاسمة: بناء "
            "<strong>وكلاء مخصّصين داخل المتصفح</strong> بلغة شبيهة بـ Python لفرق محددة "
            "(بوتات on-call، أدوات مشروع). قالت إيستر كروفورد من Meta إن الشركات الكبيرة "
            "بدون أداة ذكاء داخلية «تتأخر عن المنحنى» — درس مباشر لمجموعات عربية في التجارة "
            "والاتصالات والخدمات المالية."
        ),
        "why": (
            "لماذا يهمّك: نموذج قابل للتكرار — RAG على Confluence وSharePoint وNotion؛ "
            "وكلاء متخصصون أسرع من chatbot عام؛ فرصة لبناء «Metamate عربي» لعملاء مؤسسات؛ "
            "الخصوصية والبيانات تبقى داخل الشركة؛ يُكمّل منتجات SaaS العامة التي لا تعرف "
            "مصطلحاتكم الداخلية."
        ),
        "caps": (
            "القدرات الأساسية: Metamate؛ corpus داخلي؛ وكلاء في المتصفح؛ summarization؛ "
            "wikis؛ تصوّر؛ on-call bots؛ ML مدمج؛ إنتاجية موظفين؛ نموذج مؤسسي."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مساعد داخلي من أسبوعين» — فهرسة وثائق + 3 وكلاء قطاعية "
            "+ سياسة خصوصية + تدريب موظفين بـ880–7040 دولار + 220–880 دولار/شهر للتحديث "
            "يخدم مجموعات holding وشركات توظّف أكثر من مائتي موظّف."
        ),
        "money_title": "💡 كيف تربح من Meta Metamate Arabic (نموذج المنتج الداخلي)؟",
        "money": [
            "<strong>فهرسة + 3 وكلاء داخلية + تدريب + خصوصية:</strong> 10–25 يومًا — 880–7040 دولار/عميل.",
            "<strong>تحديث وثائق ومراجعة إجابات الوكلاء شهريًا:</strong> — 220–880 دولار/عميل/شهر.",
            "<strong>قالب وكيل on-call + دليل تشغيل:</strong> — 60–240 دولار/قالب.",
            "<strong>ورشة «ابنِ ذكاء شركتك لا تكتفِ بChatGPT عام»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Meta", "Metamate", "Internal AI", "Agents", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — AWS Kiro Autonomous Agent Arabic، "
        "Amazon Nova Act Arabic، AWS Bedrock AgentCore Policy Arabic، Meta Metamate Arabic، "
        "وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 10 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 10 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 10 ديسمبر 2026 — 8 صباحًا (UTC)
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