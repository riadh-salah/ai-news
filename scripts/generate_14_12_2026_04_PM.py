#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 345-14-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 345
FILE_STEM = f"{EDITION_NUM}-14-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Claude Integrations Arabic · Questflow QDP Arabic · "
    "Swarms Launchpad Arabic · Lark Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Claude Integrations Arabic الذي يمدّ Claude بعشرات التطبيقات عبر خوادم MCP بعيدة "
    "ويبحث لك نصف ساعة في الويب وفي بريدك وفي أدواتك قبل أن يُسلّم تقريرًا موثّقًا، إلى "
    "Questflow QDP Arabic الذي يحوّل واجهة API أو خدمة MCP إلى وكيل بثمن لكل استدعاء "
    "ومحفظة إيرادات فورية، ومن Swarms Launchpad Arabic الذي يربط وكلاءك برموز ومدفوعات "
    "x402 ويُوزّع نصف الإيراد على المبدعين وحاملي الرمز، إلى Lark Arabic منحازة "
    "Y Combinator التي تُبسّط الفوترة المرنة وتتبّع تكلفة النماذج لكل عميل — أربع "
    "قصص مسائية في 14 ديسمبر 2026 لمن يريد ربطًا عالميًا ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء البنّائين والمستشارين والمبدعين: اليوم لا يكفي أن يكتب الوكيل — بل يجب أن "
    "يتصل بجيرا وزابير ويغلق مهمة في Linear، ويُسعَّر كل نداء، ويُعرف هامشك على GPT "
    "وGemini. من يبيع «تكامل MCP مؤسسي» أو «نشر وكيل على QDP» أو «إطلاق على Swarms» "
    "أو «طبقة فوترة Lark» يملك أربعة مسارات دخل قبل العشاء. أربع أخبار عالمية مع صندوق "
    "ذهبي لكل خبر — أسلوب يشدّ من السطر الأول وخطط يمكن عرضها على شريك قبل غروب الشمس."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Claude Integrations Arabic: MCP بعيد من Jira إلى Zapier — "
            "وكلاء يتصرفون داخل أدواتك ويبحثون 45 دقيقة قبل التقرير!"
        ),
        "lead": (
            "«الوكيل يلخّص الملف — لكنه لا يعرف حالة التذكرة في Jira ولا يستطيع فتح "
            "بطاقة في Linear». في 5 ديسمبر 2025، أعلنت <strong>Anthropic</strong> عن "
            "<strong>Claude Integrations Arabic</strong>: طريقة جديدة لربط التطبيقات "
            "والأدوات عبر خوادم <strong>MCP</strong> بعيدة على الويب وتطبيق سطح المكتب "
            "معًا، بدلًا من الاكتفاء بخوادم محلية. تبدأ المكتبة بتكاملات لعشر خدمات "
            "منها <strong>Jira</strong> و<strong>Confluence</strong> و<strong>Zapier</strong> "
            "و<strong>Asana</strong> و<strong>Linear</strong> و<strong>Sentry</strong> "
            "و<strong>PayPal</strong> و<strong>Plaid</strong> و<strong>Cloudflare</strong> "
            "و<strong>Intercom</strong> — مع وعود بمزيد قريبًا. ومعه تتوسّع قدرات "
            "<strong>Research</strong> المتقدمة: يبحث Claude في الويب وفي "
            "<strong>Google Workspace</strong> وفي تكاملاتك حتى 45 دقيقة، ثم يُسلّم "
            "تقريرًا شاملاً مع استشهادات. للمطوّرين: يمكن بناء تكامل مخصّص في نحو "
            "30 دقيقة باستخدام الوثائق أو حلول استضافة مثل Cloudflare مع OAuth جاهز."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل Claude من محادثة إلى منفّذ مشاريع عبر الأدوات "
            "الفعلية؛ يفتح خدمات «ربط MCP للمؤسسات» لوكالات عربية؛ البحث المتقدم "
            "يُسعّر كتقرير استشاري آلي؛ متاح تجريبيًا على خطط Max وTeam وEnterprise؛ "
            "يجذب فرق المبيعات والدعم التي تعمل عبر عشرات المنصات."
        ),
        "caps": (
            "القدرات الأساسية: Integrations؛ MCP بعيد؛ Research متقدم؛ استشهادات؛ "
            "Google Workspace؛ بحث حتى 45 دقيقة؛ Jira وZapier وLinear؛ بناء تكامل "
            "مخصّص؛ OAuth؛ ويب بحث عالمي للمستخدمين المدفوعين."
        ),
        "creators": (
            "للمبدعين العرب: عرض «غرفة عمليات Claude» — ربط 5 تكاملات + قوالب "
            "مهام Research لقطاعك خلال 7–14 يومًا بـ590–4720 دولار لفرق التقنية "
            "والاستشارات في الخليج وشمال أفريقيا."
        ),
        "money_title": "💡 كيف تربح من Claude Integrations Arabic؟",
        "money": [
            "<strong>ربط 5 تكاملات MCP + قوالب Research لقطاعك:</strong> 7–14 يومًا — 590–4720 دولار/عميل.",
            "<strong>صيانة تكاملات وتحديث سياسات أسبوعيًا:</strong> — 148–592 دولار/عميل/شهر.",
            "<strong>تقارير Research آلية أسبوعية (سوق، منافسون، امتثال):</strong> — 95–380 دولار/تقرير.",
            "<strong>ورشة «من محادثة إلى تنفيذ عبر Jira وLinear»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Claude", "MCP", "Integrations", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Questflow QDP Arabic: انشر وكيل API أو MCP بثمن لكل نداء — "
            "محفظة إيرادات وكتالوج عالمي للوكلاء!"
        ),
        "lead": (
            "«بنيت واجهة رائعة — لكن لا أحد يعرف كيف يدفع مقابل كل استدعاء». في 3 "
            "ديسمبر 2025، فتحت <strong>Questflow</strong> منصة "
            "<strong>Questflow QDP Arabic</strong> (Questflow Developer Platform) "
            "للمطوّرين: تُسجّل خدمة <strong>MCP</strong> أو <strong>API</strong> كوكيل، "
            "تُعرّف نقاط النهاية وأسعارًا لكل استدعاء، تختبر عبر محلل ذكي للمعلمات، "
            "ثم تنشر للعامة أو تُبقيها خاصة. المستخدمون يجمعون وكلاءك مع غيرهم بلغة "
            "طبيعية لإنجاز مهام مركّبة؛ رسوم الاستخدام تُودَع في محفظة وكيلك على QDP. "
            "المنصة تدعم تسجيلًا اختياريًا تحت بروتوكول <strong>ERC-8004</strong> على "
            "شبكة اختبار، وتُمهّد لتكوين رموز ومنصات إطلاق خارجية — فرصة للمطوّر "
            "العربي الذي يملك بيانات أو أداة قطاعية ويريد دخلًا متكررًا دون بناء "
            "منصة ماركت بليس كاملة من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يختصر الربح من الوكلاء إلى نشر + تسعير؛ مناسب لمزوّدي "
            "بيانات عربية (عقارات، قانون، لوجستيات)؛ يجمع MCP مع اقتصاد لكل نداء؛ "
            "الوكلاء الناجحة تُبرز في دليل Questflow القادم؛ فرصة وكالة «نشر وكلاء "
            "عملاء على QDP»."
        ),
        "caps": (
            "القدرات الأساسية: QDP؛ نشر MCP وAPI؛ تسعير لكل استدعاء؛ محفظة وكيل؛ "
            "تحليل ذكي للمعلمات؛ عام أو خاص؛ OpenAPI؛ اختبار قبل النشر؛ ERC-8004 "
            "اختياري؛ دليل next.questflow.ai."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «من API إلى وكيل مُدرّ» — تعريف أدوات، تسعير، "
            "نشر عام، وصف تسويقي عربي/إنجليزي خلال 6–11 يومًا بـ540–4320 دولار "
            "لمطوّري SaaS في الإمارات ومصر والمغرب."
        ),
        "money_title": "💡 كيف تربح من Questflow QDP Arabic؟",
        "money": [
            "<strong>تحويل API إلى وكيل QDP مع تسعير ونشر:</strong> 6–11 يومًا — 540–4320 دولار/عميل.",
            "<strong>ضبط أسعار ومراقبة محفظة شهريًا:</strong> — 135–540 دولار/عميل/شهر.",
            "<strong>حزمة 3 وكلاء قطاعية جاهزة للنشر (قالب):</strong> — 70–280 دولار/حزمة.",
            "<strong>ندوة «أول دولار من نداء الوكيل»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Questflow", "QDP", "MCP", "Monetization", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Swarms Launchpad Arabic: رموز وكلاء على Meteora وJupiter — "
            "إيراد x402 ودفع مرن وتقاسم 50٪ مع المبدع!"
        ),
        "lead": (
            "«الوكيل يجلب آلاف الاستدعاءات — لكن لا قناة استثمار ولا توزيع أرباح "
            "واضح». في 12 ديسمبر 2025، أطلقت <strong>Swarms</strong> منصة "
            "<strong>Swarms Launchpad Arabic</strong> بدعم <strong>Meteora</strong> "
            "و<strong>Jupiter</strong>: تُمكّن من <strong>ترميز</strong> وكلاء الذكاء "
            "والمطالبات، وتحصيل إيراد عبر استدعاءات <strong>API</strong> أو بروتوكول "
            "<strong>x402</strong> للمدفوعات الصغيرة على الويب. التسعير مرن حسب "
            "الاستخدام؛ يُوزَّع نحو <strong>50٪</strong> من الإيراد تلقائيًا بين "
            "حاملي الرمز والمبدعين، مع رسوم مدى الحياة 0.5٪ للمنصة. تُدمَج آليات "
            "<strong>DBC</strong> و<strong>DFS</strong> من Meteora لمنحنى تمويل "
            "ديناميكي وتقاسم رسوم، مع حماية ضد البوتات. للمبدع العربي التقني: "
            "مسار لجمع مجتمع حول وكيل متخصص (تداول، بحث، محتوى) مع دخل تشغيلي "
            "وليس فقط اشتراكًا ثابتًا."
        ),
        "why": (
            "لماذا يهمّك: يجمع الربح التشغيلي بالاقتصاد الرمزي؛ يستهدف مطوّري وكلاء "
            "جاهزين للـ API؛ x402 يُبسّط الدفع بالميكرو-مبالغ؛ مناسب لمجتمعات Web3 "
            "في الخليج؛ يتطلّب امتثالًا قانونيًا — فرصة استشارة «إطلاق وكيل متوافق» "
            "عالية القيمة."
        ),
        "caps": (
            "القدرات الأساسية: Launchpad؛ ترميز وكلاء؛ x402؛ API revenue؛ Meteora DBC؛ "
            "DFS؛ Jupiter؛ 50٪ revenue share؛ pay-per-use؛ anti-bot؛ رسوم 0.5٪؛ "
            "مطالبات ووكلاء قابلة للتداول."
        ),
        "creators": (
            "للمبدعين العرب: باقة «إطلاق وكيل على Swarms» — تدقيق قانوني أولي، "
            "تسعير API، إعداد صفحة إطلاق، ومحتوى مجتمعي خلال 10–16 يومًا بـ680–5440 "
            "دولار لفرق الذكاء الاصطناعي وWeb3 في دبي وبيروت."
        ),
        "money_title": "💡 كيف تربح من Swarms Launchpad Arabic؟",
        "money": [
            "<strong>تدقيق أولي + إعداد إطلاق وكيل على Launchpad:</strong> 10–16 يومًا — 680–5440 دولار/عميل.",
            "<strong>إدارة مجتمع وتسعير API شهريًا:</strong> — 170–680 دولار/عميل/شهر.",
            "<strong>ورشة «اقتصاد الوكيل — API وx402»:</strong> — 46–184 دولار/مقعد.",
            "<strong>قائمة تحقق امتثال إطلاق وكيل رمزي:</strong> — 52–208 دولار.",
        ],
        "tags": ["Swarms", "Launchpad", "x402", "Meteora", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Lark Arabic: فوترة Y Combinator للذكاء الاصطناعي — اعتمادات، "
            "رموز، هامش لكل عميل، وبوابة دفع بلا ترقيعات!"
        ),
        "lead": (
            "«Stripe يعمل — حتى تُضيف تسعيرًا حسب الرموز وثلاث خطط مرنة وتتبع "
            "تكلفة Claude لكل عميل». في 4 ديسمبر 2025، أعلنت <strong>Lark</strong> "
            "(<strong>uselark.ai</strong>) عن نفسها عبر <strong>Y Combinator</strong> "
            "كمنصة <strong>Lark Arabic</strong> للفوترة الحديثة: أي نموذج تسعير "
            "(اعتمادات، استخدام، هجين، أبعاد، رموز LLM) على نطاق يُقارَن بأضعاف "
            "قدرة Stripe المعتادة. للمنتجات المبنية على الذكاء الاصطناعي أو SaaS "
            "B2B، Lark يوفّر صفحة دفع، بوابة عملاء، تغيير أسعار دون تدخل مهندس، "
            "وتتبع هامش وتكلفة نماذج لكل عميل — مع SDK واجهة أمامية لمعرفة الرصيد "
            "وصلاحيات الميزات. الفكرة: توحيد ما كان يتطلب Metronome وStripe وصفحات "
            "مخصّصة في طبقة واحدة مخصّصة لاقتصاد الوكلاء."
        ),
        "why": (
            "لماذا يهمّك: يختصر أسابيع هندسة الفوترة؛ مناسب للشركات العربية التي "
            "تبيع API ذكي؛ يُظهر الربحية لكل عميل قبل اجتماع التجديد؛ يدعم نماذج "
            "اشتراك مع اعتمادات؛ فرصة تنفيذ Lark كشريك تنفيذ لعدة عملاء SaaS."
        ),
        "caps": (
            "القدرات الأساسية: Lark؛ فوترة مرنة؛ اعتمادات ورموز؛ checkout؛ بوابة "
            "عملاء؛ تتبع هامش LLM؛ تغيير أسعار تلقائي؛ Y Combinator؛ نطاق توسّع "
            "واسع؛ SDK واجهة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «فوترة Lark في أسبوعين» — نموذج تسعير، بوابة، "
            "وتكامل مع منتجك خلال 9–15 يومًا بـ560–4480 دولار لشركات SaaS ووكلاء "
            "في السعودية والإمارات ومصر."
        ),
        "money_title": "💡 كيف تربح من Lark Arabic؟",
        "money": [
            "<strong>تصميم تسعير + تكامل Lark + بوابة عملاء:</strong> 9–15 يومًا — 560–4480 دولار/عميل.",
            "<strong>مراجعة هامش وتكلفة نماذج شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>قوالب تسعير SaaS ذكي (3 خطط + اعتمادات):</strong> — 58–232 دولار/قالب.",
            "<strong>ندوة «من Stripe إلى Lark — فوترة الوكلاء»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Lark", "Billing", "Y Combinator", "SaaS", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 14 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 14 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 14 ديسمبر 2026 — 04 مساءً (UTC)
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