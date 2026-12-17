#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 354-17-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 354
FILE_STEM = f"{EDITION_NUM}-17-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Port vMCP Arabic · StackOne MCP Events Arabic · "
    "LiveKit MCP Arabic · Copilot Studio MCP Apps Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Port vMCP Arabic الذي يُقصّر قائمة أدوات الوكيل ويُثبّت الحدود "
    "على test وstaging قبل أن تلمس الإنتاج، إلى StackOne MCP Events Arabic "
    "الذي يُيقظ الوكيل حين يتغيّر سجل في Salesforce أو NetSuite دون انتظار "
    "سؤالك، ومن LiveKit MCP Arabic مع CLI 3.0 ليُنشئ مشروعًا ويُجري خمسين "
    "محاكاة مكالمة ويُنشر وكيلًا صوتيًا من جلسة واحدة في المحرر، إلى "
    "Copilot Studio MCP Apps Arabic التي تُدخل واجهات تفاعلية من تطبيقات "
    "الأعمال داخل محادثة Microsoft Copilot — أربع قصص مسائية في 17 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء مهندسي المنصّات ووكلاء الصوت وفرق المبيعات: اليوم الذكاء لا يكتفي "
    "باستدعاء أداة — بل يملك بوابة أضيق، واشتراكًا على الأحداث، وحلقة تحسين "
    "للمكالمات، وواجهة داخل المحادثة. أربع أخبار عالمية بأسلوب عربي جذّاب، "
    "مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل العشاء."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Port vMCP Arabic: نقطة MCP افتراضية لكل خط مصنع — أدوات مُعاد تسميتها "
            "ووسائط مقفلة قبل أن يخطئ الوكيل في الإنتاج!"
        ),
        "lead": (
            "«أعطينا الوكيل خمسين أداة — فاختار الخاطئة وأحرق نصف الميزانية». في 17 "
            "ديسمبر 2026، أعلنت <strong>Port</strong> عن "
            "<strong>Port vMCP Arabic</strong>: <strong>خادم MCP افتراضي (vMCP)</strong> "
            "يُنشئ نقطة نهاية تعرض فقط الأدوات والمهارات والبيانات التي يحتاجها "
            "الوكيل لمهمة واحدة. يمكنك إعادة تسمية الأدوات بمصطلحات فريقك، إخفاء "
            "الوسائط غير الضرورية، تثبيت قيمة (مثل مساحة Jira محددة)، أو تقييد "
            "القيم المسموحة — إن أرسل الوكيل production للنشر، تُرجع الأداة خطأ "
            "ولا يُنفَّذ شيء. كل خط مصنع في Port يحصل تلقائيًا على vMCP؛ الفرق "
            "تبني نسخها وتُعيد استخدامها. الأمان يضيق الصلاحيات فقط: كل أداة "
            "تعمل بصلاحيات المستخدم المتصل، وvMCP كيان في الكتالوج يخضع لملكية "
            "الفريق مثل أي blueprint آخر."
        ),
        "why": (
            "لماذا يهمّك: يقلّل هدر التوكنات ويُحسّن دقة اختيار الأداة؛ يمنح الأمن "
            "حدودًا قابلة للتدقيق؛ مثالي لفِرق DevOps ومنصّات في الخليج؛ يكمّل من "
            "يبيع حوكمة وكلاء على Port أو IDP؛ قصة «وكيل on-call بصلاحيات ضيقة» "
            "تبيع بسرعة."
        ),
        "caps": (
            "القدرات الأساسية: vMCP افتراضي؛ passthrough بأنماط list_.*؛ أدوات "
            "افتراضية مُعاد تسميتها؛ وسائط مخفية ومقفلة؛ OAuth للاتصال؛ "
            "تعليمات عند الاتصال؛ إنفاذ على كل استدعاء؛ 17 ديسمبر 2026؛ "
            "تكامل IDE وPort AI."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «vMCP لفريق on-call» — قراءة حوادث، PagerDuty، "
            "ونشر مقيّد بـtest/staging — خلال 9–14 يومًا بـ720–5760 دولار لشركة "
            "تجارة إلكترونية أو SaaS."
        ),
        "money_title": "💡 كيف تربح من Port vMCP Arabic؟",
        "money": [
            "<strong>تصميم vMCP لثلاثة أدوار (on-call، إصدار، امتثال):</strong> 9–14 يومًا — 720–5760 دولار/عميل.",
            "<strong>مراجعة شهرية: أدوات افتراضية وسياسات نشر:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>ورشة «اقلل الأدوات، زِد الدقة» لفرق المنصّة:</strong> — 40–160 دولار/مقعد.",
            "<strong>قوالب vMCP جاهزة لـKubernetes وGitHub وJira:</strong> — 55–220 دولار/حزمة.",
        ],
        "tags": ["Port", "vMCP", "Governance", "DevOps", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "StackOne MCP Events Arabic: الوكيل يستيقظ عند تغيّر السجل — أحداث "
            "أصلية ورمزية عبر events/list وevents/subscribe!"
        ),
        "lead": (
            "«العميل غيّر الفرصة في CRM — والوكيل نام حتى سألته أنت». في ديسمبر "
            "2026، أطلقت <strong>StackOne</strong> "
            "<strong>StackOne MCP Events Arabic</strong>: تنفيذ لامتداد "
            "<strong>MCP Events</strong> الرسمي بحيث يشترك الوكلاء المتصلون "
            "بخادم StackOne MCP في أحداث الحسابات المُصرَّح بها ويبدؤون العمل "
            "عند تغيّر سجل. <strong>أحداث أصلية</strong> من webhooks المزوّد "
            "(مثل تحديث فرصة Salesforce)، و<strong>أحداث رمزية</strong> يولّدها "
            "Data Sync للتطبيقات بلا webhooks (NetSuite وغيرها) أو لتغييرات "
            "لا يُبلّغ عنها المصدر (مكالمة Gong جديدة، معاملة بنك Xero). "
            "الاكتشاف عبر <code>events/list</code> ومخططات الحمولة، والاشتراك "
            "عبر <code>events/subscribe</code> مع callback موقّع بـStandard "
            "Webhooks؛ كل حدث يذكر نوع السجل والمعرّف فقط — القراءة بأداة "
            "بالصلاحيات المعتادة. يعمل مع LobeHub وChatGPT Work وOpenClaw "
            "وHermes Agent."
        ),
        "why": (
            "لماذا يهمّك: يُنهي الاستطلاع اليدوي والجدولة العمياء؛ أكثر من 25000 "
            "حدث جاهز عبر المنصّة؛ مناسب لوكلاء مبيعات وعمليات عربية على أنظمة "
            "متعددة؛ فرصة تدريب على «وكيل يتفاعل مع CRM»؛ يكمّل تكاملات StackOne "
            "الحالية."
        ),
        "caps": (
            "القدرات الأساسية: MCP Events webhook mode؛ events/list وsubscribe؛ "
            "تسليم موقّع؛ إعادة محاولة؛ تحقق صلاحيات عند كل تسليم؛ إلغاء عند "
            "إلغاء المنح؛ أحداث أصلية ورمزية؛ لوحة Agent Subscriptions؛ ديسمبر "
            "2026؛ معرّفات فقط في الحدث."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل فرص مبيعات» — اشتراك على تحديث "
            "Opportunity، قراءة السجل، ومسودة متابعة — خلال 8–12 يومًا "
            "بـ640–5120 دولار لوكالة B2B أو شركة SaaS."
        ),
        "money_title": "💡 كيف تربح من StackOne MCP Events Arabic؟",
        "money": [
            "<strong>تفعيل MCP Events + وكيل يتفاعل مع CRM/ERP:</strong> 8–12 يومًا — 640–5120 دولار/عميل.",
            "<strong>مراقبة شهرية: اشتراكات، تسليم، وتدوير أسرار:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «من استدعاء الأداة إلى الاشتراك بالحدث»:</strong> — 42–168 دولار/مقعد.",
            "<strong>كتالوج حالات عربي (مبيعات، دعم، موارد بشرية):</strong> — 50–200 دولار.",
        ],
        "tags": ["StackOne", "MCP Events", "CRM", "Webhooks", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "LiveKit MCP Arabic: CLI 3.0 وخادم MCP — مشروع، رقم هاتف، خمسون "
            "محاكاة، ونشر وكيل صوتي دون العودة للوحة التحكم!"
        ),
        "lead": (
            "«بنيت وكيل الصوت في المحرر — ثم عادت لإعداد Twilio من المتصفح». في 10 "
            "ديسمبر 2026، أطلقت <strong>LiveKit</strong> "
            "<strong>LiveKit MCP Arabic</strong> مع <strong>LiveKit CLI 3.0</strong>: "
            "يغطيان معظم ما كان يحدث في لوحة التحكم حتى يبقى وكيل البرمجة في "
            "جلسة واحدة — إنشاء مشروع، ربط رقم هاتف، تشغيل خمسين محاكاة، نشر "
            "الوكيل، ومراجعة مكالمات الليلة السابقة. الوكيل يجمع بيانات "
            "<strong>LiveKit Agent Observability</strong> (نصوص، سجلات، نتائج "
            "تقييم) مع سياق المستودع والمنصّات المربوطة؛ إن استخدمت إطار LiveKit "
            "Agents يكتب أيضًا الكود الذي توصي به. حلقة تحسين مجدولة: تحليل "
            "المكالمات، تحسين الوكيل، اختبار بالمحاكاة، وفتح pull request يوميًا "
            "أو أسبوعيًا — قصة قوية لمراكز الاتصال والتجارة الإلكترونية العربية."
        ),
        "why": (
            "لماذا يهمّك: يختصر وقت go-to-market للصوت؛ يُحوّل آلاف المكالمات إلى "
            "رؤى؛ مناسب لوكلاء دعم وتوصيل؛ يفتح عقود تحسين مستمر؛ يكمّل من "
            "يبيع contact center ذكي في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: LiveKit MCP server؛ CLI 3.0؛ محاكاة مكالمات؛ نشر "
            "وكيل؛ أرقام هاتف؛ تحليل transcripts؛ حلقة تحسين مجدولة؛ إطار Agents؛ "
            "10 ديسمبر 2026؛ التسجيل والفوترة في اللوحة فقط."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل طلبات عربي» — أداة حالة طلب، محاكاة، "
            "ونشر — خلال 10–15 يومًا بـ800–6400 دولار لمطعم سلسلة أو متجر "
            "إلكتروني."
        ),
        "money_title": "💡 كيف تربح من LiveKit MCP Arabic؟",
        "money": [
            "<strong>بناء ونشر وكيل صوتي + 50 محاكاة قبول:</strong> 10–15 يومًا — 800–6400 دولار/عميل.",
            "<strong>حلقة تحسين أسبوعية (تحليل، PR، إعادة نشر):</strong> — 250–1000 دولار/عميل/شهر.",
            "<strong>ورشة «الصوت من المحرر» لفرق المنتج:</strong> — 44–176 دولار/مقعد.",
            "<strong>قائمة تحقق لهجات عربية وامتثال تسجيل المكالمات:</strong> — 60–240 دولار.",
        ],
        "tags": ["LiveKit", "Voice AI", "MCP", "CLI", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Copilot Studio MCP Apps Arabic: واجهات تفاعلية داخل المحادثة — "
            "مخططات ومعلومات مشروع دون مغادرة Microsoft Copilot!"
        ),
        "lead": (
            "«الوكيل وصف حالة المشروع نصًا — وأنت أردت الرسم البياني الحي». في 9 "
            "ديسمبر 2026، أعلنت <strong>Microsoft</strong> دعم معاينة "
            "<strong>MCP apps</strong> في <strong>Microsoft Copilot Studio</strong> "
            "عبر <strong>Copilot Studio MCP Apps Arabic</strong>: وكلاء Copilot "
            "Studio يعرضون الآن واجهات تفاعلية من خوادم MCP المتصلة مباشرة داخل "
            "محادثات <strong>Microsoft Copilot</strong>. مدير مشروع يراجع المبادرة "
            "مع الوكيل يستكشف المعالم، يتفاعل مع التصورات، ويحلّل مناطق الخطر في "
            "نفس المحادثة — التطبيق يسترجع المعلومات، يستدعي الأدوات، ويشارك "
            "السياق مع الوكيل للخطوة التالية. المحتوى يعمل في بيئة "
            "<strong>sandbox</strong>، والوصول للأدوات يخضع لضوابط الاتصال "
            "والمصادقة؛ الصانعون يختبرون التجربة في Copilot Studio قبل النشر — "
            "فرصة لشركاء Microsoft العرب لبيع «عمليات داخل المحادثة»."
        ),
        "why": (
            "لماذا يهمّك: يقرّب القرار والإجراء؛ يستخدم معيار MCP المفتوح؛ يُقلّل "
            "التنقل بين التطبيقات؛ مناسب لمؤسسات تعتمد M365 بالفعل؛ يكمّل وكلاء "
            "REST وMCP النصية؛ يفتح ورش تصميم تجربة وكيل تفاعلية."
        ),
        "caps": (
            "القدرات الأساسية: MCP apps في Copilot Studio؛ معاينة؛ sandbox؛ اختبار "
            "قبل النشر؛ تكامل أدوات وسياق؛ Copilot للمستخدم النهائي؛ 9 ديسمبر "
            "2026؛ حوكمة اتصال ومفاتيح؛ تجربة أعمال تفاعلية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «لوحة مشروع داخل Copilot» — ربط MCP app، "
            "سيناريو قبول، ونشر لقسم واحد — خلال 11–17 يومًا بـ880–7040 دولار "
            "لشركة خدمات أو مقاولات."
        ),
        "money_title": "💡 كيف تربح من Copilot Studio MCP Apps Arabic؟",
        "money": [
            "<strong>تصميم MCP app + وكيل Copilot Studio لسيناريو أعمال:</strong> 11–17 يومًا — 880–7040 دولار/عميل.",
            "<strong>صيانة شهرية: إصدارات، اختبارات تفاعلية، وامتثال:</strong> — 220–880 دولار/عميل/شهر.",
            "<strong>ورشة «واجهة داخل المحادثة» لصانعي الوكلاء:</strong> — 46–184 دولار/مقعد.",
            "<strong>نماذج MCP apps لثلاثة أنظمة (مشاريع، مبيعات، موارد بشرية):</strong> — 62–248 دولار.",
        ],
        "tags": ["Copilot Studio", "MCP Apps", "Microsoft", "UX", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 17 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 17 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 17 ديسمبر 2026 — 04 مساءً (UTC)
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