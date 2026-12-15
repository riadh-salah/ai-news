#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 347-15-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 347
FILE_STEM = f"{EDITION_NUM}-15-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "FluxA MCP Arabic · Pactory Blaxel Arabic · "
    "Firecrawl Agent Arabic · Adopt AI ZAPI Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من FluxA MCP Arabic الذي يُحوّل خادم الأدوات إلى صراف آلي للوكلاء — دفعة "
    "بالميكرو لكل استدعاء عبر بروتوكول x402 بلا كود فوترة، إلى تكامل Pactory وBlaxel "
    "العربي الذي يضع وكيلك المُنشَر على بنية serverless في سوق عالمي مع تقسيم إيرادات "
    "واضح، ومن Firecrawl /agent Arabic الذي يتجوّل في الويب كبشر — يبحث، ينقر، "
    "ويجمع آلاف الصفوف من مَوْضع واحد — إلى Adopt AI ZAPI Arabic الذي يُحوّل أي API "
    "إلى بطاقة أداة جاهزة للوكيل دون عكس هندسة يدوية: أربع قصص صباحية في 15 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء الفنجان قبل اجتماع العميل!"
)

HERO_SUB = (
    "صباح المستشارين والمطورين والمبدعين العرب: السوق لم يعد يسأل «هل يعمل الوكيل؟» "
    "بل «من يدفع لمن ولماذا». أربع أخبار عالمية حول تحصيل أدوات MCP، ونشر الوكلاء في "
    "أسواق جاهزة، واستخراج بيانات الويب بذكاء، وبنية مفتوحة المصدر تُقصّر أسابيع البناء "
    "إلى أيام — مع صندوق ذهبي لكل خبر يُحوّل الحماس إلى عرض سعر قبل الظهر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "FluxA MCP Arabic: سعّر كل أداة في خادم MCP خلال دقائق — ودع الوكلاء "
            "يدفعون تلقائيًا عبر x402!"
        ),
        "lead": (
            "«بنيتُ خادم MCP رائعًا — والاستخدام يتضاعف بينما محفظتي صامتة». في 19 ديسمبر "
            "2025، شرحت <strong>FluxA</strong> مسارًا عمليًا عبر "
            "<strong>FluxA MCP Arabic</strong>: تسجيل عنوان إنتاج خادمك (بما في ذلك "
            "سير عمل n8n)، اكتشاف الأدوات تلقائيًا، وتعيين سعر لكل استدعاء — حتى فلس "
            "واحد — دون كتابة طبقة دفع أو اشتراكات. البروتوكول <strong>x402</strong> يُمكّن "
            "الوكيل من طلب الموافقة ضمن حدود يومية وشهرية، ثم يُحوّل المبلغ إلى "
            "<strong>FluxA AI Wallet</strong> الخاص بك. الخادم يبقى عندك؛ FluxA يوفّر "
            "واجهة مدفوعة عامة لاكتشاف الخدمة وتحصيل الاستخدام."
        ),
        "why": (
            "لماذا يهمّك: يُغلق فجوة «أدوات مجانية للجميع» التي تُرهق مبدعي MCP في "
            "المنطقة؛ تسعير دقيق لكل أداة يعكس تكلفة الحوسبة والقيمة (أخبار، تقارير، "
            "تحقق KYC)؛ مناسب لمزودي بيانات عربية يريدون بيع الوصول للوكلاء لا للبشر "
            "فقط؛ يكمّل من يبيع استشارات n8n أو أتمتة workflow؛ يتماشى مع موجة "
            "الاقتصاد الوكيلي التي تتسارع في ديسمبر 2025."
        ),
        "caps": (
            "القدرات الأساسية: تسجيل خادم MCP؛ تسعير per-tool؛ x402 micropayments؛ "
            "موافقة وكيل مع حدود يومية/شهرية؛ محفظة إيرادات؛ رؤوس مصادقة سرية للخادم؛ "
            "دعم n8n وخوادم مخصصة؛ نشر عام أو خاص."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «MCP مدفوع + FluxA + سياسة موافقة» للشركات التي "
            "تملك APIs أو أتمتة — 480–3840 دولار للإعداد الأول + 120–480 دولار/شهر "
            "للمراقبة والتسعير."
        ),
        "money_title": "💡 كيف تربح من FluxA MCP Arabic؟",
        "money": [
            "<strong>تفعيل FluxA على خادم MCP أو n8n + تسعير أدوات:</strong> 5–10 أيام — 480–3840 دولار/عميل.",
            "<strong>مراجعة إيرادات وتحديث أسعار أسبوعيًا:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>ورشة «بع أدواتك للوكلاء لا للبشر فقط»:</strong> — 36–144 دولار/مقعد.",
            "<strong>قوالب حدود دفع آمنة للوكلاء (MENA):</strong> — 42–168 دولار/حزمة.",
        ],
        "tags": ["FluxA", "MCP", "x402", "Monetization", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Pactory Blaxel Arabic: من قالب Python على Blaxel إلى صفحة سوق عالمية "
            "— فوترة وواجهة وتقسيم إيرادات جاهزة!"
        ),
        "lead": (
            "«الوكيل يعمل — لكن لا أحد يدفع لأن لا سوق ولا فاتورة». في 3 ديسمبر 2025، "
            "أعلنت <strong>Blaxel</strong> عن التكامل الرسمي مع "
            "<strong>Pactory Blaxel Arabic</strong> عبر <strong>Pactory</strong>، سوق "
            "وكلاء يوفّر لكل وكيل صفحة شخصية، وواجهة مستخدم، وإدارة مستخدمين، وتقسيم "
            "إيرادات بحسب الاستخدام بلا رسوم مخفية. المطور يبني وينشر على بنية "
            "Blaxel serverless بقوالب Python أو JavaScript، ثم يربط "
            "<strong>endpoint</strong> الوكيل ومفتاح الملف الشخصي — فيصبح المنتج قابلاً "
            "للاستكشاف والشراء من مستهلكي الأعمال والأفراد عالميًا."
        ),
        "why": (
            "لماذا يهمّك: يُختصر مسار «ديمو → landing page → Stripe → دعم» الذي يعطّل "
            "معظم المبدعين العرب؛ البنية الموزعة تقلّل زمن الإطلاق؛ مثالي لوكالات تبيع "
            "وكلاء قطاعية (محاسبة، لوجستيات، تسويق) كمنتج وليس مشروعًا لمرة واحدة؛ "
            "يكمّل من لا يريد بناء marketplace خاص؛ يفتح قناة إيراد متكرر من usage."
        ),
        "caps": (
            "القدرات الأساسية: نشر serverless على Blaxel؛ ربط Pactory marketplace؛ "
            "صفحة وكيل قابلة للمشاركة؛ فوترة وUI مدمجان؛ revenue share؛ قوالب Python/JS؛ "
            "توثيق تكامل خطوة بخطوة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل قطاعي على Blaxel + إدراج Pactory» — من الفكرة "
            "إلى صفحة مدفوعة في 12–18 يومًا بـ600–4800 دولار + 150–600 دولار/شهر "
            "للصيانة والتحسين."
        ),
        "money_title": "💡 كيف تربح من Pactory Blaxel Arabic؟",
        "money": [
            "<strong>بناء وكيل + نشر Blaxel + إدراج Pactory:</strong> 12–18 يومًا — 600–4800 دولار/منتج.",
            "<strong>صيانة وتحسين وصف الصفحة والتسعير شهريًا:</strong> — 150–600 دولار/منتج/شهر.",
            "<strong>حزمة ثلاث وكلاء جاهزة لقطاع واحد (مثلاً عقارات):</strong> — 1400–5600 دولار.",
            "<strong>دورة «من الكود إلى أول دولار في السوق»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Pactory", "Blaxel", "Marketplace", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Firecrawl /agent Arabic: وصف ما تريد من الويب — والوكيل يبحث وينقر "
            "ويُرجع JSON من آلاف المصادر!"
        ),
        "lead": (
            "«أعطِني قائمة بكل متجر يبيع X في ثلاث دول — ولا أعرف حتى من أين أبدأ "
            "بالروابط». في 18 ديسمبر 2025، أطلقت <strong>Firecrawl</strong> "
            "<strong>Firecrawl /agent Arabic</strong> في معاينة بحثية: نقطة نهاية "
            "<strong>/agent</strong> تُجري بحثًا ويبًا مستقلاً، تتنقّل عبر القوائم "
            "والصفحات المتعددة والمحتوى الديناميكي، وتُخرج بيانات مُهيكلة — دون أن "
            "تُلزمك بخرائط مواقع أو سكربتات Playwright. الروابط اختيارية؛ البحث "
            "مدمج؛ الإجراءات الكاملة للمتصفح مدعومة. التطوير القادم يشمل "
            "<strong>MCP</strong> و<strong>n8n</strong> وZapier — أي أن من يبيع "
            "استخبارات سوق أو leads سيجد أداة تُقاس بالدقيقة لا بالأسبوع."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل مهام بحث سوق كانت تستغرق أيامًا إلى طلب نصي واحد؛ "
            "مثالي لفرق تسويق واستشارات في الخليج ومصر تبيع تقارير منافسين؛ يكمّل "
            "Firecrawl Developer Index السابق بتركيز على استخراج حي لا فهرسة ثابتة؛ "
            "فرصة لبيع «حزم بيانات ويب أسبوعية» للوكلاء والشركات؛ المعاينة البحثية "
            "تعني التسعير المبكر للمشتركين الأوائل ميزة تنافسية."
        ),
        "caps": (
            "القدرات الأساسية: /agent endpoint؛ بحث ويب مدمج؛ تنقل ذاتي؛ إجراءات "
            "متصفح كاملة؛ روابط اختيارية؛ JSON مُهيكل؛ API وSDKs (Python/Node)؛ "
            "Playground فوري؛ MCP وn8n قريبًا."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «خط أنابيب استخبارات ويب أسبوعي» فوق Firecrawl Agent "
            "للقطاعات (تجزئة، فنادق، تقنية) — 520–4160 دولار للإعداد + 130–520 "
            "دولار/أسبوع للتشغيل."
        ),
        "money_title": "💡 كيف تربح من Firecrawl /agent Arabic؟",
        "money": [
            "<strong>بناء خط أنابيب استخراج ويب + تقارير أسبوعية:</strong> 8–14 يومًا — 520–4160 دولار/عميل.",
            "<strong>تشغيل ومراقبة وتحديث prompts شهريًا:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>ورشة «من الويب الخام إلى قرار إداري»:</strong> — 38–152 دولار/مقعد.",
            "<strong>قوالب طلبات جاهزة لقطاعات MENA (عقار، سياحة، تجارة):</strong> — 48–192 دولار/قطاع.",
        ],
        "tags": ["Firecrawl", "Web Agent", "Data", "Research", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Adopt AI ZAPI Arabic: مكدس مفتوح المصدر يُحوّل APIs إلى أدوات وكيل "
            "— اكتشاف صفري اللمسة وتقييم محادثات تلقائي!"
        ),
        "lead": (
            "«كل شركة تُعيد بناء orchestration وواجهة اختبار من الصفر». في 2 ديسمبر "
            "2025، أطلقت <strong>Adopt AI</strong> "
            "<strong>Adopt AI ZAPI Arabic</strong> ضمن <strong>Open-Source Agent "
            "Stack</strong>: <strong>ZAPI</strong> لاكتشاف APIs تلقائيًا وإنشاء بطاقات "
            "أدوات دون عكس هندسة؛ <strong>Agent Orchestrator</strong> لاختيار الأداة "
            "حسب نية المستخدم؛ <strong>AdoptXchange</strong> كجسر مع LangGraph وLangChain؛ "
            "واجهة اختبار محادثة جاهزة؛ وتقييمات محادثة آلية للسلامة والاستقرار. "
            "الهدف: تحويل بناء الوكلاء من مشروع بحثي إلى قدرة هندسية يومية لفرق "
            "المنتج في الشركات الناشئة والمؤسسات."
        ),
        "why": (
            "لماذا يهمّك: يُوفّر أسابيع تكامل لفرق عربية تربط أنظمة ERP أو بوابات "
            "حكومية قديمة بالوكلاء؛ مفتوح المصدر يقلّل تكلفة الرخص؛ التقييم الآلي "
            "يُسرّع عقود الامتثال؛ فرصة استشارية «طبقة Adopt فوق APIs العميل»؛ "
            "يكمّل من يبيع وكلاء دون أن يملك فريق منصة كامل."
        ),
        "caps": (
            "القدرات الأساسية: ZAPI zero-shot API discovery؛ بطاقات أدوات تلقائية؛ "
            "Orchestrator؛ AdoptXchange لأُطر متعددة؛ Agent Testing UI؛ Automated "
            "Conversation Evals؛ توثيق وأمثلة على GitHub."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «تكامل APIs العميل عبر Adopt Stack» خلال 14–21 يومًا "
            "بـ700–5600 دولار + 175–700 دولار/شهر لدعم التقييمات والتحديثات."
        ),
        "money_title": "💡 كيف تربح من Adopt AI ZAPI Arabic؟",
        "money": [
            "<strong>تكامل ZAPI + orchestrator على APIs العميل:</strong> 14–21 يومًا — 700–5600 دولار/عميل.",
            "<strong>تشغيل evals وتحسين محادثات شهريًا:</strong> — 175–700 دولار/عميل/شهر.",
            "<strong>ورشة «من API قديم إلى وكيل إنتاجي»:</strong> — 42–168 دولار/مقعد.",
            "<strong>حزمة امتثال + توثيق للوكلاء المؤسسية:</strong> — 55–220 دولار.",
        ],
        "tags": ["Adopt AI", "ZAPI", "Open Source", "Orchestration", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 15 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI العالمية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 15 ديسمبر 2026</span>
        <span>🌅 08 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 15 ديسمبر 2026 — 08 صباحًا (UTC)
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