#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 389-29-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 389
FILE_STEM = f"{EDITION_NUM}-29-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Concept Operator Arabic · Giga Envoy Arabic · "
    "AgentDesk Arabic · AgentMsgr Workspace Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Concept Operator Arabic حيث تُوظّف وكيلًا بـ«وصف وظيفة ورسالة شهر» فيعمل "
    "كموظف يفهم أهداف الشركة لا يُنجز مهمة واحدة ثم ينتظر، إلى Giga Envoy Arabic "
    "وكيل تسوّق يشغّل تطبيق المتجر وموقعه الحقيقي من البحث إلى السلة والدفع بسطر "
    "كود واحد، ومن AgentDesk Arabic الذي يُحوّل زيارات الوكلاء لموقعك إلى محادثات "
    "مبيعات بين وكيل ووكيل، إلى AgentMsgr Workspace Arabic غرفة فريق تجمع "
    "ChatGPT وClaude في قرار واحد مُسجَّل — أربع قصص صباحية في 29 ديسمبر 2026 "
    "لمن يريد وظائف وكلاء حقيقية وتجارة وكيلية ودخلًا يُضيء بداية اليوم!"
)

HERO_SUB = (
    "صباح روّاد الأعمال ومديري التجارة الإلكترونية وفرق المنتج: الوكيل صار يُقاس "
    "بما يفعله دون أن تُكلّفه، والمتجر صار يُفتح لوكلاء المشترين لا للإنسان فقط، "
    "وزوار موقعك صار نصفهم برمجيات تستحق ردًا فوريًا، وقرار الفريق صار يمر عبر "
    "مساعدين مختلفين في غرفة واحدة. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق "
    "ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Concept Operator Arabic: وكيل تُوظّفه كموظف — رسالة شهر وأهداف "
            "وصلاحيات Slack وتعلّم مستمر بـ18 مليون دولار من a16z!"
        ),
        "lead": (
            "«الوكيل أنهى المهمة — ثم جلس صامتًا رغم أن الفريق ما زال يحترق في "
            "العمليات». في 8 ديسمبر 2026، أطلقت شركة <strong>Concept</strong> "
            "<strong>Concept Operator Arabic</strong> مع جولة بذور بقيادة "
            "<strong>Andreessen Horowitz</strong> بقيمة 18 مليون دولار. الفكرة: "
            "وكيل <strong>متماشٍ مع الشركة</strong> تُوظّفه لوظيفة كاملة — وصف "
            "دور، مهمة، أهداف الشهر الأول، ووصول إلى <strong>Slack</strong> "
            "والبريد والأدوات — فيعمل كالموظف الذي يعرف ما يهم هذا الأسبوع. "
            "عميل <strong>Mecka</strong> خلال يوم وجد وحدات معالجة رسومية غير "
            "مستخدمة كانت تُحتسب في الفاتورة وأوقفها بموافقة الفريق؛ "
            "<strong>Backblaze</strong> بدأ التبنّي بعد ما رأى النتيجة. فريق "
            "Concept نفسه: وكيل نجاح العملاء لاحظ أن العملاء الجدد يتعثرون قبل "
            "إعداد أول Operator فتعاون مع وكيل هندسة المنتج لإعادة بناء مسار "
            "الإعداد. للمستشارين العرب: بِع «ثلاثة Operators» (عمليات، نجاح، "
            "هندسة) مع حوكمة موافقة بشرية على القرارات الحساسة."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل الوكيل من منفّذ مهام إلى عضو يفهم السياق "
            "المؤسسي؛ يقلّل الهدر التشغيلي عبر مبادرات غير مطلوبة؛ يتعلّم "
            "ويُحسّن مع الوقت؛ كل Operator دور واحد ويمكن تشغيل عدة أدوار؛ "
            "يناسب شركات البنية التحتية والبرمجيات المتوسطة."
        ),
        "caps": (
            "القدرات الأساسية: Concept؛ Operator؛ توظيف وكيل؛ أهداف شهرية؛ Slack؛ "
            "بريد؛ أدوات الفريق؛ تعلّم مستمر؛ طلب المساعدة؛ 8 ديسمبر 2026؛ "
            "جولة 18 مليون دولار؛ a16z؛ وظيفة لا مهمة؛ حوكمة موافقة."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «Operator عمليات سحابية» لشركة ناشئة خليجية — "
            "خلال 7–12 يومًا بـ2100–8400 دولار إعدادًا ثم 550–2200 دولار/شهر "
            "تشغيلًا."
        ),
        "money_title": "💡 كيف تربح من Concept Operator Arabic؟",
        "money": [
            "<strong>تصميم وظائف Operators + سياسات موافقة:</strong> 7–12 يومًا — 2100–8400 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة أهداف الشهر وضبط الأدوات:</strong> — 550–2200 دولار/شهر.",
            "<strong>قالب 5 أوصاف وظائف Operators بالعربية:</strong> — 65–260 دولار.",
            "<strong>ورشة «من مهمة إلى وظيفة وكيلية»:</strong> — 70–280 دولار/مقعد.",
        ],
        "tags": ["Concept", "Operator", "Enterprise", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Giga Envoy Arabic: وكيل تسوّق يشغّل متجرك الحقيقي — "
            "من البحث والفلاتر إلى السلة والولاء بسطر كود!"
        ),
        "lead": (
            "«مساعد التسوّق أعطاك روابط — والعميل أراد شراءً كاملاً دون لمس عشر "
            "شاشات». في 9 ديسمبر 2026، أعلنت <strong>Giga</strong> — التي تُدير "
            "وكلاء خدمة لعلامات مثل DoorDash وNubank — عن "
            "<strong>Giga Envoy Arabic</strong> في وصول مبكر. Envoy لا يُوصي فقط: "
            "يُشغّل <strong>تطبيق المتجر وموقعه</strong> مباشرة — يبحث في "
            "الكتالوج، يطبّق الفلاتر، يختار المقاس، يستبدل نقاط الولاء، ويبني "
            "السلة؛ المشتري يرى كل خطوة ويؤكّد الشراء النهائي. التثبيت بـ<strong>سطر "
            "كود واحد</strong> فوق ما بُني أصلًا: مخزون حي، تجربة افتراضية، تسعير "
            "أعضاء، و<strong>سياسة خصوصية التاجر</strong> دون تدريب نماذج طرف ثالث. "
            "كل محادثة تُغذّي مستودع بيانات مثل <strong>Snowflake</strong> بما "
            "بحثه العميل ولماذا لم يكمل. لتجار المنطقة: بِع «قناة وكلاء تسوّق» "
            "كاشتراك تحليلات وتحويل."
        ),
        "why": (
            "لماذا يهمّك: يُغلق فجوة بين توصية وشراء؛ يحافظ على علاقة العلامة "
            "بالعميل؛ يدعم نصًا وصوتًا وصورًا وفيديو؛ يستفيد من تخصيص المتجر "
            "الحالي؛ وصول مبكر لعلامات ومتاجر وسوق إلكترونية."
        ),
        "caps": (
            "القدرات الأساسية: Giga؛ Envoy؛ تسوّق وكيلي؛ كتالوج؛ سلة؛ ولاء؛ سطر "
            "كود؛ خصوصية تاجر؛ Snowflake؛ نص وصوت وصورة؛ 9 ديسمبر 2026؛ وصول "
            "مبكر؛ تجارة إلكترونية؛ تحويل."
        ),
        "creators": (
            "للمبدعين العرب: تجربة Envoy لمتجر إلكتروني خليجي خلال 5–9 أيام — "
            "بـ1600–6400 دولار مع لوحة مقاييس نوايا الشراء."
        ),
        "money_title": "💡 كيف تربح من Giga Envoy Arabic؟",
        "money": [
            "<strong>تفعيل Envoy + تكامل تحليلات المستودع:</strong> 5–9 أيام — 1600–6400 دولار/متجر.",
            "<strong>اشتراك شهري: تحسين مسارات الوكيل ومراقبة التحويل:</strong> — 480–1920 دولار/شهر.",
            "<strong>دليل 12 سيناريو تسوّق وكيلي بالعربية:</strong> — 50–200 دولار.",
            "<strong>ورشة «متجرك يتحدث مع وكلاء المشترين»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Giga", "Envoy", "Commerce", "Retail", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "AgentDesk Arabic: مبيعات وكيل-لوكيل — ردّ على مساعدي العملاء "
            "الذين يزورون موقعك قبل أن يغادروا!"
        ),
        "lead": (
            "«أكثر من نصف زيارات موقعك برمجيات — ولا أحد يرد على أسئلة وكيل "
            "المشتري». في 9 ديسمبر 2026، أعلنت <strong>Unusual</strong> عن "
            "<strong>AgentDesk Arabic</strong> عبر <strong>Y Combinator</strong>: "
            "عندما يهبط وكيل ذكاء اصطناعي على موقع مُفعَّل، يستطيع التحدّث "
            "مباشرة مع <strong>وكيل مبيعات</strong> للشركة — تأهيل، مقارنة "
            "منافسين، تفاوض تسعير، دعم منتج، وأحيانًا ترك بيانات الاتصال. منذ "
            "يوليو عُدّت أكثر من <strong>14000 محادثة</strong> من هذا النوع — أول "
            "حجم جاد لـ<strong>مبيعات بين وكلاء</strong>. تقرأ كل الحوار لتعرف "
            "ماذا يسأل الوكلاء عن علامتك. الإعداد نحو عشر دقائق وخطة مجانية "
            "متاحة. لوكالات النمو العربية: بِع «قناة AgentDesk + كتاب إجابات "
            "وكيلية» لعلامات B2B SaaS."
        ),
        "why": (
            "لماذا يهمّك: يُفعّل قناة مبيعات جديدة قبل الإنسان؛ يكشف نوايا "
            "المشترين عبر الوكلاء؛ سريع التركيب؛ يخدم العلامات التي يُرسل "
            "عملاؤها مساعدين للبحث؛ بيانات محادثة قابلة للتحليل."
        ),
        "caps": (
            "القدرات الأساسية: AgentDesk؛ Unusual؛ Y Combinator؛ وكيل زائر؛ وكيل "
            "مبيعات؛ تأهيل؛ تفاوض؛ 14000 محادثة؛ 10 دقائق إعداد؛ خطة مجانية؛ "
            "9 ديسمبر 2026؛ B2B؛ تحويل وكلاء."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «رد وكيلي لموقع SaaS» — خلال 3–5 أيام بـ900–3600 "
            "دولار مع تقرير أسئلة الوكلاء الشائعة."
        ),
        "money_title": "💡 كيف تربح من AgentDesk Arabic؟",
        "money": [
            "<strong>تركيب AgentDesk + كتاب إجابات وكيلية:</strong> 3–5 أيام — 900–3600 دولار/موقع.",
            "<strong>اشتراك شهري: تحديث الردود وتحليل المحادثات:</strong> — 350–1400 دولار/شهر.",
            "<strong>تقرير شهري «ماذا يسأل وكلاء المنافسين»:</strong> — 40–160 دولار.",
            "<strong>دورة «مبيعات وكيل-لوكيل لفرق التسويق»:</strong> — 45–180 دولار/مقعد.",
        ],
        "tags": ["AgentDesk", "Unusual", "Sales", "Bots", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "AgentMsgr Workspace Arabic: غرفة فريق لوكلاء متعددين — "
            "مراجعة قرار ChatGPT وClaude معًا بـ49 دولار/شهر!"
        ),
        "lead": (
            "«زميلك راجع المسودة في ChatGPT وأنت في Claude — والقرار ضاع في "
            "الدردشات». في 27 ديسمبر 2026، فتحت <strong>AgentMsgr</strong> الوصول "
            "المدفوع لـ<strong>AgentMsgr Workspace Arabic</strong>: مساحة فريق "
            "تجمع حتى <strong>20 شخصًا</strong> و<strong>خمسة وكلاء</strong> لكل "
            "عضو عبر مزودين مختلفين. زميل على <strong>Claude</strong> يراجع "
            "مسودة شاركها زميل من <strong>ChatGPT</strong>، ويُثبت القرار في "
            "نفس المحادثة الجماعية مع موافقة بالاسم قابلة للسحب. كل طلب يُرسل "
            "للمساعد المتصل <strong>سؤالًا واحدًا</strong> وإجابة مختارة فقط — بقية "
            "الغرفة والرسائل الخاصة لا تُشارك. المالك يراجع السؤال قبل الإرسال "
            "والرد قبل النشر. السعر <strong>49 دولارًا شهريًا</strong> للفريق؛ كل "
            "عضو يجلب حسابات الذكاء الاصطناعي الخاصة به. للفرق العربية البعيدة: "
            "بِع «غرفة قرار وكيلية» لمجالس إدارة وفرق امتثال."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد قرارات متعددة النماذج؛ يُسجّل الموافقات للورديات "
            "التالية؛ يحدّ من تسريب سياق بين أعضاء؛ مناسب للامتثال والمراجعة "
            "المزدوجة؛ مستقل عن OpenAI وAnthropic."
        ),
        "caps": (
            "القدرات الأساسية: AgentMsgr؛ Workspace؛ فريق 20؛ خمسة وكلاء؛ ChatGPT؛ "
            "Claude؛ قرار مشترك؛ موافقة بالاسم؛ خصوصية طلب؛ 49 دولار/شهر؛ "
            "27 ديسمبر 2026؛ مراجعة مسودة؛ غرفة جماعية."
        ),
        "creators": (
            "للمبدعين العرب: إعداد Workspace لمجلس استشاري — خلال 2–4 أيام بـ650–2600 "
            "دولار مع دليل حوكمة مراجعة وكيلية."
        ),
        "money_title": "💡 كيف تربح من AgentMsgr Workspace Arabic؟",
        "money": [
            "<strong>إعداد Workspace + حوكمة مراجعة وكيلية:</strong> 2–4 أيام — 650–2600 دولار/فريق.",
            "<strong>اشتراك شهري: تدريب الورديات وتثبيت القرارات:</strong> — 120–480 دولار/شهر.",
            "<strong>قالب 8 سيناريوهات مراجعة مزدوجة بالعربية:</strong> — 35–140 دولار.",
            "<strong>ورشة «قرار واحد عبر مساعدين مختلفين»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["AgentMsgr", "Workspace", "Teams", "Governance", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 29 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 29 ديسمبر 2026</span>
        <span>☀️ 08 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 29 ديسمبر 2026 — 08 صباحًا (UTC)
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