#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 356-18-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 356
FILE_STEM = f"{EDITION_NUM}-18-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Raycast Agents Arabic · Google Proactive Gemini Agent Arabic · "
    "Perplexity for Engineering Arabic · Cohere North Code Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Raycast Agents Arabic الذي يُحوّل اشتراك Claude أو ChatGPT الذي تدفعه "
    "أصلًا إلى وكيل Mac سريع يعمل على الشاشة ومع فريقك، إلى Google Proactive "
    "Gemini Agent Arabic الذي يُرسل إحاطة صباحية ثم يُكمّل المهام في الخلفية "
    "عبر Gmail وCalendar وPay، ومن Perplexity for Engineering Arabic مع "
    "Teammates التي تُكمل الكود بعد إغلاق الحاسوب وConnected Devices على "
    "GPU بعيد، إلى Cohere North Code Arabic منصة برمجة سيادية للمؤسسات "
    "بمراجعات أمن على كل طلب دمج — أربع قصص صباحية في 18 ديسمبر 2026 لمن "
    "يريد أدوات عالمية ودخلًا يُضيء بداية اليوم!"
)

HERO_SUB = (
    "صباح المطورين وصنّاع القرار: اليوم الذكاء ليس تطبيقًا واحدًا — بل سطح "
    "مكتب، ووكيل استباقي، ومختبر هندسي متعدد الأجهزة، ومنصة مؤسسية بضوابط "
    "MCP. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل "
    "الإعلان التقني إلى عرض خدمة قبل انتهاء القهوة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Raycast Agents Arabic: تطبيق Mac مجاني لوكيل البرمجة — اشتراكك "
            "الحالي يكفي، وworktree وفريق ومشاركة من أول يوم!"
        ),
        "lead": (
            "«أردتُ وكيلًا على سطح المكتب دون اشتراك جديد». في 17 ديسمبر 2026، "
            "أطلقت <strong>Raycast</strong> <strong>Raycast Agents Arabic</strong>: "
            "تطبيق <strong>macOS</strong> جديد للبرمجة وإنجاز العمل بالذكاء الاصطناعي "
            "منفردًا أو مع الفريق — <strong>مجاني</strong> مع اشتراك "
            "<strong>Claude</strong> أو <strong>ChatGPT</strong> الذي تملكه بالفعل. "
            "لا أوضاع معقدة: أعطِ مهمة فيفهم الوكيل الباقي — يستخدم المتصفح، "
            "يرى الشاشة، ويُبدّل النماذج دون إعادة الإعداد. للبرمجة: يُشير إلى "
            "المستودع، يُنشئ <strong>worktree</strong>، ينفّذ الميزة، ويعرض التغييرات "
            "للمراجعة. يمكنك نقل محادثات Raycast AI الحديثة والذاكرة، واستيراد "
            "مشاريع <strong>Claude Code</strong> أو <strong>Codex</strong>. "
            "<strong>المشاريع المشتركة</strong> (وصول مبكر) تجعل الخيوط مرئية "
            "للفريق — وحل مشكلة مرة يعرفها وكلاء الجميع."
        ),
        "why": (
            "لماذا يهمّك: يوفّر اشتراكًا موجودًا لفرق عربية على Mac؛ يُسرّع "
            "onboarding للوكلاء؛ يفتح تدريب «سطح المكتب الآمن»؛ مناسب لوكالات "
            "تصميم وتقنية؛ يكمّل Claude Code وCopilot دون منافسة مباشرة."
        ),
        "caps": (
            "القدرات الأساسية: مجاني + Claude/ChatGPT OAuth؛ computer use؛ "
            "worktrees؛ استيراد Claude Code/Codex؛ مشاريع فريق (EA)； Raycast "
            "Pro يبقى للـLauncher؛ 17 ديسمبر 2026؛ macOS؛ طلب وصول للفرق."
        ),
        "creators": (
            "للمبدعين العرب: باقة «Raycast Agents لفريق SaaS» — سياسات مشاركة، "
            "قوالب worktree، وتدريب — خلال 6–10 أيام بـ480–3840 دولار لشركة "
            "ناشئة خليجية تبني على Mac."
        ),
        "money_title": "💡 كيف تربح من Raycast Agents Arabic؟",
        "money": [
            "<strong>إعداد فريق + استيراد مشاريع + سياسات مشاركة آمنة:</strong> 6–10 أيام — 480–3840 دولار/عميل.",
            "<strong>دعم شهري: تحديثات Raycast وتدريب على worktrees:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل Mac بلا اشتراك إضافي» لروّاد التقنية:</strong> — 36–144 دولار/مقعد.",
            "<strong>قائمة مهام جاهزة (مراجعة PR، توثيق، refactor) بالعربية:</strong> — 42–168 دولار.",
        ],
        "tags": ["Raycast", "macOS", "Coding Agent", "Team", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Proactive Gemini Agent Arabic: وكيل استباقي مجاني — إحاطة "
            "صباحية، مهام خلفية، وGemini Live يُنجز والهاتف مقفل!"
        ),
        "lead": (
            "«نسيتُ الفاتورة والاجتماع مزدوج — والتطبيق لم يُنبّهني». في 17–18 "
            "ديسمبر 2026، أطلقت <strong>Google</strong> "
            "<strong>Google Proactive Gemini Agent Arabic</strong> في تبويب "
            "<strong>Agent</strong> بتطبيق Gemini: محادثة واحدة مستمرة تُوحّد "
            "الدردشة والتقويم والمهام الخلفية — <strong>مجاني</strong> على "
            "Android وiOS والويب وmacOS وWindows في الولايات المتحدة وكندا "
            "وأستراليا وكوريا الجنوبية. مع <strong>Personal Intelligence</strong> "
            "يرسل إحاطة صباحية مخصّصة من <strong>Gmail</strong> و"
            "<strong>Google Calendar</strong> بأولويات وتعارضات، ثم يصمت حتى "
            "سبب حقيقي — فاتورة غير مدفوعة أو حجز مزدوج. في "
            "<strong>Gemini Live</strong> (Gemini 4 Live) تُوجّه بالكاميرا أو "
            "مشاركة الشاشة وتُقفل الهاتف؛ الوكيل يُكمل في الخلفية ويُرسل "
            "إشعارًا عند جاهزية المستند أو الجدول أو البريد. تكامل مع "
            "<strong>Google Pay</strong> لمهام مالية مأذون بها."
        ),
        "why": (
            "لماذا يهمّك: يُمهّد خدمات «مدير تنفيذي رقمي» للمحترفين العرب "
            "المقيمين في أسواق الإطلاق؛ يُدرّب على حدود الخصوصية والموافقة؛ "
            "يفتح محتوى تعليمي عن المهام الاستباقية؛ فرصة استشارات تفعيل "
            "للشركات متعددة الجنسيات."
        ),
        "caps": (
            "القدرات الأساسية: Agent tab؛ مهام خلفية؛ إحاطة صباحية؛ Gmail/Calendar/"
            "Pay؛ Gemini 4 Live؛ خمس منصات؛ أربع أسواق إطلاق؛ مجاني؛ 17–18 "
            "ديسمبر 2026؛ إشعارات عند الاكتمال."
        ),
        "creators": (
            "للمبدعين العرب: دليل «تفعيل آمن للوكيل الاستباقي» — سيناريوهات "
            "فواتير واجتماعات وتنبيهات — خلال 4–7 أيام بـ320–2560 دولار "
            "لمحترف مستقل أو عيادة تستخدم Google Workspace."
        ),
        "money_title": "💡 كيف تربح من Google Proactive Gemini Agent Arabic؟",
        "money": [
            "<strong>Playbook تفعيل + تدريب فريق على المهام الاستباقية:</strong> 4–7 أيام — 320–2560 دولار/عميل.",
            "<strong>مراجعة شهرية: أذونات Gmail/Calendar وحدود Pay:</strong> — 80–320 دولار/عميل/شهر.",
            "<strong>ورشة «من ردّ فعل إلى استباقية» لمديري الوقت:</strong> — 32–128 دولار/مقعد.",
            "<strong>قوالب إحاطة صباحية ومهام خلفية بالعربية:</strong> — 38–152 دولار.",
        ],
        "tags": ["Google", "Gemini", "Proactive Agent", "Productivity", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Perplexity for Engineering Arabic: وكيل برمجة يُبدّل النماذج دون فقدان "
            "السياق — Teammates تُكمل بعد إغلاق الحاسوب!"
        ),
        "lead": (
            "«أغلقتُ الحاسوب — ومشروع الـrefactor توقّف». في 17 ديسمبر 2026، "
            "أطلقت <strong>Perplexity</strong> <strong>Perplexity for Engineering "
            "Arabic</strong> لوكلاء البرمجة على خطط <strong>Pro</strong> و"
            "<strong>Max</strong>: مساحة عمل تُنسّق نماذج الحافة من مزوّد واحد "
            "في تطبيق Mac أو <strong>Perplexity CLI</strong>، مع "
            "<strong>Code Mode</strong> كحزمة موحّدة للأدوات والملفات والسياق — "
            "تُبدّل النموذج دون إعادة بناء الجلسة. <strong>Connected Devices</strong> "
            "يشغّل المهام على حاسوب محمول أو محطة عمل أو خادم Linux/GPU بعيد. "
            "<strong>Perplexity Teammates</strong> وكلاء دائمون في الشريط الجانبي: "
            "تُسلّمهم مهامًا طويلة فيقررون المتابعة ذاتيًا، ويُبلّغون التقدّم، "
            "ولا يتخذون إجراءات جوهرية بلا موافقة — وتستمر الجلسة بعد إغلاق "
            "الجهاز. التسليم عبر Perplexity أو <strong>Slack</strong>."
        ),
        "why": (
            "لماذا يهمّك: يناسب فرق عربية موزّعة بأجهزة متعددة؛ يُقلّل تكلفة "
            "نماذج خاطئة على المهام الطويلة؛ Teammates تفتح عقود مراقبة؛ يكمّل "
            "Cursor وClaude Code؛ قصة «وكيل ليلي على GPU» تبيع للشركات الناشئة."
        ),
        "caps": (
            "القدرات الأساسية: Code Mode harness؛ تبديل نماذج؛ CLI وMac؛ Connected "
            "Devices؛ Teammates دائمة؛ Slack؛ موافقة على إجراءات؛ Pro/Max؛ 17 "
            "ديسمبر 2026؛ سياق مستقل عن النموذج."
        ),
        "creators": (
            "للمبدعين العرب: نشر «Teammate للامتثال» — فحص تبعيات، تقارير أسبوعية، "
            "وتنبيهات Slack — خلال 8–12 يومًا بـ640–5120 دولار لبنك تقني أو "
            "منصّة fintech."
        ),
        "money_title": "💡 كيف تربح من Perplexity for Engineering Arabic؟",
        "money": [
            "<strong>تصميم Teammate + ربط Slack + جهاز GPU بعيد:</strong> 8–12 يومًا — 640–5120 دولار/عميل.",
            "<strong>مراقبة شهرية: مهام طويلة، تدوير أسرار، واختبار نماذج:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل يعمل وأنت نائم» للمهندسين:</strong> — 40–160 دولار/مقعد.",
            "<strong>قوالب Code Mode لثلاثة stacks (Node، Python، Go):</strong> — 50–200 دولار/حزمة.",
        ],
        "tags": ["Perplexity", "Teammates", "Code Mode", "Remote GPU", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Cohere North Code Arabic: منصة برمجة سيادية للمؤسسات — وكلاء بناء "
            "ومراجعة أمن على كل PR تحت حوكمة MCP واحدة!"
        ),
        "lead": (
            "«اشترينا عشر أدوات AI — وليس لدينا سياسة واحدة». في 17 ديسمبر 2026، "
            "أطلقت <strong>Cohere</strong> <strong>Cohere North Code Arabic</strong>: "
            "منصة برمجة <strong>سيادية</strong> للمؤسسات تجمع وكلاء البناء، "
            "و<strong>مراجعة أمن اختيارية</strong> على كل طلب دمج، وحوكمة "
            "مركزية في منتج واحد. تُفرض السياسات على كل حاسوب وsandbox سحابي: "
            "أي نماذج وأوامر وأدوات و<strong>خوادم MCP</strong> يستخدمها كل فريق. "
            "النشر على بنية Cohere مخصّصة للمؤسسة، ومع بداية 2027 خيار "
            "on-premises. داخل Cohere أصبح الاستخدام أكثر من ثلاثة أضعاف الأداة "
            "السابقة خلال أسابيع من التجريب — مدعومًا بنموذج أمني مخصّص من Cohere "
            "لصيد الثغرات."
        ),
        "why": (
            "لماذا يهمّك: يلائم قطاعات خليجية تطلب سيادة بيانات؛ يُبسّط عقود "
            "مؤسسة واحدة بدل أدوات متفرقة؛ مراجعة PR تبيع لفرق الأمن؛ يكمّل "
            "North وCommand؛ فرصة شريك تنفيذ في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: حوكمة مركزية؛ MCP policies؛ أمان PR؛ بنية مخصّصة؛ "
            "on-prem 2027؛ نموذج أمني Cohere؛ pilots مؤسسية؛ 17 ديسمبر 2026؛ "
            "دورة حياة برمجية كاملة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «North Code للبنك» — سياسات MCP، تدريب مطورين، "
            "وتكامل SSO — خلال 14–21 يومًا بـ1120–8960 دولار لمؤسسة مالية "
            "أو اتصالات خليجية."
        ),
        "money_title": "💡 كيف تربح من Cohere North Code Arabic؟",
        "money": [
            "<strong>نشر North Code مؤسسي + سياسات MCP + مراجعة أمن PR:</strong> 14–21 يومًا — 1120–8960 دولار/عميل.",
            "<strong>امتثال شهري: تدقيق سياسات وتحديثات النماذج:</strong> — 280–1120 دولار/عميل/شهر.",
            "<strong>ورشة «برمجة سيادية بلا تنازلات» لفرق CISO:</strong> — 48–192 دولار/مقعد.",
            "<strong>قائمة تحقق عربية لصلاحيات أوامر الوكلاء:</strong> — 52–208 دولار.",
        ],
        "tags": ["Cohere", "North Code", "Enterprise", "MCP Governance", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 18 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 18 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 18 ديسمبر 2026 — 08 صباحاً (UTC)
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