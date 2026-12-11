#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 334-11-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 334
FILE_STEM = f"{EDITION_NUM}-11-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Microsoft Foundry IQ Arabic · Anthropic Agent Skills Open Standard Arabic · "
    "Salesforce Agentforce Sales in ChatGPT Arabic · ServiceNow Workplace Advisor Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Microsoft Foundry IQ Arabic الذي يُغذّي وكلاءك بمعرفة المؤسسة المحكومة من "
    "SharePoint وOneLake دون بناء RAG يدوي، إلى Anthropic Agent Skills Open Standard Arabic "
    "الذي يحوّل الخبرة المؤسسية إلى مهارات قابلة لإعادة الاستخدام ويفتح المعيار للعالم، "
    "ومن Salesforce Agentforce Sales in ChatGPT Arabic الذي يجعل إدارة علاقات العملاء "
    "محادثة حية داخل ChatGPT مع أولويات ذكية، إلى ServiceNow Workplace Advisor Arabic "
    "الذي يُجيب عن مساحات المكتب بالعربية قبل أن تضيع ساعات في التقارير — أربع قصص "
    "ليلية في 11 ديسمبر 2026 لمن يريد دخلًا من وكلاء المؤسسات والمهارات المفتوحة!"
)

HERO_SUB = (
    "ليلة البنّائين والمبيعات والعمليات: المعرفة لم تعد ملفات متفرقة بل محرك واحد، "
    "والمهارة لم تعد برومبت طويلًا بل حزمة تُباع وتُدار مركزيًا، والبيع لم يعد شاشة "
    "إضافية بل حوار مع بياناتك الحقيقية. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — "
    "عناوين تُشعل الفضول وجسم يُبقيك حتى آخر سطر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Microsoft Foundry IQ Arabic: محرك معرفة المؤسسة للوكلاء — SharePoint وOneLake والويب في نقطة واحدة محكومة!",
        "lead": (
            "«بنينا ثلاث طبقات RAG — وما زال الوكيل يُجيب بثقة على بيانات قديمة». في ديسمبر 2025، "
            "خلال <strong>Microsoft Ignite</strong>، كشفت <strong>Microsoft</strong> عن "
            "<strong>Microsoft Foundry IQ Arabic</strong> ضمن علامة <strong>Microsoft Foundry</strong> "
            "الموحّدة. المحرك يمنح الوكلاء وصولًا فوريًا إلى معرفة المؤسسة من "
            "<strong>SharePoint</strong> و<strong>OneLake</strong> و<strong>ADLS</strong> والويب، "
            "مع حوكمة عبر <strong>Microsoft Purview</strong>. بدل تجميع موصلات وقنوات استرجاع يدوية، "
            "تحصل على نقطة معرفة واحدة تُوجّه الاستعلام وتُرجع سياقًا موثوقًا للوكلاء المبنية في "
            "<strong>Agent Framework</strong> أو <strong>Hosted Agents</strong>. يتكامل مع "
            "<strong>Foundry Control Plane</strong> لمراقبة التكلفة والمخاطر عبر أسطول الوكلاء، "
            "ويدعم نشرًا بنقرة إلى <strong>Microsoft 365</strong> و<strong>Teams</strong>."
        ),
        "why": (
            "لماذا يهمّك: يختصر شهور هندسة معرفة لشركات عربية منظّمة؛ يطمئن قطاعات منظّمة "
            "بحوكمة Purview؛ فرصة شركات برمجيات B2B لبناء وكلاء جاهزين للعملاء دون إعادة "
            "اختراع الاسترجاع؛ يكمّل <strong>GPT-5.2</strong> في Foundry بعقل مؤسسي حقيقي؛ "
            "مناسب لوكالات تحوّل مستندات العميل إلى ذاكرة وكيل قابلة للبيع."
        ),
        "caps": (
            "القدرات الأساسية: Foundry IQ؛ استرجاع محكوم؛ SharePoint وOneLake؛ Purview؛ "
            "Agent Framework؛ Hosted Agents؛ Control Plane؛ كتالوج 1000+ أداة؛ نشر M365 وTeams؛ "
            "Model Router."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل يعرف شركتك» — ربط مصادر + سياسات Purview + وكيل تجريبي "
            "بـ880–7040 دولار + 220–880 دولار/شهر للمراقبة يخدم بنوك وتعليم وطاقة في الخليج "
            "ومصر."
        ),
        "money_title": "💡 كيف تربح من Microsoft Foundry IQ Arabic؟",
        "money": [
            "<strong>ربط مصادر + وكيل + حوكمة Purview:</strong> 10–24 يومًا — 880–7040 دولار/عميل.",
            "<strong>مراجعة جودة الإجابات وتحديث الفهارس شهريًا:</strong> — 220–880 دولار/عميل/شهر.",
            "<strong>قالب وكيل موارد بشرية على SharePoint:</strong> — 66–264 دولار/قالب.",
            "<strong>ورشة «من RAG يدوي إلى Foundry IQ»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["Microsoft", "Foundry", "IQ", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Anthropic Agent Skills Open Standard Arabic: معيار مفتوح للمهارات — خبرة الشركة في مجلد يُدار مركزيًا ويُباع!",
        "lead": (
            "«كل موظّف يكتب برومبت طويلًا لنفس التقرير — ولا أحد يتذكّر المعيار». في 18 ديسمبر 2025، "
            "أعلنت <strong>Anthropic</strong> عن <strong>Anthropic Agent Skills Open Standard Arabic</strong>: "
            "تحويل تقنية <strong>Agent Skills</strong> إلى معيار مفتوح مستقل مع مواصفة وSDK مرجعي "
            "على agentskills.io. المهارة مجلد يحتوي تعليمات ونصوصًا ومواردًا تُعلّم "
            "<strong>Claude</strong> أو أي وكيل متوافق كيف ينفّذ مهمة متخصصة بنفس الجودة كل مرة، "
            "عبر «إفصاح تدريجي» يحمي نافذة السياق. أدوات مثل <strong>VS Code</strong> و"
            "<strong>GitHub</strong> و<strong>Cursor</strong> اعتمدت المعيار؛ وشركاء مثل "
            "<strong>Atlassian</strong> و<strong>Figma</strong> و<strong>Stripe</strong> و"
            "<strong>Notion</strong> يقدّمون مهارات جاهزة. خطط <strong>Team</strong> و<strong>Enterprise</strong> "
            "تمنح إدارة مركزية لمن يُفعّل أي مهارة في المؤسسة."
        ),
        "why": (
            "لماذا يهمّك: يحوّل المعرفة الداخلية إلى منتج قابل للتكرار؛ فرصة استشاريين عرب "
            "لبناء مكتبات مهارات لقطاعات (قانون، تمويل، تسويق)؛ يقلّل الاعتماد على موظّف واحد "
            "«خبير البرومبت»؛ يفتح باب إعادة بيع المهارات بين العملاء المتشابهين؛ يتوافق مع "
            "اتجاه المؤسسات نحو وكلاء قابلة للتدقيق."
        ),
        "caps": (
            "القدرات الأساسية: معيار Skills مفتوح؛ مواصفة وSDK؛ إدارة مؤسسية؛ دليل شركاء؛ "
            "إفصاح تدريجي؛ توافق Claude وVS Code وCursor؛ مهارات Atlassian وFigma؛ حوكمة Team."
        ),
        "creators": (
            "للمبدعين العرب: استوديو «مهارات قابلة للبيع» — 8 مهارات قطاعية + سياسات نشر "
            "+ تدريب فرق بـ720–5760 دولار + 180–720 دولار/شهر للتحديث يخدم شركات خدمات "
            "ومكاتب محتوى في المنطقة."
        ),
        "money_title": "💡 كيف تربح من Anthropic Agent Skills Open Standard Arabic؟",
        "money": [
            "<strong>تصميم مكتبة مهارات + حوكمة + تدريب:</strong> 8–20 يومًا — 720–5760 دولار/عميل.",
            "<strong>مراجعة مهارات وتحديث إجراءات شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>حزمة 5 مهارات (عرض، عقد، تقرير، بريد، امتثال):</strong> — 55–220 دولار/حزمة.",
            "<strong>دورة «من برومبت إلى Skill مؤسسي»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Skills", "Open", "Claude", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Salesforce Agentforce Sales in ChatGPT Arabic: علاقات العملاء داخل المحادثة — أولويات، تحديثات، وتفويض للوكلاء!",
        "lead": (
            "«فتحت خمس نوافذ لأعرف من أتصل به اليوم — والاجتماع بدأ قبل دقيقة». في 17 ديسمبر 2025، "
            "أعلنت <strong>Salesforce</strong> عن <strong>Salesforce Agentforce Sales in ChatGPT Arabic</strong>: "
            "تطبيق في <strong>ChatGPT</strong> يجلب سياق الأعمال الحقيقي من <strong>Salesforce</strong> — "
            "الخط، تاريخ العميل، والأولويات الاستراتيجية. عند سؤالك عن أهم عميل محتمل، لا يعتمد "
            "على درجة واحدة بل يمزج صحة الخط وإشارات السوق الخارجية. يمكنك تفويض المتابعة: "
            "«عيّن العملاء الأقل أولوية لوكيل المشاركة» فيُنفَّذ دون تنقّل بين الشاشات. "
            "بعد مكالمة ناجحة تكتب: «حدّث الفرصة إلى Closed Won» فيُحفظ فورًا. يُولّد خططًا "
            "استراتيجية بأولويات ومؤشرات أداء ومخاطر ويُعيدها إلى Salesforce. النسخة التجريبية "
            "المفتوحة متاحة لعملاء <strong>Agentforce for Sales</strong> و<strong>Agentforce 1</strong>."
        ),
        "why": (
            "لماذا يهمّك: يُقرب إدارة علاقات العملاء لفرق مبيعات عربية تستخدم ChatGPT يوميًا؛ يقلّل "
            "احتكاك التبنّي لدى الشركات التي استثمرت في Salesforce؛ فرصة شركاء التطبيق لبيع "
            "«تهيئة مبيعات محادثية»؛ يفتح خدمات تدريب مبيعات على أسلوب التفويض الوكائي؛ "
            "يمهد لدمج المبيعات مع بقية وكلاء Agentforce."
        ),
        "caps": (
            "القدرات الأساسية: تطبيق ChatGPT؛ سياق Salesforce؛ أولوية ذكية؛ تفويض Engagement Agent؛ "
            "تحديث سجلات بالمحادثة؛ خطط استراتيجية؛ Agentforce for Sales؛ Open Beta؛ "
            "إشارات سوق خارجية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «مبيعات تتكلّم» — ربط التطبيق + قواعد أولوية + تدريب بائعين "
            "بـ680–5440 دولار + 170–680 دولار/شهر لضبط التعليمات يخدم شركات B2B وتوزيع "
            "في الخليج وشمال أفريقيا."
        ),
        "money_title": "💡 كيف تربح من Salesforce Agentforce Sales in ChatGPT Arabic؟",
        "money": [
            "<strong>ربط التطبيق + سياسات أولوية + تدريب مبيعات:</strong> 7–18 يومًا — 680–5440 دولار/عميل.",
            "<strong>مراجعة تفويضات الوكلاء وتحديث قواعد الخط شهريًا:</strong> — 170–680 دولار/عميل/شهر.",
            "<strong>دليل 15 أمرًا محادثيًا للبائعين بالعربية:</strong> — 52–208 دولار/دليل.",
            "<strong>ورشة «بيع بالمحادثة لا بالنقرات»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Salesforce", "Agentforce", "ChatGPT", "CRM", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "ServiceNow Workplace Advisor Arabic: مساحات المكتب تُجيب بالعربية — بطاقات رؤى ومحادثة فورية!",
        "lead": (
            "«أين ذهبت نسبة الإشغال هذا الأسبوع؟ — انتظرت تقريرًا ثلاثة أيام». في ديسمبر 2025، "
            "أطلقت <strong>ServiceNow</strong> <strong>ServiceNow Workplace Advisor Arabic</strong> ضمن "
            "إصدار <strong>Workplace Service Delivery</strong>: ذكاء وكائي لمديري المساحات والمرافق. "
            "عبر لوحة <strong>Now Assist</strong> تسأل بلغة طبيعية عن الحجوزات والإشغال والاتجاهات "
            "فتصل إجابة سياقية دون تذكّر أسماء التقارير. <strong>Insight Cards</strong> على "
            "لوحات <strong>Workplace Central</strong> تُبرز مؤشرات مثل معدلات الإشغال عبر "
            "المباني والطوابق وأنماط الحجز والمقاييس البيئية — قابلة للضبط من مسؤول المكتب. "
            "لا يستبدل الخبير البشري بل يُسرّع ما كان يستغرق ساعات من التنقّل بين الأنظمة، "
            "ويتكامل مع حزم Workplace Core وReservation Management وNow Assist for WSD."
        ),
        "why": (
            "لماذا يهمّك: مهم لشركات عربية تهجّر نماذج العمل الهجين؛ فرصة شركاء ServiceNow "
            "لبيع «مستشار مساحات»؛ مكاتب إدارة مرافق تقدّم تقارير ذكية مدفوعة؛ يقلّل تكلفة "
            "القرارات اليومية في المكاتب الكبرى؛ يكمّل وكلاء الصوت والموارد البشرية في نفس المنصة."
        ),
        "caps": (
            "القدرات الأساسية: Workplace Advisor؛ Now Assist Q&A؛ Insight Cards؛ Workplace Central؛ "
            "إشغال وحجوزات؛ ضبط مؤشرات؛ WSD Q4 2025؛ تكامل Workplace Core؛ ذكاء عبر القنوات."
        ),
        "creators": (
            "للمبدعين العرب: عرض «مكتب ذكي بالأرقام» — ضبط بطاقات رؤى + أسئلة عربية جاهزة "
            "+ تدريب فريق مرافق بـ640–5120 دولار + 160–640 دولار/شهر للمراجعة يخدم مجموعات "
            "عقارية ومستشفيات وجامعات في المنطقة."
        ),
        "money_title": "💡 كيف تربح من ServiceNow Workplace Advisor Arabic؟",
        "money": [
            "<strong>ضبط Insight Cards + قوالب أسئلة + تدريب:</strong> 8–18 يومًا — 640–5120 دولار/عميل.",
            "<strong>تقرير إشغال شهري وتحديث مؤشرات:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>حزمة 12 سؤالًا جاهزًا لمديري المساحات:</strong> — 48–192 دولار/حزمة.",
            "<strong>ندوة «قرارات المكتب بالمحادثة»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["ServiceNow", "Workplace", "Now Assist", "Facilities", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Microsoft Foundry IQ Arabic، "
        "Anthropic Agent Skills Open Standard Arabic، Salesforce Agentforce Sales in ChatGPT Arabic، "
        "ServiceNow Workplace Advisor Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 11 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 11 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 11 ديسمبر 2026 — 12 منتصف الليل (UTC)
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