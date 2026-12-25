#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 377-25-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 377
FILE_STEM = f"{EDITION_NUM}-25-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "ClickUp Super Agents Codegen Arabic · Firecrawl Agent Arabic · "
    "Koah Arabic · Imprezia Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من ClickUp Super Agents Codegen Arabic الذي يُصبح بعد استحواذ Codegen زميلًا يبني برمجيات ويُدير مشاريع كمستخدم حقيقي داخل مساحة العمل، إلى Firecrawl Agent Arabic الذي يجمع بيانات الويب من جملة واحدة بلا خرائط مواقع، ومن Koah Arabic الذي يُدخل إعلانات أصلية داخل محادثات تطبيقك الذكي بمتوسط عشرة آلاف دولار للشركاء في أول شهر، إلى Imprezia Arabic شبكة الإعلانات الأولى داخل ردود الذكاء الاصطناعي — أربع قصص صباحية في 25 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء يوم العيد قبل أول عميل!"
)

HERO_SUB = (
    "صباح روّاد التطبيقات والوكالات: الوكلاء لم تعد نوافذ منبثقة — أصبحوا زملاء يُسند إليهم العمل ويُبنون الكود، وجمع البيانات من الإنترنت تحوّل إلى طلب نصي بمخطط JSON، والاشتراكات وحدها لا تكفي لتطبيقات الذكاء الاصطناعي فالإعلان السياقي والفوترة الذكية تفتح بوابة ربح جديدة. أربع أخبار عالمية بأسلوب عربي يأسر من العنوان، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "ClickUp Super Agents Codegen Arabic: زميل وكيل يبني البرمجيات — "
            "استحواذ Codegen وخمسمائة مهارة داخل ClickUp!"
        ),
        "lead": (
            "«المشروع في ClickUp والكود في أداة أخرى — والسياق يضيع بينهما». في 22 و23 "
            "ديسمبر 2025، أطلقت <strong>ClickUp</strong> <strong>ClickUp Super Agents "
            "Codegen Arabic</strong> وأعلنت استحواذ <strong>Codegen</strong>، منافس "
            "بيئات الترميز الوكيلية، ليقود <strong>Jay Hack</strong> الذكاء الاصطناعي "
            "في الشركة. <strong>Super Agents</strong> ليس روبوت دردشة: يظهر كمستخدم "
            "حقيقي — تُسند إليه المهام، @mention في الوثائق والدردشة، رسائل مباشرة، "
            "وجداول ومحفّزات تعمل 24 ساعة. بعد دمج تقنية Codegen يُكمل مشاريعًا، "
            "يُولّد برمجيات، ويُنفّذ أكثر من <strong>500 مهارة</strong> عمل: فرز، "
            "تقارير، بريد، تصميم، وبرمجة. الذاكرة والسياق يشملان المهام والاجتماعات "
            "والأدوات المتصلة ضمن صلاحيات المؤسسة — للفرق العربية التي تريد "
            "إنتاجية بشرية ووكيلًا يُنجز العمل الخلفي في المنصة نفسها."
        ),
        "why": (
            "لماذا يهمّك: يلغي تشتت السياق بين أدوات التطوير وإدارة المشاريع؛ يفتح "
            "خدمات «تصميم سير عمل وكيل» لشركات الاستشارات؛ الاستحواذ يُسرّع قدرات "
            "البرمجة دون انتظار تكامل خارجي؛ مناسب للوكالات التي تبني منتجات داخل "
            "ClickUp؛ فرصة تدريب مؤسسي على الحوكمة والأذونات."
        ),
        "caps": (
            "القدرات الأساسية: Super Agents؛ استحواذ Codegen؛ 500+ مهارة؛ مهام و@mention "
            "وDM؛ جداول ومحفّزات؛ ذاكرة وسياق كامل؛ بناء برمجيات؛ Jay Hack؛ ديسمبر "
            "2025؛ ClickUp؛ أمن وصلاحيات على مستوى المستخدم."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «فريقك الأول من Super Agents» — ثلاثة وكلاء "
            "(تقارير، دعم، تطوير خفيف) + تدريب — خلال 10–16 يومًا بـ920–7360 دولار "
            "لشركة ناشئة أو وكالة تستخدم ClickUp."
        ),
        "money_title": "💡 كيف تربح من ClickUp Super Agents Codegen Arabic؟",
        "money": [
            "<strong>تصميم ونشر ثلاثة Super Agents لسير عملك:</strong> 10–16 يومًا — 920–7360 دولار/عميل.",
            "<strong>اشتراك شهري: ضبط المحفّزات ومراجعة مخرجات الوكلاء:</strong> — 230–920 دولار/فريق/شهر.",
            "<strong>ورشة «الوكيل زميلك — لا أداة جانبية» لمديري المشاريع:</strong> — 42–168 دولار/مقعد.",
            "<strong>قوالب عربية: وكيل تقرير صباحي + وكيل فرز طلبات العملاء:</strong> — 55–220 دولار.",
        ],
        "tags": ["ClickUp", "Super Agents", "Codegen", "Workspace", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Firecrawl Agent Arabic: جملة واحدة تجمع بيانات الويب — بحث وتنقّل "
            "واستخراج JSON بلا سكربتات هشّة!"
        ),
        "lead": (
            "«كل موقع بنية مختلفة — وسكربت الجمع انكسر بعد تحديث الصفحة». في 18 ديسمبر "
            "2025، أطلقت <strong>Firecrawl</strong> <strong>Firecrawl Agent Arabic</strong> "
            "(مسار <strong>/agent</strong>) في معاينة بحثية: تصف البيانات المطلوبة بلغة "
            "طبيعية مع مخطط <strong>JSON</strong> اختياري، والوكيل يبحث في الويب، "
            "ينقّل بين الصفحات، ينقر ويتعامل مع المحتوى الديناميكي، ويعيد بيانات "
            "منظّمة — دون إلزامك بقائمة روابط أو خرائط مواقع. مناسب لتوليد العملاء "
            "المحتملين، مقارنة الأسعار خلف أزرار «اعرض السعر»، وجمع أبحاث مبعثرة. "
            "يحل محل نقطة <strong>/extract</strong> القديمة بعمق أكبر. للمطوّرين "
            "العرب: منتج «بحث سوق أسبوعي» يعمل بضغطة API واحدة."
        ),
        "why": (
            "لماذا يهمّك: يختصر أسابيع صيانة السكربتات؛ يُغذّي وكلاء الترميز ومسارات "
            "RAG ببيانات حية؛ يتوسّع من نقطة واحدة إلى آلاف السجلات؛ يكمّل من يبيع "
            "أتمتة مبيعات واستخبارات تنافسية؛ معاينة بحثية تعني فرصة تبكير للوكالات."
        ),
        "caps": (
            "القدرات الأساسية: Firecrawl /agent؛ وصف نصي؛ مخطط JSON؛ روابط اختيارية؛ "
            "بحث ويب ذاتي؛ تنقّل متعدد المواقع؛ نقر وترقيم صفحات؛ معاينة بحثية؛ "
            "18 ديسمبر 2025؛ Python وNode SDK؛ Playground."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «لوحة عملاء محتملين أسبوعية» — برومبت عربي + مخطط "
            "بيانات + تسليم — خلال 5–9 أيام بـ640–2560 دولار لشركة B2B أو وسيط عقاري."
        ),
        "money_title": "💡 كيف تربح من Firecrawl Agent Arabic؟",
        "money": [
            "<strong>بناء خط أنابيب جمع بيانات (عملاء، أسعار، منافسون):</strong> 5–9 أيام — 640–2560 دولار/عميل.",
            "<strong>اشتراك شهري: تشغيل ومراقبة وتحديث البرومبتات:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «من سكربت هش إلى وكيل جمع بيانات» للمطوّرين:</strong> — 45–180 دولار/مقعد.",
            "<strong>مكتبة عربية من عشرة مخططات جاهزة (قطاعات، مدن، مقارنات):</strong> — 40–160 دولار.",
        ],
        "tags": ["Firecrawl", "Agent", "Web Data", "Leads", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Koah Arabic: «AdSense للذكاء الاصطناعي» — إعلانات سياقية داخل "
            "المحادثة بعائد يصل عشرة آلاف دولار في الشهر الأول!"
        ),
        "lead": (
            "«التطبيق ممتاز — لكن 3٪ فقط يدفعون اشتراكًا وفاتورة الاستدلال تأكل "
            "الهامش». في سبتمبر 2025، أطلقت <strong>Koah</strong> بدعم "
            "<strong>Forerunner</strong> منصة <strong>Koah Arabic</strong>: طبقة "
            "تحقيق دخل تُظهر إعلانات أصلية وواعية بالسياق داخل محادثات تطبيقات "
            "الذكاء الاصطناعي — في لحظة نية المستخدم، لا لافتات مزعجة. متوسط "
            "<strong>eCPM</strong> نحو 10 دولارات ومعدلات تفاعل أعلى بثلاثة إلى خمسة "
            "أضعاف من إعلانات العرض التقليدية. شركاء مثل <strong>Luzia</strong> "
            "و<strong>Liner</strong> و<strong>DeepAI</strong> حققوا في المتوسط نحو "
            "<strong>10,000 دولار</strong> في أول 30 يومًا. تكامل <strong>SDK</strong> "
            "خفيف يُنشر خلال يوم واحد — لصنّاع التطبيقات العرب الذين يريدون طبقة "
            "مجانية ناجحة دون خنق النمو."
        ),
        "why": (
            "لماذا يهمّك: يُكمّل نماذج الاشتراك وحدها؛ يحافظ على تجربة محادثة طبيعية؛ "
            "يُربط المعلنين بجمهور نية عالية؛ مناسب لتطبيقات دردشة عربية ومساعدين "
            "متخصصين؛ فرصة استشارة تكامل + تحسين مواضع الإعلان."
        ),
        "caps": (
            "القدرات الأساسية: Koah؛ إعلانات داخل المحادثة؛ SDK خفيف؛ eCPM ~10؛ "
            "شركاء Luzia وLiner وDeepAI؛ Forerunner؛ سبتمبر 2025؛ تنسيقات سياقية؛ "
            "يقيس من 10 آلاف إلى ملايين الجلسات شهريًا."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «تطبيقك المجاني يدفع فاتورته» — ربط Koah + اختبار "
            "A/B للمواضع — خلال 4–8 أيام بـ520–2080 دولار لمطوّر تطبيق محادثة عربي."
        ),
        "money_title": "💡 كيف تربح من Koah Arabic؟",
        "money": [
            "<strong>تكامل Koah وتصميم تجربة إعلانية لا تُزعج المستخدم:</strong> 4–8 أيام — 520–2080 دولار/تطبيق.",
            "<strong>حصة إيراد من التطبيقات التي تُحسّنها شهريًا:</strong> — اتفاق نسبة أو 150–600 دولار/مراجعة.",
            "<strong>ورشة «اشتراك + إعلانات سياقية» لروّاد التطبيقات:</strong> — 35–140 دولار/مقعد.",
            "<strong>دليل عربي لعشر قطاعات عالية eCPM (مالية، سفر، تعليم):</strong> — 30–120 دولار.",
        ],
        "tags": ["Koah", "Monetization", "GenAI Ads", "SDK", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Imprezia Arabic: شبكة إعلانات داخل ردود الذكاء الاصطناعي — سطر "
            "تكامل واحد وإيراد لكل ظهور أو نقرة!"
        ),
        "lead": (
            "«المستخدم يسأل عن فنادق طوكيو — والعلامة التجارية تريد الظهور في الجواب "
            "نفسه». من <strong>Y Combinator</strong> جاءت <strong>Imprezia Arabic</strong>: "
            "أول شبكة إعلانات مُصمّمة لردود تطبيقات الذكاء الاصطناعي. تضع "
            "<strong>SDK</strong> بسطر واحد (مفتاح API)، وعندما يطرح المستخدم سؤالًا "
            "ذا صلة، تُدرج الشبكة ذكرًا سياقيًا لعلامة مختارة — مثل اقتراح فندق "
            "فاخر داخل إجابة عن الإقامة — مع تقاسم إيراد بين المطوّر والشبكة والمعلن. "
            "بوابة للعلامات لإطلاق حملات عبر شبكة تطبيقات ذكاء اصطناعي. الفكرة: "
            "طبقة مجانية قوية دون حصر 97٪ من المستخدمين خلف paywall، بينما تبقى "
            "تكلفة الاستدلال مغطاة جزئيًا. للمؤسسين العرب: بِع تطبيقًا مجانيًا "
            "عربيًا مع نموذج إيراد مبكر."
        ),
        "why": (
            "لماذا يهمّك: يُعالج فجوة الاشتراك المنخفض في تطبيقات AI؛ يعطي علامات "
            "طريقة جديدة للوصول لجمهور نية عالية؛ يُكمّل Koah ونماذج أخرى؛ مناسب "
            "لمساعدي سفر وتسوق وتعليم بالعربية؛ فرصة بناء شبكة تطبيقات عربية "
            "مشتركة الإعلان."
        ),
        "caps": (
            "القدرات الأساسية: Imprezia؛ إعلانات سياقية في الردود؛ SDK سطر واحد؛ "
            "بوابة علامات؛ دفع لكل ظهور أو نقرة؛ Y Combinator؛ يستهدف تطبيقات "
            "دردشة AI؛ يُكمّل الاشتراك؛ حملات عبر الشبكة."
        ),
        "creators": (
            "للمبدعين العرب: إطلاق «مساعد سفر عربي مجاني» مع Imprezia — محتوى + "
            "تكامل إعلانات — خلال 14–22 يومًا بـ1180–4720 دولار لرائد أعمال سياحة "
            "رقمية."
        ),
        "money_title": "💡 كيف تربح من Imprezia Arabic؟",
        "money": [
            "<strong>تطبيق محادثة عربي مجاني مع تكامل Imprezia:</strong> 14–22 يومًا — 1180–4720 دولار/مشروع.",
            "<strong>إدارة حملات علامات على شبكة تطبيقاتك:</strong> — 200–800 دولار/شهر + نسبة.",
            "<strong>ورشة «نموذج Freemium الحقيقي لتطبيقات AI»:</strong> — 40–160 دولار/مقعد.",
            "<strong>قائمة عشرة قطاعات عربية مناسبة لإعلانات المحادثة:</strong> — 25–100 دولار.",
        ],
        "tags": ["Imprezia", "AI Ads", "YC", "Freemium", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 25 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 25 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 25 ديسمبر 2026 — 08 صباحاً (UTC)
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