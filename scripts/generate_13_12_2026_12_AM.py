#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 340-13-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 340
FILE_STEM = f"{EDITION_NUM}-13-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Workspace Studio Arabic · LangSmith Agent Builder Arabic · "
    "Amazon Nova Act Arabic · Airia Agent Builder Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Workspace Studio Arabic الذي يحوّل جملة عربية أو إنجليزية إلى وكيل "
    "يعمل داخل Gmail وDrive وChat مع Gemini 3 دون سطر كود، إلى LangSmith Agent Builder "
    "Arabic الذي يبني وكلاء إنتاجية من محادثة واحدة ويربط أدواتك عبر MCP ويُشارَك "
    "داخل مساحة العمل، ومن Amazon Nova Act Arabic الخدمة على AWS التي تصل إلى نحو 90٪ "
    "موثوقية في أتمتة واجهات CRM من Playground إلى نشر بلا طبقة ترجمة، إلى Airia Agent "
    "Builder Arabic الذي يصف خطة كاملة من اللغة الطبيعية ويرسم سير العمل على اللوحة "
    "مباشرة — أربع قصص ليلية في 13 ديسمبر 2026 لمن يريد دخلًا من وكلاء الموظفين "
    "والبناء بالمحادثة وأتمتة الواجهات والمهارات القابلة للبيع!"
)

