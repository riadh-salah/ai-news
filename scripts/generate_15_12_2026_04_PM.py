#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 348-15-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 348
FILE_STEM = f"{EDITION_NUM}-15-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Agent37 Arabic · Flowglad Arabic · "
    "Kong Konnect Billing Arabic · Browserbase x402 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Agent37 Arabic الذي يحوّل مهارات Claude وخوادم MCP إلى متجر بمشاركة رابط "
    "وتحتفظ بـ80٪ من الاشتراك دون تسليم الكود، إلى Flowglad Arabic المفتوح المصدر "
    "والذي يُولّد تكامل فوترة لوكيل البرمجة من نموذج التسعير مباشرةً بلا ويب هوكس، "
    "ومن Kong Konnect Billing Arabic الذي يضع القياس والفوترة على مسار بيانات "
    "الذكاء الاصطناعي بالكامل — واجهات برمجة وتطبيقات ونماذج لغوية وخوادم MCP — "
    "إلى Browserbase x402 Arabic حيث يدفع الوكيل جلسة متصفح Chromium بالميكرو "
    "عبر USDC على Base دون مفاتيح API: أربع قصص مسائية في 15 ديسمبر 2026 لمن "
    "يريد أدوات عالمية ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء البنّائين والمستشارين والمبدعين: السوق لم يعد يقبل «عرضًا تجريبيًا مجانيًا» "
    "بينما الفاتورة على عاتقك. اليوم نربط بيع المهارات، وفوترة المنتجات، وحوكمة "
    "التكلفة، ودفع الوكيل للبنية التحتية — أربع أخبار عالمية مع صندوق ذهبي لكل "
    "خبر يُحوّل الحماس إلى عرض سعر قبل العشاء."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Agent37 Arabic: متجر لمهارات Claude وخوادم MCP — رابط واحد، "
            "تجربة بلا حساب، و80٪ من الإيراد لك!"
        ),
        "lead": (
            "«ألف خادم MCP على GitHub — ولا قناة دفع واحدة». خلال أسبوع الإطلاق "
            "22–29 ديسمبر 2025، عرّف <strong>Agent37</strong> نفسه كـ<strong>Agent37 "
            "Arabic</strong>: منصة تسمح برفع مهارات <strong>Claude</strong> وخوادم "
            "<strong>MCP</strong>، ومشاركة رابط عام، بحيث يجرّب الزائر الأداة دون "
            "إنشاء حساب Claude، ثم يشترك عندما يقتنع. المشكلة التي يحلّها: بيع "
            "المهارات اليوم يعني إرسال الكود المصدري وطلب إعداد بيئة — وهو احتكاك "
            "يقتل الإيراد. الحل: رفع المهارة → رابط → اشتراك → أنت تحتفظ بنحو "
            "<strong>80٪</strong> من الإيراد؛ المهارات تبقى خاصة والتحديثات تُوزَّع "
            "تلقائيًا. تقارير مبكرة ذكرت مبدعًا تجاوز 1400 دولار في الشهر الأول."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوقًا لصانعي MCP العرب الذين بنوا أدوات قطاعية "
            "(قانون، عقارات، لوجستيات)؛ لا حاجة لمنصة ماركت بليس كاملة؛ يتماشى مع "
            "موجة اقتصاد الوكلاء في ديسمبر 2025؛ فرصة وكالة «تغليف وبيع مهارات "
            "عملاء على Agent37»؛ مناسب لمن يملك مكتبة أدوات n8n أو Claude Skills "
            "جاهزة."
        ),
        "caps": (
            "القدرات الأساسية: رفع مهارات Claude؛ خوادم MCP؛ روابط قابلة للمشاركة؛ "
            "تجربة بلا حساب Claude؛ اشتراك؛ حصة 80٪ للمبدع؛ خصوصية الكود؛ "
            "تحديثات تلقائية؛ نموذج freemium؛ إطلاق أسبوعي ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: باقة «من MCP على GitHub إلى متجر Agent37» — تغليف، "
            "وصف تسويقي، تسعير اشتراك، وصفحة هبوط عربية خلال 5–9 أيام بـ420–3360 "
            "دولار لمطوّري أتمتة في الخليج ومصر والمغرب."
        ),
        "money_title": "💡 كيف تربح من Agent37 Arabic؟",
        "money": [
            "<strong>تغليف ونشر 3 مهارات MCP على Agent37:</strong> 5–9 أيام — 420–3360 دولار/عميل.",
            "<strong>صيانة تسعير وتحديث مهارات شهريًا:</strong> — 105–420 دولار/عميل/شهر.",
            "<strong>ورشة «بع مهارتك لا كودك» لمطوّري Claude:</strong> — 34–136 دولار/مقعد.",
            "<strong>قوالب وصف وأسعار لقطاعات MENA (عقارات، قانون، تجارة):</strong> — 48–192 دولار/حزمة.",
        ],
        "tags": ["Agent37", "Claude", "MCP", "Monetization", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Flowglad Arabic: فوترة مفتوحة المصدر بلا ويب هوكس — "
            "وكيل البرمجة يبني التكامل من نموذج التسعير!"
        ),
        "lead": (
            "«Stripe يعمل — حتى تصبح ويب هوكات ليلية كابوسًا». في 10 ديسمبر 2025، "
            "أطلقت <strong>Flowglad</strong> عبر <strong>Y Combinator</strong> منصة "
            "<strong>Flowglad Arabic</strong> كمزوّد مدفوعات مفتوح المصدر يقلّل "
            "الاعتماد على الويب هوكس: Flowglad مصدر الحقيقة لحالة الاشتراك والرصيد، "
            "ولا تحتاج تخزين معرّفات معقّدة على جانبك. للفرق التي تبني منتجات ذكاء "
            "اصطناعي، المنصة تُولّد <strong>prompt تكامل</strong> مخصّصًا لوكيل البرمجة "
            "بحسب نموذج التسعير ومستودعك — دون قراءة وثائق طويلة. الفكرة: اختصار "
            "أسابيع فوترة SaaS إلى أيام، مع مسار واضح لمنتجات الاعتمادات والاستخدام "
            "المرن التي يبيعها الوكلاء."
        ),
        "why": (
            "لماذا يهمّك: مفتوح المصدر يُطمئن فرق الهندسة العربية؛ بلا ويب هوكس "
            "يعني أقل أعطال ليلية؛ تكامل وكيل البرمجة يناسب فرق Cursor وClaude Code؛ "
            "فرصة «تنفيذ Flowglad لعميل SaaS ذكي»؛ يكمّل من يبيع استشارات فوترة "
            "بجانب Lark أو أدوات مؤسسية."
        ),
        "caps": (
            "القدرات الأساسية: Flowglad؛ مفتوح المصدر؛ صفر ويب هوكس؛ مصدر حقيقة "
            "للفوترة؛ prompt تكامل لوكيل البرمجة؛ نماذج اشتراك واستخدام؛ Y "
            "Combinator؛ تبسيط SDK؛ قراءة حالة الفوترة من الواجهة الأمامية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «Flowglad في أسبوع» — نموذج تسعير، checkout، "
            "وتكامل وكيل البرمجة مع مستودع العميل خلال 7–12 يومًا بـ490–3920 دولار "
            "لشركات SaaS ناشئة في الإمارات والسعودية ومصر."
        ),
        "money_title": "💡 كيف تربح من Flowglad Arabic؟",
        "money": [
            "<strong>تصميم تسعير + تكامل Flowglad + اختبار وكيل البرمجة:</strong> 7–12 يومًا — 490–3920 دولار/عميل.",
            "<strong>مراجعة حالة اشتراك وتحديث خطط شهريًا:</strong> — 122–488 دولار/عميل/شهر.",
            "<strong>قوالب تسعير SaaS ذكي (3 خطط + اعتمادات):</strong> — 55–220 دولار/قالب.",
            "<strong>ندوة «فوترة بلا ويب هوكس للفرق الصغيرة»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Flowglad", "Billing", "Open Source", "YC", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Kong Konnect Billing Arabic: قياس وفوترة على مسار بيانات الذكاء الاصطناعي — "
            "واجهات برمجة ونماذج لغوية وخوادم MCP في منصة واحدة!"
        ),
        "lead": (
            "«نماذج اللغة تُكلّف — لكن الفريق لا يعرف من أنفق وماذا نفرض على العميل». "
            "في 18 ديسمبر 2025، أعلنت <strong>Kong</strong> عن <strong>Kong Konnect "
            "Billing Arabic</strong> ضمن <strong>Konnect</strong>: محرك قياس وفوترة "
            "موحّد يغطي واجهات البرمجة وبوابات النماذج وخوادم <strong>MCP</strong> "
            "وتدفقات الأحداث — وليس طبقة LLM وحدها. بعد استحواذ <strong>OpenMeter</strong> "
            "في سبتمبر 2025، تجمع Kong أدوات الحدود والحصص والتنبيهات مع كتالوج منتجات "
            "مرن: استخدام، شرائح، اعتمادات، اشتراكات، ورسوم تجاوز. للقيادة التقنية "
            "العربية التي تبني منتجات ذكاء اصطناعي للعملاء: هذه طبقة تجعل «تحويل "
            "الذكاء الاصطناعي إلى خط ربح» عملية قابلة للقياس لا شعارًا."
        ),
        "why": (
            "لماذا يهمّك: منصة واحدة بدل تجميع نقاط حلول؛ تطبيق حدود في وقت التشغيل "
            "يمنع تجاوزات الفاتورة؛ مناسب لمزوّدي API في المنطقة؛ يكمّل استراتيجيات "
            "FinOps للذكاء الاصطناعي؛ فرصة استشارة «كتالوج تسعير Konnect لمنتج وكيل» "
            "عالية القيمة للمؤسسات."
        ),
        "caps": (
            "القدرات الأساسية: Konnect؛ قياس وفوترة؛ OpenMeter؛ حدود وحصص؛ نماذج "
            "تسعير متعددة؛ MCP وLLM وAPI؛ فواتير ذاتية الخدمة والمؤسسات؛ تنبيهات "
            "تجاوز؛ رؤية استخدام بالعميل والفريق؛ ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «منتج ذكاء اصطناعي مُقاس على Konnect» — تعريف "
            "ميزات، حدود، تسعير، ولوحة للعميل خلال 10–16 يومًا بـ620–4960 دولار "
            "لشركات B2B في الخليج وشمال أفريقيا."
        ),
        "money_title": "💡 كيف تربح من Kong Konnect Billing Arabic؟",
        "money": [
            "<strong>تصميم كتالوج + قياس Konnect لمنتج وكيل:</strong> 10–16 يومًا — 620–4960 دولار/عميل.",
            "<strong>مراجعة استخدام وهامش شهريًا + ضبط حدود:</strong> — 155–620 دولار/عميل/شهر.",
            "<strong>ورشة «من تجربة مجانية إلى فوترة استخدام»:</strong> — 45–180 دولار/مقعد.",
            "<strong>قائمة تحقق FinOps للذكاء الاصطناعي على Konnect:</strong> — 50–200 دولار.",
        ],
        "tags": ["Kong", "Konnect", "Billing", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Browserbase x402 Arabic: جلسات Chromium في السحابة — "
            "الوكيل يدفع USDC ويتصفح دون مفاتيح API!"
        ),
        "lead": (
            "«الوكيل يحتاج متصفحًا حقيقيًا — لكن التسجيل والفوترة تكسر التدفق». "
            "في 22 ديسمبر 2025، أعلنت <strong>Browserbase</strong> بالشراكة مع "
            "<strong>Coinbase</strong> عن نقطة نهاية <strong>Browserbase x402 Arabic</strong> "
            "عبر بروتوكول <strong>x402</strong>: وكلاء الذكاء الاصطناعي يكتشفون "
            "الخدمة عبر Bazaar وPayments MCP، يطلعون على الأسعار، ويدفعون لكل جلسة "
            "بـ<strong>USDC</strong> على شبكة <strong>Base</strong> — دون مفاتيح API "
            "أو بوابات فوترة يدوية. الجلسة Chromium سحابية: تنقّل، نقر، تعبئة "
            "نماذج، لقطات شاشة، وسجلات شبكة — مثالية للكشط الذي يحتاج JavaScript "
            "وللأنظمة القديمة بلا واجهة برمجة. التسوية عبر Coinbase Business مع "
            "تتبّع إيراد فوري."
        ),
        "why": (
            "لماذا يهمّك: يُمكّن وكلاء البحث والتجارة الإلكترونية والاختبار؛ يغلق "
            "فجوة الدفع الآلي للبنية التحتية؛ فرصة بناء «وكيل تسوق/مقارنة أسعار» "
            "مدفوع بالجلسة للسوق العربي؛ يكمّل Firecrawl وخدمات الاستخراج؛ مناسب "
            "لمطوّري أتمتة QA ووكالات التجارة الإلكترونية."
        ),
        "caps": (
            "القدرات الأساسية: Browserbase؛ x402؛ USDC على Base؛ جلسات Chromium؛ "
            "Payments MCP؛ Bazaar؛ دفع لكل جلسة؛ بلا مفاتيح API للوكيل؛ كشط "
            "JavaScript؛ أتمتة واجهة؛ Coinbase Business؛ ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل ويب مدفوع بالجلسة» — تكامل Browserbase "
            "x402 مع سير عمل بحث أو تسوق خلال 6–11 يومًا بـ460–3680 دولار لفرق "
            "التجارة الإلكترونية والاستشارات في الإمارات ومصر."
        ),
        "money_title": "💡 كيف تربح من Browserbase x402 Arabic؟",
        "money": [
            "<strong>بناء وكيل ويب + تكامل Browserbase x402:</strong> 6–11 يومًا — 460–3680 دولار/عميل.",
            "<strong>مراقبة تكلفة جلسات وضبط سياسات دفع:</strong> — 115–460 دولار/عميل/شهر.",
            "<strong>ورشة «متصفح حقيقي للوكلاء — من Demo إلى إنتاج»:</strong> — 38–152 دولار/مقعد.",
            "<strong>قوالب مهام QA آلية بجلسات معزولة:</strong> — 44–176 دولار/حزمة.",
        ],
        "tags": ["Browserbase", "x402", "USDC", "Agents", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 15 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 15 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 15 ديسمبر 2026 — 04 مساءً (UTC)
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