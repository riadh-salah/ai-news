#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 388-29-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 388
FILE_STEM = f"{EDITION_NUM}-29-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "RetoolOS Arabic · Wrike Workmates Arabic · "
    "Snowflake Cortex AI Gateway Arabic · Esri ArcGIS MCP Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من RetoolOS Arabic حيث يحصل كل موظف على وكيل شخصي في Slack يُنجز المهام "
    "بعد انتهاء المحادثة ويعمل داخل سحابتكم تحت قواعد تقنية المعلومات، إلى Wrike "
    "Workmates Arabic الزملاء الوكيليون بهوية مؤسسية حقيقية يُنسّقون العمل عبر "
    "نظم علاقات العملاء وأنظمة التخطيط ومساحات الفريق، ومن Snowflake Cortex AI "
    "Gateway Arabic بوابة MCP موحّدة تربط الأدوات مرة واحدة لتعمل في كل واجهات "
    "الذكاء الاصطناعي في Snowflake، إلى Esri ArcGIS MCP Arabic الذي يمنح الوكلاء "
    "ذكاءً مكانيًا وخرائط وتحليلًا مكانيًا على بياناتكم الرسمية — أربع قصص "
    "ليلية في 29 ديسمبر 2026 لمن يريد حوكمة وكلاء ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "ليلة قادة تقنية المعلومات ومديري العمليات والمستشارين: الوكيل لم يعد شاشة "
    "دردشة فردية بل زميل باسم ومقعد وصلاحيات، والمنصة لم تعد عشر اتصالات MCP "
    "مكررة بل كتالوج واحد مُحكَم، والخرائط لم تعد مرفقًا يدويًا بل خدمات يستدعيها "
    "الوكيل بلغة طبيعية. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي "
    "لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "RetoolOS Arabic: نظام تشغيل الذكاء الاصطناعي للمؤسسة — "
            "وكيل شخصي لكل موظف في Slack وسحابتكم وحوكمة تقنية المعلومات!"
        ),
        "lead": (
            "«وعدت في الاجتماع أن تبحث عن سبب تأخر الإعداد — ثم نسيت حتى تذكّرك "
            "رسالة Slack». في 15 ديسمبر 2026، أعلنت <strong>Retool</strong> عن "
            "نسخة تجريبية من <strong>RetoolOS Arabic</strong>: منصّة واحدة لبناء "
            "وتشغيل وحوكمة كل عمل الذكاء الاصطناعي في الشركة. كل موظف يحصل على "
            "<strong>وكيل شخصي</strong> يصل إليه من <strong>Slack</strong>، يقرأ "
            "ملاحظات الاجتماع والبيانات المرتبطة، ينفّذ الاستعلامات، ويُكمل العمل "
            "حتى بعد انتهاء المحادثة — ويحوّل التحليل إلى <strong>تطبيق Retool</strong> "
            "يفتحه الفريق. الـ<strong>harness</strong> يعمل في <strong>سحابتكم</strong>؛ "
            "تقنية المعلومات تربط قواعد البيانات ونظام علاقات العملاء والخدمات داخليًا "
            "مرة واحدة، وتفرض قواعد مثل حدود المبالغ المستردة قبل أن يصل الطلب "
            "لنظام الفوترة — خارج نموذج اللغة تمامًا. الذاكرة والمهارات ملفات "
            "بصلاحيات: الموظف يعدّل ذاكرة وكيله، والمالية تنشر تعريف الإيراد مرة "
            "واحدة للجميع. لوحات التكلفة تُظهر من أنشأ الأتمتة وكم تنفق شهريًا. "
            "للمستشارين العرب: بِع «منصة وكلاء موظفين» مُدارة على RetoolOS بدل "
            "عشر تجارب Shadow AI منفصلة."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد الوكلاء والتطبيقات على اتصالات واحدة؛ يُبقي "
            "البيانات والتنفيذ داخل سحابة العميل؛ يفرض سياسات مالية وتشغيلية "
            "قابلة للتدقيق؛ يقلّل تكلفة النماذج عبر توجيه المهام الروتينية؛ "
            "يبدأ بتجربة لعملاء Google Workspace مع دعم Microsoft 365 قريبًا."
        ),
        "caps": (
            "القدرات الأساسية: RetoolOS؛ وكيل شخصي؛ Slack؛ سحابة العميل؛ harness؛ "
            "سياسات موافقة؛ ذاكرة مشتركة؛ تكلفة الأتمتة؛ بناء تطبيقات؛ 15 ديسمبر "
            "2026؛ تجربة عامة؛ حوكمة مؤسسية؛ أتمتة داخلية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «ثلاثة وكلاء أقسام» (مبيعات، عمليات، مالية) "
            "مع سياسات عربية — خلال 12–18 يومًا بـ2800–11200 دولار لمجموعة "
            "تجارية أو مطار إقليمي."
        ),
        "money_title": "💡 كيف تربح من RetoolOS Arabic؟",
        "money": [
            "<strong>تنفيذ RetoolOS (اتصالات + وكلاء أقسام + سياسات):</strong> 12–18 يومًا — 2800–11200 دولار/مشروع.",
            "<strong>اشتراك شهري: مراقبة تكلفة النماذج وضبط المهارات:</strong> — 620–2480 دولار/شهر.",
            "<strong>حزمة 20 مهارة Retool جاهزة لقطاعات عربية:</strong> — 95–380 دولار.",
            "<strong>ورشة «وكيل Slack إنتاجي دون Shadow AI»:</strong> — 75–300 دولار/مقعد.",
        ],
        "tags": ["Retool", "RetoolOS", "Enterprise", "Slack", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Wrike Workmates Arabic: زملاء وكيليون بهوية مؤسسية — "
            "يُنسّقون العمل عبر الفرق ونظم علاقات العملاء والتخطيط!"
        ),
        "lead": (
            "«المشروع تعطّل لأن أحمد في Jira وسارة في نظام علاقات العملاء "
            "ولا أحد يملك الخيط كاملًا». في 16 ديسمبر 2026، أطلقت "
            "<strong>Wrike</strong> <strong>Wrike Workmates Arabic</strong>: "
            "وكلاء ليسوا مساعدًا فرديًا بل <strong>زملاء فريق</strong> باسم "
            "وملف و<strong>مقعد مؤسسي</strong> وصلاحيات محددة وسجل تدقيق باسمهم. "
            "يُعيَّن لهم عمل كأي زميل، يُذكَرون في التعليقات، وينشرون التحديثات "
            "علنًا. <strong>Workmates</strong> الجاهزة تغطي التصنيع "
            "(جاهزية الإنتاج بين نظام التخطيط وموارد المؤسسة)، والخدمات "
            "المهنية (من صفقة مغلقة إلى مشروع تسليم)، والتسويق (محتوى حملة "
            "بإرشادات العلامة)، ومكاتب إدارة المشاريع. البحث الداخلي لـWrike "
            "يُظهر أن نحو نصف مخرجات الذكاء الاصطناعي المعزولة غير قابلة "
            "للاستخدام الفوري — Workmates تسحب بيانات حية من Wrike والتطبيقات "
            "المتصلة. للوكالات العربية: بِع «Workmate مخصّص» لكل عميل مؤسسي "
            "كاشتراك تشغيل وليس مشروعًا لمرة واحدة."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل الذكاء الاصطناعي من أداة فردية إلى عضو فريق "
            "مسؤول؛ يدمج السياق عبر الأنظمة؛ يبقي المدير يتحكم بالصلاحيات "
            "والموافقات؛ يُناسب العمليات المعقّدة في المنطقة؛ إتاحة عبر "
            "Wrike Labs مع إطلاق عام مخطّط لأوائل 2027."
        ),
        "caps": (
            "القدرات الأساسية: Wrike Workmates؛ هوية وكيل؛ مقعد مؤسسي؛ صلاحيات؛ "
            "تدقيق؛ CRM؛ ERP؛ تصنيع؛ خدمات مهنية؛ تسويق؛ OAuth 2.0؛ "
            "16 ديسمبر 2026؛ عمل جماعي؛ تنسيق متعدد الأنظمة."
        ),
        "creators": (
            "للمبدعين العرب: Workmate «من عرض سعر إلى مشروع» لشركة استشارات "
            "خليجية — خلال 8–14 يومًا بـ1900–7600 دولار إعدادًا ثم 700–2800 "
            "دولار/شهر تشغيلًا."
        ),
        "money_title": "💡 كيف تربح من Wrike Workmates Arabic؟",
        "money": [
            "<strong>بناء Workmate مخصّص + ربط CRM/ERP:</strong> 8–14 يومًا — 1900–7600 دولار/عميل.",
            "<strong>اشتراك شهري: تشغيل Workmates وتحديث السيناريوهات:</strong> — 700–2800 دولار/شهر.",
            "<strong>مكتبة 10 سيناريو Workmate لقطاعات MENA:</strong> — 70–280 دولار.",
            "<strong>دورة «من مساعد فردي إلى زميل وكيلي»:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["Wrike", "Workmates", "Team AI", "Governance", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Snowflake Cortex AI Gateway Arabic: اتصل مرة واحدة — "
            "استخدم الأدوات في CoCo والوكلاء والأتمتة مع MCP مُحكَم!"
        ),
        "lead": (
            "«كل فريق بنى اتصال MCP خاصًا — والأمن لا يعرف أين البيانات تخرج». "
            "في 21 ديسمبر 2026، أعلنت <strong>Snowflake</strong> توفر "
            "<strong>Tools في Cortex AI Gateway</strong> بشكل عام ضمن "
            "<strong>Snowflake Cortex AI Gateway Arabic</strong>. خوادم "
            "<strong>MCP</strong> المُعرَّفة في البوابة تصبح تلقائيًا متاحة "
            "في <strong>CoCo Agent Mode</strong> داخل Snowsight، و<strong>CoCo "
            "Desktop</strong>، و<strong>Snowflake CoWork</strong>، و<strong>Cortex "
            "Agents</strong>، و<strong>Cortex Automations</strong> — دون إعادة "
            "ربط لكل واجهة. مهندس بيانات يفتح تذكرة Jira ودليل Confluence "
            "ويُحدّث Slack من Snowsight؛ وأتمتة أسبوعية تلخّص المشكلات وتفتح "
            "متابعات دون إشراف بشري مستمر. البوابة نقطة سياسة واحدة: "
            "<strong>RBAC</strong> لـSnowflake يحدّد ما يراه الوكيل — الأدوات "
            "غير المصرّح بها لا تظهر أصلًا. الاعتمادات تبقى في البوابة ولا "
            "تدخل سياق النموذج. للبنوك وشركات الاتصالات العربية على Snowflake: "
            "بِع «كتالوج أدوات ذكاء اصطناعي مؤسسي» كخدمة امتثال وتشغيل."
        ),
        "why": (
            "لماذا يهمّك: يُزيل تكرار إعداد MCP؛ يُوحّد الحوكمة عبر كل تجارب "
            "Snowflake؛ يحمي الاعتمادات من تسريبها للنموذج؛ يُمكّن أتمتة "
            "مجدولة بنفس القواعد؛ يجمع بيانات المستودع مع أدوات التعاون."
        ),
        "caps": (
            "القدرات الأساسية: Snowflake؛ Cortex AI Gateway؛ MCP؛ CoCo؛ "
            "Cortex Agents؛ Automations؛ RBAC؛ اعتمادات مركزية؛ Jira؛ "
            "Confluence؛ Slack؛ 21 ديسمبر 2026؛ متاح عامًا؛ مستودع بيانات؛ "
            "حوكمة أدوات."
        ),
        "creators": (
            "للمبدعين العرب: بوابة MCP لفرع بنكي (تذاكر + تقارير + قنوات "
            "داخلية) — خلال 10–16 يومًا بـ3200–12800 دولار لمؤسسة مالية "
            "على Snowflake."
        ),
        "money_title": "💡 كيف تربح من Snowflake Cortex AI Gateway Arabic؟",
        "money": [
            "<strong>تصميم كتالوج MCP + أدوار Snowflake:</strong> 10–16 يومًا — 3200–12800 دولار/مشروع.",
            "<strong>اشتراك شهري: صيانة أدوات ومراجعة سجلات الاستدعاء:</strong> — 850–3400 دولار/شهر.",
            "<strong>قالب 8 تدفقات CoCo لفرق البيانات العربية:</strong> — 85–340 دولار.",
            "<strong>ورشة «MCP مرة واحدة لكل المنصّة»:</strong> — 80–320 دولار/مقعد.",
        ],
        "tags": ["Snowflake", "MCP", "Cortex", "Data", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Esri ArcGIS MCP Arabic: ذكاء مكاني للوكلاء — "
            "ترميز جغرافي ومسارات وخرائط على بياناتكم الرسمية!"
        ),
        "lead": (
            "«الوكيل أجاب نصًا رائعًا — لكن الخريطة خاطئة لأنها لا تعرف "
            "طبقاتكم الرسمية». في 17 ديسمبر 2026، أعلنت <strong>Esri</strong> "
            "توفر عامًا لدعم <strong>Model Context Protocol (MCP)</strong> في "
            "<strong>Esri ArcGIS MCP Arabic</strong> لكل من "
            "<strong>ArcGIS Location Platform</strong> و<strong>ArcGIS "
            "Enterprise</strong>. المطوّرون والوكلاء يصلون إلى خدمات الموقع: "
            "<strong>الترميز الجغرافي</strong>، <strong>التوجيه</strong>، "
            "إثراء البيانات، خرائط ثابتة، والارتفاع — ويجمعونها عبر لغة "
            "طبيعية. في المؤسسة، الوكلاء يقرأون الخرائط والتحليل المكاني "
            "والبيانات التي تديرونها أصلًا، ويمكن توسيع MCP بأدوات "
            "جغرافية مخصّصة. تتحكمون بما يُعرَض للذكاء الاصطناعي وما يبقى "
            "مقيّدًا. لشركات اللوجستيات والبلديات والطاقة في العالم العربي: "
            "بِع «طبقة موقع للوكلاء» فوق ArcGIS كاشتراك خبرة مكانية."
        ),
        "why": (
            "لماذا يهمّك: يُصلح فجوة الخرائط في ردود الوكلاء؛ يستخدم بيانات "
            "موثوقة لا صورًا عامة؛ يُسرّع تقارير الميدان والتخطيط؛ يدعم "
            "امتثالًا جغرافيًا؛ يفتح تكاملًا مع Claude وChatGPT وبيئات "
            "البرمجة عبر MCP."
        ),
        "caps": (
            "القدرات الأساسية: Esri؛ ArcGIS؛ MCP؛ Location Platform؛ "
            "Enterprise؛ geocoding؛ routing؛ enrichment؛ خرائط؛ تحليل "
            "مكاني؛ أدوات مخصّصة؛ 17 ديسمبر 2026؛ ذكاء مكاني؛ وكلاء؛ "
            "بيانات رسمية."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل لوجستيات + خرائط حية» لشركة نقل "
            "إقليمية — خلال 9–15 يومًا بـ2400–9600 دولار مع تدريب مختصري "
            "عمليات ميدانية."
        ),
        "money_title": "💡 كيف تربح من Esri ArcGIS MCP Arabic؟",
        "money": [
            "<strong>ربط ArcGIS MCP بوكلاء العميل (صلاحيات + سيناريوهات):</strong> 9–15 يومًا — 2400–9600 دولار/مشروع.",
            "<strong>اشتراك شهري: صيانة طبقات ومراقبة استعلامات الموقع:</strong> — 580–2320 دولار/شهر.",
            "<strong>دليل 15 سؤال مكاني جاهز للوكلاء بالعربية:</strong> — 55–220 دولار.",
            "<strong>ورشة «خرائط الوكلاء دون أخطاء موقع»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Esri", "ArcGIS", "MCP", "GIS", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 29 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 29 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 29 ديسمبر 2026 — 12 منتصف الليل (UTC)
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