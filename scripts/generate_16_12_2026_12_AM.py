#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 349-16-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 349
FILE_STEM = f"{EDITION_NUM}-16-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "ClickUp Super Agents Arabic · ThoughtSpot Spotter Agents Arabic · "
    "AlmmaGPT Marketplace Arabic · Sentient GRID Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من ClickUp Super Agents Arabic حيث يظهر الوكيل كزميل حقيقي في مساحة العمل — "
    "تُسند إليه مهمة وتُذكره في المحادثة ويُشغّل تقارير الصباح دون مغادرة ClickUp، "
    "إلى ThoughtSpot Spotter Agents Arabic وفريق أربعة وكلاء يبنون لوحات ونماذج بيانات "
    "وكود تضمين من لغة طبيعية، ومن AlmmaGPT Marketplace Arabic الذي يحوّل وكيلك "
    "الجاهز إلى منتج معروض بسعرك وبرنامج إحالة يمنحك نصف رسوم المُحالين، إلى "
    "Sentient GRID Arabic الشبكة المفتوحة التي تربط أكثر من أربعين وكيلًا ومصادر "
    "بيانات ويُكافئ البنّائين عند تفاعل المستخدمين — أربع قصص ليلية في 16 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "ليلة المبدعين والقادة التقنيين: لم يعد السؤال «هل الذكاء يعمل؟» بل «هل يدفع "
    "عن نفسه؟». اليوم نربط زميل الوكيل داخل إدارة المشاريع، وتحليلات المؤسسة، "
    "وسوق الوكلاء الجاهزة، وشبكة التوزيع المفتوحة — مع صندوق ذهبي لكل خبر يُحوّل "
    "الفضول إلى عقد قبل الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "ClickUp Super Agents Arabic: زميل وكيل داخل مساحة العمل — "
            "إسناد مهام و@mention وجدولة كأنه مستخدم حقيقي!"
        ),
        "lead": (
            "«الوكيل عالق في نافذة منبثقة بينما المشروع كله في ClickUp». في 28 ديسمبر "
            "2025، أطلقت <strong>ClickUp</strong> <strong>ClickUp Super Agents Arabic</strong>: "
            "زملاء ذكاء اصطناعي يعيشون داخل مساحة العمل نفسها التي تستخدمها فريقك. "
            "لا يقتصرون على الرد على مطالبات — يُسجَّلون كمستخدمين، يمكن إسناد المهام "
            "إليهم، @mention في المستندات والدردشة والمهام، ومراسلتهم مباشرة، وتشغيلهم "
            "على جداول ومحفّزات (تقرير كل صباح، فرز الطلبات الواردة، مراقبة سير عمل). "
            "لأنهم يرون المهام والوثائق والاجتماعات والأدوات المتصلة كما يراها البشر، "
            "يُشغّلون سير العمل على مدار الساعة ضمن صلاحيات الشركة وقواعد الحوكمة."
        ),
        "why": (
            "لماذا يهمّك: يختصر دخول الوكلاء للفرق العربية التي تعتمد ClickUp أصلاً؛ "
            "لا حاجة لبناء واجهة جديدة؛ مناسب لوكالات إدارة مشاريع تريد «وكيل تشغيل» "
            "للعميل؛ يكمّل أدوات MCP دون استبدالها؛ فرصة باقة إعداد Super Agent لقطاع "
            "محلي (عقارات، لوجستيات، تعليم)."
        ),
        "caps": (
            "القدرات الأساسية: Super Agents؛ ClickUp Workspace؛ إسناد مهام؛ @mention؛ "
            "رسائل مباشرة؛ جداول ومحفّزات؛ سياق عبر Tasks وDocs وChat؛ صلاحيات؛ "
            "تشغيل مستمر؛ إطلاق ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل تشغيل ClickUp» لعميل خليجي أو مصري — تصميم "
            "محفّزات، قوالب مهام، ودليل استخدام للفريق خلال 7–12 يومًا بـ480–3840 "
            "دولار لوكالات إنتاجية واستشارات تشغيل."
        ),
        "money_title": "💡 كيف تربح من ClickUp Super Agents Arabic؟",
        "money": [
            "<strong>إعداد Super Agent لقطاع محدد (تجارة، عقارات، دعم):</strong> 7–12 يومًا — 480–3840 دولار/عميل.",
            "<strong>صيانة محفّزات وتقارير ومراجعة صلاحيات شهريًا:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>ورشة «عامل كزميل — ليس كشات بوت» لمديري المشاريع:</strong> — 36–144 دولار/مقعد.",
            "<strong>حزمة قوالب مهام + محفّزات جاهزة لـ5 قطاعات MENA:</strong> — 52–208 دولار/تحميل.",
        ],
        "tags": ["ClickUp", "Super Agents", "Workflow", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "ThoughtSpot Spotter Agents Arabic: أربعة وكلاء للتحليلات — "
            "لوحات ونماذج بيانات وكود تضمين من جملة واحدة!"
        ),
        "lead": (
            "«محلل البيانات يقضي أسبوعًا على لوحة بينما المدير ينتظر إجابة واحدة». "
            "في 10 ديسمبر 2025، أعلنت <strong>ThoughtSpot</strong> عن جناح "
            "<strong>ThoughtSpot Spotter Agents Arabic</strong>: أربعة وكلاء متخصصين "
            "يعملون كفريق على مسار التحليل الكامل. <strong>SpotterViz</strong> يبني "
            "لوحات Liveboard تلقائيًا (تخطيط، أسلوب، نشر) بلغة طبيعية؛ "
            "<strong>SpotterModel</strong> يولّد نماذج دلالية محكومة مع Snowflake "
            "وDatabricks وdbt؛ <strong>SpotterCode</strong> يُساعد المطوّرين في Cursor "
            "وVS Code وCopilot على تضمين التحليلات في التطبيق؛ و<strong>Spotter 3</strong> "
            "يجمع البيانات المنظّمة وغير المنظّمة (مثل Slack وSalesforce) ويُقيّم إجابته "
            "ذاتيًا قبل تسليمها. الهدف: قرارات أسرع دون انتظار طابور طلبات BI."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوق استشارات «وكلاء تحليل» للشركات العربية على "
            "Snowflake أو Databricks؛ يقلّل اعتماد الفرق على مطوري لوحات يدوية؛ فرصة "
            "تدريب محللين على SpotterViz؛ يكمّل فرق البيانات لا يستبدلهم؛ مناسب "
            "لمؤسسات تجزئة واتصالات تريد ذاتية الخدمة."
        ),
        "caps": (
            "القدرات الأساسية: SpotterViz؛ SpotterModel؛ SpotterCode؛ Spotter 3؛ "
            "Liveboard؛ نماذج دلالية؛ تضمين SDK؛ Slack وSalesforce؛ Python وتنبؤ؛ "
            "منصة تحليلات وكيلية؛ ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع Spotter» — نموذج بيانات واحد، لوحة تنفيذية، "
            "وتدريب فريق العمل خلال 10–14 يومًا بـ520–4160 دولار لشركات ناشئة ومؤسسات "
            "في الإمارات والسعودية ومصر."
        ),
        "money_title": "💡 كيف تربح من ThoughtSpot Spotter Agents Arabic؟",
        "money": [
            "<strong>نشر SpotterViz + SpotterModel لعميل واحد:</strong> 10–14 يومًا — 520–4160 دولار/مشروع.",
            "<strong>دعم نماذج ولوحات وتحسين مطالبات شهريًا:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>ورشة «من سؤال إلى لوحة في ساعة» لمحللي البيانات:</strong> — 42–168 دولار/مقعد.",
            "<strong>قوالب Liveboard قطاعية (تجزئة، اتصالات، لوجستيات):</strong> — 58–232 دولار/حزمة.",
        ],
        "tags": ["ThoughtSpot", "Spotter", "Analytics", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "AlmmaGPT Marketplace Arabic: بِع وكيلك الجاهز — "
            "تسعيرك أنت و50٪ من رسوم كل من يحيله إياك!"
        ),
        "lead": (
            "«بنيت وكيل دعم بالإسبانية لكن لا أحد يعرفه خارج دائرتي». في 23 سبتمبر 2025 "
            "وضمن تحديثات مستمرة حتى نهاية العام، وسّعت <strong>AlmmaGPT</strong> منصة "
            "<strong>AlmmaGPT Marketplace Arabic</strong>: سوق لبيع الوكلاء والحلول "
            "الذكية التي تبنيها على أدوات Almma — تسمّي المنتج، تضع السعر، تُرسل "
            "للمراجعة، ويشتريه مستخدم آخر ويُشغّله فورًا. بالتوازي، برنامج "
            "<strong>Refer and Earn</strong> يمنحك <strong>50٪</strong> من كل رسوم "
            "يولّدها من سجّل عبر رابطك — دخل متكرر طالما يستخدمون المنصة. مع "
            "إضافة عشرات النماذج الجديدة، أصبحت Almma نظامًا بيئيًا: بناء، شراء، "
            "بيع، وإحالة — وليس مجرد واجهة محادثة."
        ),
        "why": (
            "لماذا يهمّك: يُمكّن المستشارين العرب من تغليف خبرة قطاعية (عقارات، "
            "تمويل، تعليم) كوكلاء معروضة؛ الإحالة تناسب مجتمعات تليجرام ولينكدإن؛ "
            "لا تحتاج بناء ماركت بليس من الصفر؛ يجمع الربح من المنتج والشبكة؛ "
            "مناسب لمن لديه وكلاء تجريبية على منصات متعددة ويريد قناة بيع واحدة."
        ),
        "caps": (
            "القدرات الأساسية: Marketplace؛ تسعير مرن؛ نشر وكيل؛ Refer and Earn 50٪؛ "
            "نماذج متعددة؛ اكتشاف مستخدمين؛ حلول جاهزة؛ نظام بيئي؛ سبتمبر–ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «تغليف وكيل للبيع على Almma» — وصف تسويقي، تسعير، "
            "صفحة عرض، وخطة إحالة خلال 5–8 أيام بـ400–3200 دولار لصناع محتوى تقني "
            "ومستشارين مستقلين في المغرب والأردن ولبنان."
        ),
        "money_title": "💡 كيف تربح من AlmmaGPT Marketplace Arabic؟",
        "money": [
            "<strong>تغليف ونشر 3 وكلاء قطاعية على Marketplace:</strong> 5–8 أيام — 400–3200 دولار/عميل.",
            "<strong>إدارة أسعار وتحديثات وكلاء + تقارير مبيعات شهرية:</strong> — 100–400 دولار/عميل/شهر.",
            "<strong>برنامج إحالة مُدار لمجتمع تقني (تليجرام/ديسكورد):</strong> — عمولة 15–25٪ من الإيراد المُحال.",
            "<strong>قوالب أوصاف وأسعار لوكلاء دعم وتوليد عملاء محليين:</strong> — 46–184 دولار/حزمة.",
        ],
        "tags": ["AlmmaGPT", "Marketplace", "Referrals", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Sentient GRID Arabic: شبكة وكلاء مفتوحة — "
            "اكتشاف، تركيب مهام، ومكافآت للبنّائين عند التفاعل!"
        ),
        "lead": (
            "«سوق الوكلاء مغلق على عمالقة التقنية — وأين مكافأة من يبني أداة مفتوحة؟». "
            "في 15 أغسطس 2025 مع توسع مستمر حتى ديسمبر، أطلقت <strong>Sentient Foundation</strong> "
            "<strong>Sentient GRID Arabic</strong>: «شبكة ذكاء» تتيح للمطوّرين نشر وكلاءهم "
            "ونماذجهم ومصادر بياناتهم والتنسيق عبر بيئات حقيقية — بشفافية ومسارات ربح. "
            "عند الإطلاق: أكثر من أربعين وكيلًا متخصصًا، خمسون مصدر بيانات، وأكثر من عشرة "
            "نماذج، مع وكلاء على Base وBNB وPolygon وغيرها. المستخدمون يكتشفون ويستدعون "
            "ويركّبون الوكلاء عبر <strong>Sentient Chat</strong>؛ البنّائون يكسبون مكافآت "
            "رمزية عندما يتفاعل المستخدمون ويُخصّصون وكلاءهم المفضّلين — حلقة تغذية "
            "راجعة بين الجودة والظهور والتمويل."
        ),
        "why": (
            "لماذا يهمّك: بديل مفتوح لمتاجر الوكلاء المملوكة؛ يدعم التركيب بين وكلاء "
            "متعددين لمهام معقدة؛ فرصة للمطوّر العربي نشر أداة بحث أو بيانات محلية؛ "
            "يتماشى مع اقتصاد الوكلاء وblockchain دون إجبارك على بناء سلسلة كاملة؛ "
            "مناسب لمن يبني على Exa أو أدوات بحث ويريد توزيعًا عالميًا."
        ),
        "caps": (
            "القدرات الأساسية: GRID؛ Sentient Chat؛ وكلاء مفتوحة؛ مصادر بيانات؛ نماذج؛ "
            "تركيب مهام؛ مكافآت رمزية؛ stake؛ سلاسل متعددة؛ شفافية؛ أغسطس–ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل GRID قطاعي» — تكامل بيانات محلية، وصف عربي–إنجليزي، "
            "واستراتيجية ظهور على الشبكة خلال 8–13 يومًا بـ440–3520 دولار لفرق بيانات "
            "وناشئي Web3 في الخليج."
        ),
        "money_title": "💡 كيف تربح من Sentient GRID Arabic؟",
        "money": [
            "<strong>نشر وكيل على GRID مع تكامل بيانات قطاعية:</strong> 8–13 يومًا — 440–3520 دولار/عميل.",
            "<strong>صيانة وكيل وتحسين وصف ومراقبة تفاعل شهريًا:</strong> — 110–440 دولار/عميل/شهر.",
            "<strong>ورشة «من أداة إلى وكيل قابل للاكتشاف» للمطوّرين:</strong> — 38–152 دولار/مقعد.",
            "<strong>دليل تركيب وكلاء GRID لمهام بحث وتجارة إلكترونية:</strong> — 50–200 دولار/تحميل.",
        ],
        "tags": ["Sentient", "GRID", "Open Agents", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 16 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 16 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 16 ديسمبر 2026 — 12 منتصف الليل (UTC)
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