HERO_SUB = (
    "ليلة المنفّذين والمستشارين: لم يعد الوكيل حكرًا على مهندس، ولا المختبر حكرًا على "
    "مختبر R&D — كل موظّف يمكنه أتمتة يومه، وكل وكالة يمكنها نشر أسطول موثوق على AWS، "
    "وكل مستشار يمكنه تغليف «بناء باللغة» كمنتج شهري. أربع أخبار عالمية مع صندوق ذهبي "
    "لكل خبر — عناوين تُشعل الفضول وخطط ربح يمكن عرضها على عميل قبل طلوع الشمس."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Workspace Studio Arabic: صمّم وكلاءك داخل Workspace — "
            "قوالب جاهزة وخطوات Asana وJira وSalesforce دون برمجة!"
        ),
        "lead": (
            "«أرسلت نفس الرد على أسئلة العملاء مئة مرة هذا الأسبوع — وأنا أعلم أن هناك قاعدة "
            "لكن لا أحد كتبها كأتمتة». في 3 ديسمبر 2025، أعلنت <strong>Google</strong> "
            "الإتاحة العامة لـ<strong>Google Workspace Studio Arabic</strong>: المكان الموحّد "
            "لتصميم وإدارة ومشاركة الوكلاء داخل <strong>Google Workspace</strong>. يعتمد "
            "الاستوديو على قدرات <strong>Gemini 3</strong> في الاستدلال والفهم متعدد "
            "الوسائط، فيبني وكيلًا من وصف طبيعي — مثل: «إذا ورد سؤال في البريد فعَلّم "
            "الرسالة للردّ ونبّهني في Chat» — أو من عشرات القوالب الجاهزة. الوكلاء "
            "تفهم سياق العمل عبر Gmail وDrive وChat، وتتصل بمنصات مثل <strong>Asana</strong> "
            "و<strong>Jira</strong> و<strong>Mailchimp</strong> و<strong>Salesforce</strong>، "
            "مع خطوات مخصّصة عبر <strong>Apps Script</strong> للأنظمة الداخلية ووكلاء "
            "<strong>ADK</strong> ونماذج <strong>Vertex AI</strong> للفرق التقنية. النشر "
            "يتدرّج لعملاء الأعمال خلال الأسابيع القادمة."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوقًا هائلاً لاستشاريي إنتاجية عرب يخدمون شركات تستخدم "
            "Workspace بالفعل؛ يقلّل مقاومة التبنّي لأن الوكيل يعيش حيث يعمل الموظّف؛ "
            "فرصة تدريب «أتمتة لكل قسم»؛ مناسب لوكالات تبيع قوالب وكلاء لكل عميل؛ "
            "يكمّل مهارات لا تتطلّب استبدال Microsoft 365 فورًا."
        ),
        "caps": (
            "القدرات الأساسية: Workspace Studio؛ Gemini 3؛ قوالب؛ لغة طبيعية؛ Gmail وDrive "
            "وChat؛ تكامل Asana وJira وSalesforce؛ Apps Script؛ Vertex AI؛ ADK؛ لوحات جانبية؛ "
            "مشاركة وكلاء."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع Studio» — تدقيق عمليات + 5 وكلاء منشورة + دليل "
            "استخدام بـ600–4800 دولار + 150–600 دولار/شهر للتحديث يخدم شركات خدمات وتعليم "
            "وتجارة في الخليج والمغرب."
        ),
        "money_title": "💡 كيف تربح من Google Workspace Studio Arabic؟",
        "money": [
            "<strong>تدقيق عمل + 5 وكلاء Studio + تدريب فرق:</strong> 6–16 يومًا — 600–4800 دولار/عميل.",
            "<strong>صيانة قواعد ومراجعة سجل تشغيل شهريًا:</strong> — 150–600 دولار/عميل/شهر.",
            "<strong>قوالب قطاعية (موارد بشرية، مبيعات، دعم):</strong> — 50–200 دولار/قالب.",
            "<strong>ندوة «وكيل لكل موظّف دون كود»:</strong> — 35–140 دولار/مقعد.",
        ],
        "tags": ["Google", "Workspace Studio", "Gemini", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "LangSmith Agent Builder Arabic: من فكرة في الشات إلى وكيل إنتاجي — "
            "MCP ونماذج متعددة واستنساخ بنقرة واحدة!"
        ),
        "lead": (
            "«رسمنا مخططًا على لوحة بيضاء لكن لا أحد يملك وقت تحويله إلى workflow يعمل عند "
            "الظهيرة». في 2 ديسمبر 2025، أعلنت <strong>LangChain</strong> الإصدار التجريبي "
            "العام لـ<strong>LangSmith Agent Builder Arabic</strong>: باني وكلاء بالمحادثة "
            "لإنشاء وكلاء جاهزة للإنتاج دون كتابة كود. الوكيل يوجّهك من الفكرة إلى النشر، "
            "يبني المطالبات التفصيلية ويختار الأدوات وفق ممارسات LangSmith من ملايين "
            "المطوّرين. الجديد في البيتا: ربط أدوات عبر <strong>MCP</strong> لأنظمة داخلية، "
            "وكلاء مشتركة داخل مساحة العمل مع استنساخ بنقرة، دعم نماذج <strong>OpenAI</strong> "
            "و<strong>Anthropic</strong>، واستدعاء برمجي عبر API للتضمين في أنظمة قائمة، "
            "مع واجهة مبسطة في تبويب مستقل داخل LangSmith."
        ),
        "why": (
            "لماذا يهمّك: يختصر زمن POC لوكالات عرب تبني وكلاء للعملاء؛ يجمع البناء مع "
            "مراقبة LangSmith لخدمات مدارة؛ فرصة «مكتبة وكلاء قابلة لإعادة البيع» داخل "
            "مساحة العميل؛ مناسب لفرق مبيعات وتشغيل تريد أتمتة دون انتظار IT؛ يدعم مسارات "
            "تقنية وغير تقنية."
        ),
        "caps": (
            "القدرات الأساسية: Agent Builder؛ شات؛ MCP؛ workspace agents؛ استنساخ؛ OpenAI "
            "وAnthropic؛ API؛ LangSmith tab؛ وكلاء إنتاجية؛ دون كود."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «ثلاثة وكلاء LangSmith» — بحث عملاء + فرز تذاكر + تقارير "
            "أسبوعية بـ560–4480 دولار + 140–560 دولار/شهر للضبط يخدم شركات ناشئة ووكالات "
            "تسويق في مصر والأردن والإمارات."
        ),
        "money_title": "💡 كيف تربح من LangSmith Agent Builder Arabic؟",
        "money": [
            "<strong>تصميم 3 وكلاء + MCP + تدريب:</strong> 7–18 يومًا — 560–4480 دولار/عميل.",
            "<strong>مراجعة مطالبات وأدوات شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>حزمة وكلاء جاهزة (مبيعات، دعم، موارد بشرية):</strong> — 48–192 دولار/حزمة.",
            "<strong>ورشة «بناء وكيل كشريك LangSmith»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["LangChain", "LangSmith", "Agent Builder", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Amazon Nova Act Arabic: أسطول وكلاء موثوق على AWS — "
            "Playground بلا كود وامتداد VS Code ونشر بأمرين!"
        ),
        "lead": (
            "«الوكيل نجح في التجربة ثلاث مرات ثم فشل أمام العميل في المرة الرابعة». في 2 ديسمبر "
            "2025، أصبحت <strong>Amazon Nova Act Arabic</strong> خدمة متاحة عامة على "
            "<strong>AWS</strong> لبناء وإدارة وكلاء دقيقة على نطاق مؤسسي. تقارير العملاء "
            "تتحدث عن نحو <strong>90٪</strong> موثوقية في مسارات تعتمد على واجهات المستخدم — "
            "مثل تحديث سجل في نظام CRM — مع Playground بلا كود لبدء النموذج في دقائق، "
            "ومن ثم امتداد لـ<strong>VS Code</strong> و<strong>Cursor</strong> و<strong>Kiro</strong> "
            "يمزج لغة طبيعية و<strong>Python</strong> مع متصفح مدمج للاختبار المباشر. "
            "النشر من الامتداد يستخدم خدمات AWS المعتادة، مع وحدة تحكم Nova Act لمراجعة "
            "التشغيلات وقدرات <strong>human-in-the-loop</strong> ومعاينة لاستدعاء الأدوات — "
            "هدف Amazon: زميل رقمي تثق به في عمليات حساسة."
        ),
        "why": (
            "لماذا يهمّك: مناسب لشركات عرب تعمل على أنظمة ويب قديمة بلا API كامل؛ فرصة "
            "أتمتة عمليات خلفية للبنوك والتأمين واللوجستيات؛ يقلّل مخاطر «العروض التوضيحية "
            "الوهمية»؛ يكمّل استشاري AWS الحالي بمنتج وكلاء UI؛ مسار واضح من نموذج إلى إنتاج."
        ),
        "caps": (
            "القدرات الأساسية: Nova Act؛ AWS؛ Playground؛ امتداد IDE؛ Python؛ نشر؛ وحدة تحكم؛ "
            "90٪ موثوقية UI؛ human-in-the-loop؛ tool calling؛ CLI وSDK."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل CRM موثوق» — تحليل مسار + بناء + نشر + تسليم تشغيل "
            "بـ780–6240 دولار + 195–780 دولار/شهر للمراقبة يخدم مزودي خدمات وشركات تقنية "
            "في السعودية وقطر."
        ),
        "money_title": "💡 كيف تربح من Amazon Nova Act Arabic؟",
        "money": [
            "<strong>تحليل مسار UI + بناء Nova Act + نشر AWS:</strong> 10–22 يومًا — 780–6240 دولار/عميل.",
            "<strong>مراجعة تشغيلات وضبط موثوقية شهريًا:</strong> — 195–780 دولار/عميل/شهر.",
            "<strong>قالب وكيل لقطاع (تأمين، لوجستيات):</strong> — 58–232 دولار/قالب.",
            "<strong>دورة «من Playground إلى إنتاج على AWS»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Amazon", "Nova Act", "AWS", "UI Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Airia Agent Builder Arabic: صف رؤيتك بالعربية — "
            "الخطة تُبنى على اللوحة أمامك ثم تختبر وتنشر!"
        ),
        "lead": (
            "«أردنا وكيلًا يجمع بين نموذجين وذاكرة وتوجيه شرطي — والمخطط بقي على Slack لأسبوعين». "
            "في 9 ديسمبر 2025، أطلقت <strong>Airia</strong> قدرات <strong>Airia Agent Builder "
            "Arabic</strong> لبناء سير عمل وكيلي باللغة الطبيعية داخل منصة Airia. العملية "
            "ثلاث مراحل: <strong>Describe &amp; Plan</strong> حيث تصف الفكرة فيحلّلها النظام "
            "ويُعدّ خطة؛ ثم <strong>Build &amp; Iterate</strong> حيث يُنشئ كل خطوة على "
            "اللوحة المرئية في الوقت الفعلي — نماذج، أدوات، توجيه، كود Python، وذاكرة؛ "
            "وأخيرًا <strong>Test &amp; Deploy</strong> مع تحليل بالذكاء الاصطناعي لتحسين "
            "الوكلاء القائمة قبل الإطلاق. الهدف: إزالة حاجز «معرفة الرسم على اللوحة» بين "
            "صاحب الفكرة والمنتج القابل للنشر."
        ),
        "why": (
            "لماذا يهمّك: يفتح خدمة «ترجمة فكرة العميل إلى وكيل» لوكالات عرب؛ مناسب لقطاعات "
            "تنظيمية تحتاج مراجعة بصرية لكل خطوة؛ يقلّل دورة التسليم مقارنة بالبناء اليدوي "
            "على canvas؛ فرصة اشتراكات مدارة على منصة Airia؛ يخدم فرق لا تملك مهندسي LangChain."
        ),
        "caps": (
            "القدرات الأساسية: Airia Agent Builder؛ لغة طبيعية؛ Describe & Plan؛ Build & Iterate؛ "
            "لوحة مرئية؛ Python؛ ذاكرة؛ توجيه؛ Test & Deploy؛ تحسين وكلاء قائمة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «فكرة إلى وكيل في 10 أيام» — ورشة تصفية + بناء على Airia "
            "+ اختبار قبول بـ540–4320 دولار + 135–540 دولار/شهر للتحسين يخدم حاضنات وتقنية "
            "مالية في المغرب وتونس والخليج."
        ),
        "money_title": "💡 كيف تربح من Airia Agent Builder Arabic؟",
        "money": [
            "<strong>ورشة فكرة + بناء Airia + اختبار قبول:</strong> 8–16 يومًا — 540–4320 دولار/عميل.",
            "<strong>تحسين مطالبات ومراجعة لوحة شهريًا:</strong> — 135–540 دولار/عميل/شهر.",
            "<strong>حزمة 3 وكلاء قطاعية جاهزة للنسخ:</strong> — 46–184 دولار/حزمة.",
            "<strong>ندوة «صف الوكيل بلغتك»:</strong> — 32–128 دولار/مقعد.",
        ],
        "tags": ["Airia", "Agent Builder", "No-Code", "Workflow", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 13 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 13 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 13 ديسمبر 2026 — 12 منتصف الليل (UTC)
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