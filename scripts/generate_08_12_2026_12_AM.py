#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 325-08-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 325
FILE_STEM = f"{EDITION_NUM}-08-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Krea Bots Arabic · Gemini system_input Arabic · "
    "Zapier Agent Zaps Arabic · YandexGPT 4 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Krea Bots Arabic الذي يُحوّل استوديوك الإبداعي إلى فريق رقمي يذكرونه بـ @ ويُنتج صورًا وفيديو وصوتًا وثلاثي الأبعاد، "
    "إلى Gemini system_input Arabic الذي يغيّر قواعد الوكيل منتصف الجلسة دون كسر التخزين المؤقت للمحادثة، "
    "ومن Zapier Agent Zaps Arabic الذي يُحوّل طلبك المتكرر في Claude أو Cursor إلى أتمتة تعمل بعد إغلاق الدردشة، "
    "إلى YandexGPT 4 Arabic الذي يفكّر خطوة بخطوة ويقرأ نحو ستين صفحة في طلب واحد عبر Yandex Cloud — "
    "أربع قصص ليلية في 8 ديسمبر 2026 لمن يريد دخلًا من الإنتاج الإبداعي والوكلاء الطويلة والأتمتة والذكاء الروسي المتاح عالميًا!"
)

HERO_SUB = (
    "منتصف الليل لصناع المحتوى والمطورين: Krea يبيع «فريقًا» لا «برومبتًا»، وGoogle تنهي خدعة إرسال التعليمات كرسالة مستخدم، "
    "وZapier يجعل الوكيل يبني Zap ككود ويشغّله على جدول، وYandex يفتح لأصحاب الأعمال العرب في أوروبا وآسيا الوسطى بوابة "
    "تكامل عربية فوق API سحابي قوي. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — نثر عربي جذاب وأفكار ربح قابلة للتنفيذ فورًا."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Krea Bots Arabic: اذكر البوت في الدردشة — وفريقك الإبداعي يُنجز الصورة والفيديو والصوت!",
        "lead": (
            "«أريد مدير فنّي وفيديو وصوتًا — لكن الميزانية لشخص واحد فقط». في 3 ديسمبر 2026، أطلقت <strong>Krea</strong> "
            "<strong>Krea Bots Arabic</strong> لخطط Max وBusiness وEnterprise: كل بوت وكيل بمهمة واحدة وتعليمات خاصة وذاكرة؛ "
            "تذكره بـ @ في المحادثة مع موجز بالعربية فيخطّط الخطوات ويختار نماذج Krea ليُنتج صورًا وفيديو وحركة وصوتًا "
            "وثلاثي الأبعاد. يبدأ كل مساحة عمل بستة بوتات جاهزة (مدير فنّي، موشن جرافيك، تصميم جرافيكي، توليد صورة وفيديو، "
            "صوت، تسويق أداء) وبوت رئيسي يُنسّق بينهم. البوتات تتصل بـ Slack وNotion وFigma وGoogle Drive، ويمكن تحديد سقف "
            "حوسبة لكل مشروع. غير متاح على الخطط الأدنى — لكن هذا بالضبط ما يدفع الوكالات العربية لترقية العميل إلى خطة أعلى "
            "مقابل خدمة «فريق إنتاج بالبوتات» جاهزة للعلامات المحلية والخليجية."
        ),
        "why": (
            "لماذا يهمّك: الإعلانات العربية تحتاج سرعة تسليم؛ تقسيم الأدوار يقلّل إعادة العمل؛ الذاكرة تُبقي هوية العلامة؛ "
            "ربط Slack وNotion يُسرّع موافقة العميل؛ خطط Enterprise تفتح عقودًا سنوية لاستوديوهات الرياض ودبي ومصر."
        ),
        "caps": (
            "القدرات الأساسية: @mention للبوتات؛ ذاكرة وتعليمات؛ صورة/فيديو/صوت/3D؛ تكامل Slack وNotion وFigma وDrive؛ "
            "سقف حوسبة؛ ستة بوتات جاهزة + منسّق؛ Max وBusiness وEnterprise."
        ),
        "creators": (
            "للمبدعين العرب: استوديو «حزمة بوتات لعلامتك» — تعريف هوية بصرية + ضبط ستة بوتات + ورشة فريق إنتاج "
            "بـ950–7600 دولار للعميل + 240–960 دولار/شهر لتحديث التعليمات يخدم وكالات تسويق ومطاعم سلاسل وشركات عقار فاخر."
        ),
        "money_title": "💡 كيف تربح من Krea Bots Arabic؟",
        "money": [
            "<strong>ورشة هوية + إعداد 6 بوتات + 10 قوالب إعلان:</strong> 5–12 يومًا — 950–7600 دولار/عميل.",
            "<strong>صيانة تعليمات ومراجعة مخرجات أسبوعية:</strong> — 240–960 دولار/عميل/شهر.",
            "<strong>حزمة «سبوت إعلاني 15 ثانية» جاهزة للبوتات:</strong> — 72–288 دولار/حزمة.",
            "<strong>دورات «مدير إنتاج بلا تايم لاين تقليدي»:</strong> — 45–180 دولار/مقعد.",
        ],
        "tags": ["Krea", "Bots", "Creative", "Video", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Gemini system_input Arabic: غيّر قواعد الوكيل في منتصف المهمة — والتخزين المؤقت يبقى حيًا!",
        "lead": (
            "«الوكيل كان مسموحًا له بقراءة فقط — ثم طلب العميل الموافقة على إرسال عرض». في 3 ديسمبر 2026، أضافت "
            "<strong>Google</strong> في معاينة عامة عبر <strong>Gemini Interactions API</strong> خطوة "
            "<strong>Gemini system_input Arabic</strong>: ترسل في أي دور درامي خطوة system_input تُعادل تعليمات النظام "
            "العليا وتتفوق على رسائل المستخدم عند التعارض، بينما تبقى الأدوار السابقة مُخزَّنة مؤقتًا فلا تدفع مرة أخرى "
            "إعادة معالجة كامل التاريخ. يمكن أيضًا إضافة أو إزالة أدوات دالة عبر added_tools وremoved_tools دون إعادة بناء "
            "الجلسة. Google تنصح بمراجعة كل استدعاء أداة في الخلفية وعدم وضع محتوى غير موثوق داخل system_input — فهي "
            "للتوجيه لا للأمان. للمطورين العرب الذين يبنون وكلاء دعم ومبيعات طويلة: نهاية لإرسال «من فضلك لا ترسل بريدًا» "
            "كأنه طلب عميل ضعيف."
        ),
        "why": (
            "لماذا يهمّك: التخزين المؤقت يُقلّل الفاتورة على الجلسات الطويلة؛ تغيير الصلاحيات يخدم سير عمل الموافقات؛ "
            "واجهة واحدة عبر Gemini 4؛ لا رسوم إضافية معلنة على الخطوة؛ قريبًا على منصة Gemini Enterprise للوكلاء."
        ),
        "caps": (
            "القدرات الأساسية: system_input في أي دور؛ أولوية فوق رسالة المستخدم؛ added_tools وremoved_tools؛ "
            "دوال فقط (ليس MCP بعيدًا في هذه الخطوة)؛ يحافظ على cache؛ Gemini 4 عبر v1beta."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل بصلاحيات متدرجة» — تصميم مراحل موافقة + تطبيق system_input + اختبار تكلفة cache "
            "بـ880–7040 دولار للمنتج الأول + 220–880 دولار/شهر لضبط القواعد يخدم بنوك رقمية ومتاجر إلكترونية وسوق توصيل."
        ),
        "money_title": "💡 كيف تربح من Gemini system_input Arabic؟",
        "money": [
            "<strong>تصميم مراحل صلاحيات + تنفيذ system_input + تقرير توفير cache:</strong> 4–10 أيام — 880–7040 دولار/عميل.",
            "<strong>مراجعة قواعد أسبوعية بعد تغيّر السياسات:</strong> — 220–880 دولار/عميل/شهر.",
            "<strong>حزمة 8 قوالب system_input (مبيعات، دعم، امتثال):</strong> — 68–272 دولار/حزمة.",
            "<strong>معسكر «وكلاء طويلة بلا إعادة معالجة مكلفة»:</strong> — 52–208 دولار/مقعد.",
        ],
        "tags": ["Google", "Gemini", "Agents", "Cache", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Zapier Agent Zaps Arabic: الوكيل يبني الأتمتة — وتستمر بعد أن تُغلق الدردشة!",
        "lead": (
            "«قلت لـ Claude نفس الطلب ثلاث مرات هذا الأسبوع — لماذا لا يعمل وحده؟». في 1 ديسمبر 2026، فتحت "
            "<strong>Zapier</strong> نسخة تجريبية عامة من <strong>Zapier Agent Zaps Arabic</strong>: تربط "
            "<strong>Zapier MCP</strong> بوكيلك في Claude أو ChatGPT أو Cursor، وعندما يتكرر الطلب يقترح الوكيل Zapًا "
            "ويُنشئه ككود وينشره على Zapier ليعمل على مُشغّل أو جدول زمني بعد انتهاء المحادثة. Zapier تقول إن الذكاء يعمل "
            "فقط في الخطوات التي تحتاج حكمًا، والباقي كود ثابت؛ ويمكن للـ Zap إصلاح نفسه عند العطل مع سؤالك أولًا على "
            "التغييرات عالية المخاطر. الحسابات المجانية والمدفوعة مدعومة؛ استدعاءات MCP مجانية حتى 5 يناير 2027 ثم "
            "تستهلك مهمة Zapier واحدة لكل استدعاء. للمستقلين العرب وشركات الخدمات: حوّل استشاراتك الأسبوعية إلى أتمتة "
            "مُدارة تُفوتر عليها شهريًا."
        ),
        "why": (
            "لماذا يهمّك: الإيراد المتكرر أهم من ساعة استشارة؛ الوكيل يبني ما كان يستغرق أيامًا يدويًا؛ "
            "Zapier يبقى بيئة تشغيل موثوقة؛ فترة MCP المجانية تسمح بـPoC سريع؛ مناسب لوكالات تسويق ومحاسبة ومكاتب عقار."
        ),
        "caps": (
            "القدرات الأساسية: Zapier MCP؛ اقتراح وبناء Zap؛ تشغيل بعد إغلاق الدردشة؛ إصلاح ذاتي بموافقة؛ "
            "متوافق مع Zaps الحالية؛ beta عام؛ Claude وChatGPT وCursor."
        ),
        "creators": (
            "للمبدعين العرب: عرض «أول 5 Zaps من وكيلك» — ورشة جمع متطلبات + ربط MCP + نشر وجدولة + دليل تشغيل "
            "بـ620–4960 دولار للشركة + 155–620 دولار/شهر لمراقبة الأعطال يخدم متاجر Shopify وعيادات وشركات شحن."
        ),
        "money_title": "💡 كيف تربح من Zapier Agent Zaps Arabic؟",
        "money": [
            "<strong>ورشة + 5 Zaps من وكيل + تدريب فريق:</strong> 3–8 أيام — 620–4960 دولار/عميل.",
            "<strong>مراقبة أعطال وتحسين شهري:</strong> — 155–620 دولار/عميل/شهر.",
            "<strong>كتالوج 12 Zap جاهزًا (فواتير، leads، تذكير):</strong> — 62–248 دولار/قطاع.",
            "<strong>دورات «من دردشة إلى دخل آلي»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Zapier", "MCP", "Automation", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "YandexGPT 4 Arabic: يفكّر خطوة بخطوة — ويقرأ ستين صفحة في طلب واحد!",
        "lead": (
            "«لدينا آلاف رسائل العملاء — والنموذج السابق ينسى منتصف الشكوى». في 7 ديسمبر 2026، أطلقت "
            "<strong>Yandex</strong> جيل <strong>YandexGPT 4 Arabic</strong> عبر <strong>Yandex Cloud API</strong>: "
            "طراز Pro للمهام المعقّدة وطراز Lite للسرعة؛ يدعمان التفكير المتسلسل قبل الإجابة الصعبة، ويعالجان "
            "نصًا أطول بأربع مرات من الجيل السابق — نحو ستين صفحة في طلب واحد — مع انخفاض أخطاء الاختلاق في سيناريوهات "
            "RAG من 4% إلى 2.1% بحسب أرقام Yandex. Pro يتفوق على الجيل الثالث في 70% من الحالات ويقترب من GPT-4o "
            "في أسئلة مفتوحة؛ Lite يضاهي أقوى نموذج Yandex سابقًا مع ضعف السرعة تقريبًا. بعض الوظائف ما زالت تجريبية؛ "
            "يمكن تجربة الدردشة على منصة Yandex Cloud. للشركات العربية في تركيا وأوروبا الشرقية والخليج التي تخدم "
            "عملاء ناطقين بالروسية أو تبحث عن بديل API: فرصة تكامل دعم ومبيعات وتحليل مستندات."
        ),
        "why": (
            "لماذا يهمّك: السياق الطويل يخدم مراكز الاتصال؛ التفكير يحسّن شكاوى العملاء؛ RAG أدق للوائح وعقود؛ "
            "Lite يوفر تكلفة للردود السريعة؛ API جاهز للتكامل دون انتظار تطبيقات المستهلك."
        ),
        "caps": (
            "القدرات الأساسية: Pro وLite؛ chain-of-thought؛ ~60 صفحة/طلب؛ RAG أقل اختلاقًا؛ Yandex Cloud API؛ "
            "دردشة تجريبية؛ قريبًا في Alice Pro."
        ),
        "creators": (
            "للمبدعين العرب: مكتب «دعم ثنائي اللغة» — ربط YandexGPT 4 بقاعدة معرفة عربية/روسية + قوالب رد + مراقبة جودة "
            "بـ780–6240 دولار إعدادًا + 195–780 دولار/شهر للتشغيل يخدم شركات سياحة وعقارات وخدمات لوجستية."
        ),
        "money_title": "💡 كيف تربح من YandexGPT 4 Arabic؟",
        "money": [
            "<strong>تكامل API + RAG + اختبار Pro مقابل Lite:</strong> 5–11 يومًا — 780–6240 دولار/عميل.",
            "<strong>مراجعة جودة ردود وتحديث قاعدة المعرفة:</strong> — 195–780 دولار/عميل/شهر.",
            "<strong>حزمة 20 قالب رد (شكوى، فاتورة، حجز):</strong> — 58–232 دولار/حزمة.",
            "<strong>ورش «مركز اتصال بسياق طويل»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Yandex", "YandexGPT", "RAG", "Enterprise", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Krea Bots Arabic، Gemini system_input Arabic، "
        "Zapier Agent Zaps Arabic، YandexGPT 4 Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 8 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 8 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 8 ديسمبر 2026 — 12 منتصف الليل (UTC)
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