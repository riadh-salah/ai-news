#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 344-14-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 344
FILE_STEM = f"{EDITION_NUM}-14-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAGI Lux Arabic · Castari Arabic · "
    "Paygent Arabic · Microsoft Copilot Studio External Agents Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAGI Lux Arabic الذي يُشغّل تطبيقات سطح المكتب كاملةً — ليس المتصفح فقط — "
    "ويُسجّل نجاحًا قياسيًا في اختبارات التحكم الحقيقي بالحاسوب، إلى Castari Arabic الذي "
    "يحوّل مشروع Claude Agent SDK إلى نقطة نهاية إنتاجية في ثوانٍ داخل حاوية معزولة "
    "وتوسّع تلقائي، ومن Paygent Arabic الذي يُظهر هامش كل وكيل عبر قياس فوري وتسعير "
    "وفوترة مبنية على الاستخدام للفرق التي تبيع الذكاء الاصطناعي، إلى Microsoft Copilot "
    "Studio External Agents Arabic الذي يُربط وكلاء Foundry وFabric وبروتوكول A2A في "
    "وكيل مؤسسي واحد — أربع قصص صباحية في 14 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا "
    "يستيقظ معه قبل اجتماع العميل الأول!"
)

HERO_SUB = (
    "صباح روّاد الأتمتة والاستشاريين: الوكيل الذي لا يفتح Excel ولا يدفع الفاتورة لن "
    "يستبدل موظفًا — لكن من يبيع تشغيلًا آمنًا على سطح المكتب، أو نشرًا فوريًا لوكلاء "
    "Claude، أو طبقة اقتصاد لكل نداء نموذج، أو تكاملًا بين وكلاء Microsoft والخارج، "
    "يمتلك أربعة عروض خدمية قبل الظهر. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — "
    "عربي جذّاب، وحقائق من السوق، وأرقام تُضاف إلى عرضك اليوم."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAGI Lux Arabic: وكيل يتحكم بسطح المكتب كاملًا — تطبيقات أصلية، "
            "SDK للمطوّرين، وأداء يتجاوز وكلاء المتصفح فقط!"
        ),
        "lead": (
            "«الوكيل أتمم الطلب في Chrome — ثم توقف عند ملف Excel على سطح المكتب». "
            "في 1 ديسمبر 2025، خرجت شركة <strong>OpenAGI</strong> من التخفي وأعلنت عن "
            "<strong>OpenAGI Lux Arabic</strong>: نموذج أساس مُدرَّب على لقطات شاشة "
            "وتسلسلات أفعال ليُنتج حركات تحكم حقيقية، وليس نصًا فقط. على معيار "
            "<strong>Online-Mind2Web</strong> في بيئات ويب حية، أفادت الشركة بمعدل نجاح "
            "83.6٪ — قفزة كبيرة مقارنة بأنظمة تحكم حاسوب من لاعبين كبار في أوائل 2025. "
            "الفرق الجوهري: Lux يُوجَّه لتطبيقات سطح المكتب الأصلية — جداول، تصميم، "
            "اتصالات، بيئات تطوير — وليس قيود المتصفح وحده. مع إطلاق <strong>SDK</strong> "
            "للمطوّرين اليوم، يمكن لفرق الخليج ومصر بناء حلول «موظف رقمي» يعمل داخل "
            "البرامج التي تستخدمها المؤسسة فعليًا."
        ),
        "why": (
            "لماذا يهمّك: يوسّع السوق إلى ملايين مهام الإنتاجية خارج الويب؛ مناسب "
            "لوكالات تُغلّف «أتمتة مكتب» لقطاعات محاسبة وعقارات ولوجستيات؛ يفتح باب "
            "اختبارات A/B على مسارات حقيقية لا عروضًا توضيحية؛ يكمّل من يبني وكلاء MCP "
            "لكن يحتاج طبقة تحكم بصري؛ المعيار الصارم يُساعدك على تسويق أداء مُقاس لا "
            "وعودًا فارغة."
        ),
        "caps": (
            "القدرات الأساسية: تحكم بسطح المكتب؛ تفسير لقطات الشاشة؛ تنفيذ أفعال متعددة "
            "الخطوات؛ SDK للمطوّرين؛ اختبارات ويب حية؛ دعم تطبيقات أصلية؛ بنية موجّهة "
            "للأفعال لا للنص فقط."
        ),
        "creators": (
            "للمبدعين العرب: عرض «حزمة أتمتة مكتبية بـ Lux» — تحديد 3–5 مسارات "
            "(فواتير، تقارير، إدخال بيانات) خلال 12–18 يومًا بـ750–6000 دولار للشركات "
            "الصغيرة والمتوسطة في المنطقة."
        ),
        "money_title": "💡 كيف تربح من OpenAGI Lux Arabic؟",
        "money": [
            "<strong>تصميم وتشغيل مسارات سطح مكتب (3–5 سيناريوهات):</strong> 12–18 يومًا — 750–6000 دولار/عميل.",
            "<strong>مراقبة نجاح المهام وضبط السياسات شهريًا:</strong> — 190–760 دولار/عميل/شهر.",
            "<strong>ورشة «من المتصفح إلى سطح المكتب — وكلاء تُنجز العمل الحقيقي»:</strong> — 45–180 دولار/مقعد.",
            "<strong>قوالب تقييم أداء وكلاء الحاسوب لقطاعك:</strong> — 60–240 دولار/قطاع.",
        ],
        "tags": ["OpenAGI", "Lux", "Computer Use", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Castari Arabic: «Vercel للوكلاء» — ملف castari.yaml ونشر إنتاجي "
            "لـ Claude Agent SDK في ثوانٍ!"
        ),
        "lead": (
            "«الوكيل يعمل على اللابتوب — ويتعطّل حين يريد العميل استخدامه». في 2 ديسمبر "
            "2025، أطلقت <strong>Castari</strong> منصة <strong>Castari Arabic</strong> "
            "كبيئة تشغيل جاهزة لوكلاء مبنية على <strong>Claude Agent SDK</strong>: تضع "
            "ملف <strong>castari.yaml</strong> (نقطة الدخول، الأدوات، متغيرات البيئة)، "
            "ثم تنفّذ <strong>castari deploy</strong> فتحصل على نقطة نهاية آمنة مع "
            "واجهة ومراقبة وتوسّع تلقائي عند زيادة الطلبات. كل تشغيل داخل حاوية معزولة "
            "مصممة لوكلاء يستخدمون أدوات — دون أن تبني أنت طبقة sandbox يدويًا. المنصة "
            "تستهدف فرق العمليات والدعم والبيانات التي تبني وكلاء داخلية، والشركات التي "
            "منتجها الأساسي وكيل مبني على Claude وتحتاج تشغيلًا موثوقًا."
        ),
        "why": (
            "لماذا يهمّك: يُختصر أسابيع DevOps إلى دقائق للفرق الصغيرة؛ يفتح نموذج "
            "SaaS «وكيل كمنتج» لروّاد عرب؛ عزل الأدوات يقلّل مخاطر العملاء المؤسسيين؛ "
            "تكامل مع سير عمل Claude الحالي دون إعادة كتابة؛ فرصة استشارات نشر + مراقبة "
            "متكررة."
        ),
        "caps": (
            "القدرات الأساسية: castari deploy؛ حاويات معزولة؛ توسّع تلقائي؛ endpoint جاهز؛ "
            "واجهة ومراقبة؛ دعم Claude Agent SDK؛ إعداد عبر YAML؛ مناسب للوكلاء الداخلية "
            "والمنتجات المعتمدة على الوكيل."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «من مستودع Git إلى وكيل مُدرّ» — نشر Castari + ضبط "
            "الأدوات + تدريب الفريق في 8–14 يومًا بـ620–4960 دولار للشركات الناشئة "
            "التقنية في دبي والرياض والقاهرة."
        ),
        "money_title": "💡 كيف تربح من Castari Arabic؟",
        "money": [
            "<strong>نشر وكيل Castari من الصفر إلى production:</strong> 8–14 يومًا — 620–4960 دولار/عميل.",
            "<strong>صيانة تشغيل وتحديث أدوات شهريًا:</strong> — 155–620 دولار/عميل/شهر.",
            "<strong>حزمة «وكيل داخلي» (دعم + تقارير + ops):</strong> — 1400–5600 دولار/حزمة.",
            "<strong>دورة «نشر وكلاء Claude بأمان»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Castari", "Claude Agent SDK", "Deploy", "Runtime", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Paygent Arabic: اقتصاد الوكلاء بالأرقام — قياس استخدام، تكاليف موردين، "
            "هامش، وفوترة آلية لشركات الذكاء الاصطناعي!"
        ),
        "lead": (
            "«الإيرادات ترتفع — لكن لا أحد يعرف هامش كل وكيل بعد تكلفة GPT وClaude وElevenLabs». "
            "في ديسمبر 2025، حصلت منصة <strong>Paygent</strong> على تمويل pre-seed من "
            "<strong>Antler</strong> وأعلنت عن <strong>Paygent Arabic</strong> كمنصة "
            "فوترة وتحقيق دخل أصلية للذكاء الاصطناعي: <strong>قياس استخدام فوري</strong> "
            "عبر وكلاء متعددين، تتبع تكلفة كل مورد نماذج، مراقبة الهامش، إعداد تسعير "
            "مرن (حسب الاستخدام أو حسب النتيجة)، فواتير آلية ومدفوعات وتحليلات عمليات "
            "الإيراد. مصممة خصيصًا لشركات تبيع وكلاء صوت أو نص أو مسارات عمل — حيث "
            "خلط التكاليف بين عدة APIs يُفقدك السيطرة على الربحية قبل نهاية الربع."
        ),
        "why": (
            "لماذا يهمّك: يكمّل من يبني الوكيل لكن يفتقر لفريق مالية؛ يُحوّل «تخمين "
            "التسعير» إلى بيانات؛ مناسب لوكالات MENA التي تُعيد بيع أتمتة B2B؛ يدعم "
            "نماذج اشتراك متدرجة حسب حجم الاستخدام؛ فرصة استشارة «تدقيق ربحية وكلاء» "
            "سريعة وقابلة للتكرار."
        ),
        "caps": (
            "القدرات الأساسية: usage metering؛ vendor cost tracking؛ margin monitoring؛ "
            "pricing configuration؛ automated invoicing؛ payments؛ analytics؛ تركيز على "
            "وكلاء الصوت ومعالجة اللغة؛ خطط اشتراك متدرجة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «لوحة ربحية وكلاء» — ربط Paygent بحسابات العميل "
            "وتعريف قواعد التسعير خلال 7–12 يومًا بـ580–4640 دولار لشركات الذكاء "
            "الاصطناعي والوكالات."
        ),
        "money_title": "💡 كيف تربح من Paygent Arabic؟",
        "money": [
            "<strong>تدقيق تكاليف وكلاء + إعداد تسعير وفوترة على Paygent:</strong> 7–12 يومًا — 580–4640 دولار/عميل.",
            "<strong>مراجعة هامش وتحديث قواعد التسعير شهريًا:</strong> — 145–580 دولار/عميل/شهر.",
            "<strong>ورشة «احسب هامش كل نداء نموذج»:</strong> — 40–160 دولار/مقعد.",
            "<strong>قوالب تسعير وكلاء صوتية لقطاعات MENA:</strong> — 55–220 دولار/قطاع.",
        ],
        "tags": ["Paygent", "Billing", "Monetization", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Microsoft Copilot Studio External Agents Arabic: وصل Foundry وFabric "
            "ووكلاء A2A — منصة واحدة لأسطول وكلاء مؤسسي!"
        ),
        "lead": (
            "«وكيل Copilot جيد — لكن خبير السياسات الحقيقي يعيش في Azure AI Foundry». "
            "في ديسمبر 2025، أتاحت <strong>Microsoft</strong> في "
            "<strong>Microsoft Copilot Studio External Agents Arabic</strong> (معاينة "
            "عامة) ربط وكلاء خارجيين من تبويب Agents: وكلاء <strong>Microsoft Foundry</strong> "
            "عبر نقطة نهاية المشروع، ووكلاء <strong>Microsoft Fabric</strong>، ووكلاء "
            "يتبعون <strong>بروتوكول A2A</strong> للتعاون بين الوكلاء. تُعطي كل "
            "اتصال اسمًا ووصفًا يوضح متى يُحيل Copilot المهمة للوكيل المتخصص — مثل "
            "«سياسات الإرجاع» أو «تحليل بيانات المستودع». بالإضافة إلى ذلك، إصدار "
            "ديسمبر من Copilot Studio يدعم <strong>مقارنة إصدارات الوكيل جنبًا إلى جنب</strong> "
            "عبر مجموعات اختبار لاكتشاف التراجعات بسرعة — أساس حوكمة يمكن بيعه "
            "للشركات العربية على Microsoft 365."
        ),
        "why": (
            "لماذا يهمّك: يُنهي صراع «وكيلين منفصلين» في المؤسسة؛ يقلّل إعادة البناء "
            "عند الترقية من Agent Builder إلى Copilot Studio؛ يفتح خدمات تكامل Foundry "
            "للمستشارين في الخليج؛ مقارنة الإصدارات تُسرّع عقود الدعم المستمر؛ يتماشى "
            "مع توسّع الوكلاء عبر Outlook وSharePoint في نفس الفترة."
        ),
        "caps": (
            "القدرات الأساسية: ربط Foundry agents؛ Fabric agents؛ A2A agents؛ وصف وظيفي "
            "للتوجيه؛ مقارنة إصدارات الوكيل؛ اختبارات بالمجموعات؛ تكامل مع Agent Builder "
            "و«Copy to Copilot Studio»؛ موصلات بشرية في الحلقة (معاينة) لطلبات الموافقة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسطول وكلاء موحّد» — Copilot رئيسي + Foundry للسياسات "
            "+ Fabric للبيانات خلال 14–21 يومًا بـ840–6720 دولار للمؤسسات التي تستخدم "
            "Microsoft 365 وAzure."
        ),
        "money_title": "💡 كيف تربح من Microsoft Copilot Studio External Agents Arabic؟",
        "money": [
            "<strong>ربط وكلاء خارجية (Foundry/Fabric/A2A) في Copilot Studio:</strong> 14–21 يومًا — 840–6720 دولار/عميل.",
            "<strong>حوكمة إصدارات واختبارات وكلاء شهريًا:</strong> — 210–840 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل واحد — عدة عقول» للفرق على Microsoft 365:</strong> — 48–192 دولار/مقعد.",
            "<strong>قائمة تحقق تكامل A2A وFoundry للامتثال المؤسسي:</strong> — 50–200 دولار.",
        ],
        "tags": ["Copilot Studio", "Foundry", "A2A", "Enterprise", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 14 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 14 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 14 ديسمبر 2026 — 08 صباحاً (UTC)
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