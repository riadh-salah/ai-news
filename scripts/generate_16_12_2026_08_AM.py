#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 350-16-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 350
FILE_STEM = f"{EDITION_NUM}-16-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AppZen AI Agent Studio Arabic · Blueshift Compass Launchpad Arabic · "
    "Pallet Parallel Agents Arabic · Fulcrum Lunette Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من AppZen AI Agent Studio Arabic الذي يُحوّل إجراءات التشغيل في المالية إلى "
    "زملاء رقميين يُنجزون السفر والمصروفات والحسابات الدائنة في دقائق لا أشهر "
    "تعهيد، إلى Blueshift Compass & Launchpad Arabic حيث يكتشف الوكيل فرص إيراد "
    "مُهمَلة ويُطلق حملات متعددة القنوات من محادثة واحدة، ومن Pallet Parallel Agents "
    "Arabic الذي يُشغّل عروض الشحن والتفاوض مع الناقلين بالتوازي ليُوفّر عشرة "
    "أضعاف الإنتاجية، إلى Fulcrum Lunette Arabic ووكلاء مدقّقين يُعيدون تشغيل "
    "بيئة الاختبار ليكشفوا لماذا يفشل وكيلك — أربع قصص صباحية في 16 ديسمبر 2026 "
    "لمن يريد أدوات عالمية ودخلًا يستيقظ مع أول فنجان قهوة!"
)

HERO_SUB = (
    "صباح المستشارين وقادة العمليات: اليوم نربط المالية المؤسسية، وتسويق النمو، "
    "ولوجستيات الشحن، وهندسة جودة الوكلاء — أربع أخبار عالمية بأسلوب عربي جذّاب، "
    "مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى عرض خدمة قبل اجتماع العميل الأول."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "AppZen AI Agent Studio Arabic: من إجراء التشغيل إلى زميل رقمي — "
            "استبدال التعهيد بأتمتة المالية في أقل من خمس دقائق!"
        ),
        "lead": (
            "«فريق التعهيد يُكلفنا آلاف الساعات — والوكيل لا يزال عرضًا تجريبيًا». "
            "في 15 ديسمبر 2025، أعلنت <strong>AppZen</strong> عن توفر "
            "<strong>AppZen AI Agent Studio Arabic</strong> بشكل عام: استوديو يُمكّن فرق "
            "المالية من تحويل <strong>إجراءات التشغيل القياسية (SOPs)</strong> إلى وكلاء "
            "جاهزين للإنتاج يعملون كزملاء رقميين. خلال إطلاق تجريبي مع عملاء أوائل، "
            "حدّدت الشركات أكثر من 100 حالة استخدام عالية التأثير في "
            "<strong>السفر والمصروفات (T&amp;E)</strong> و<strong>الحسابات الدائنة "
            "(AP)</strong>، مع توقّعات لتوفير مئات أو آلاف الساعات سنويًا لكل عميل. "
            "المستخدمون الأوائل وصفوا التجربة بأنها «بديهية بشكل مذهل» وأن إنشاء وكيل "
            "يستغرق أقل من خمس دقائق — دون الحاجة لبرمجة معقّدة."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوقًا ضخمًا لاستشاريي المالية في الخليج ومصر والمغرب؛ "
            "مناسب لوكالات تُبيع «استبدال BPO» لشركات متوسطة؛ يقلّل تكاليف التشغيل "
            "بنسب تُقترب من 50٪ وفق شهادات القطاع؛ يكمّل من يبني وكلاء عامة لكن يحتاج "
            "قوالب جاهزة للامتثال المالي؛ فرصة عقود تنفيذ + مراقبة شهرية متكررة."
        ),
        "caps": (
            "القدرات الأساسية: بناء وكلاء من SOPs؛ تشغيل تلقائي لمهام T&amp;E وAP؛ "
            "زملاء رقميون قابلة للتحكم؛ إطلاق عام ديسمبر 2025؛ تكامل مع منصة AppZen "
            "الحالية؛ مناسب للمؤسسات التي تستخدم تعهيدًا خارجيًا أو فرقًا داخلية "
            "مُثقَلة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «ثلاثة وكلاء مالية» — فواتير موردين، مطابقة "
            "مصروفات سفر، ومتابعة موافقات خلال 14–21 يومًا بـ780–6240 دولار لشركات "
            "لوجستيات وتجزئة في المنطقة."
        ),
        "money_title": "💡 كيف تربح من AppZen AI Agent Studio Arabic؟",
        "money": [
            "<strong>تصميم وتشغيل 2–4 وكلاء مالية من SOPs العميل:</strong> 14–21 يومًا — 780–6240 دولار/عميل.",
            "<strong>مراجعة أداء الوكلاء وضبط السياسات شهريًا:</strong> — 195–780 دولار/عميل/شهر.",
            "<strong>ورشة «من التعهيد إلى الزميل الرقمي» لمديري المالية:</strong> — 46–184 دولار/مقعد.",
            "<strong>قوالب SOP جاهزة لقطاعين (تجزئة، خدمات):</strong> — 55–220 دولار/قطاع.",
        ],
        "tags": ["AppZen", "Finance", "AI Agents", "BPO", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Blueshift Compass & Launchpad Arabic: محرك نمو + منصة إطلاق حملات — "
            "من البيانات إلى إيراد بمحادثة واحدة!"
        ),
        "lead": (
            "«لوحة التحليلات ممتلئة — لكن الحملة التالية ستنتظر أسبوعًا». في 15 ديسمبر "
            "2025، أعلنت <strong>Blueshift</strong> عن جيل جديد من الوكلاء: "
            "<strong>Blueshift Compass & Launchpad Arabic</strong> ضمن منصة "
            "<strong>Customer AI</strong>. <strong>Compass</strong> يمسح سلوك العملاء "
            "باستمرار لاكتشاف جماهير مُهمَلة، وتوقّع أفكار الحملات ذات العائد المتوقع، "
            "واقتراح تحسينات قابلة للقياس. <strong>Launchpad</strong> يحوّل الفكرة إلى "
            "رحلة متعددة القنوات كاملة: جماهير، رسائل، محتوى ديناميكي، ومنطق معقّد — "
            "بمجرد أن يصف المسوّق ما يريد تحقيقه. الهدف: تقليل الاحتكاك التشغيلي "
            "وإعادة الوقت للإبداع والاستراتيجية."
        ),
        "why": (
            "لماذا يهمّك: موجة قوية لوكالات التسويق الرقمي العربية؛ يختصر أيام بناء "
            "الحملات إلى ساعات؛ يُثبت ROI أمام العميل عبر فرص مُقترَحة من البيانات؛ "
            "مناسب لعلامات تجارة إلكترونية واتصالات وبنوك تستخدم Blueshift؛ فرصة "
            "باقة «اكتشاف + إطلاق» ربع سنوية."
        ),
        "caps": (
            "القدرات الأساسية: Compass لاكتشاف الإيراد؛ Launchpad لبناء الحملات؛ "
            "محادثة طبيعية؛ تخصيص على نطاق واسع؛ رحلات متعددة القنوات؛ إطلاق انتقائي "
            "للعملاء ثم توفر عام الربيع 2026؛ جزء من مجموعة Blueshift Customer AI."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «شهر نمو بالوكلاء» — إعداد Compass لعميل تجارة "
            "إلكترونية خليجية + حملتان عبر Launchpad خلال 10–16 يومًا بـ640–5120 دولار."
        ),
        "money_title": "💡 كيف تربح من Blueshift Compass & Launchpad Arabic؟",
        "money": [
            "<strong>إعداد Compass وLaunchpad لعلامة تجارية واحدة:</strong> 10–16 يومًا — 640–5120 دولار/عميل.",
            "<strong>دورة فرص حملات شهرية + تحسين الأداء:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>ورشة «مسوّق يقود وكيل النمو» للفرق العربية:</strong> — 42–168 دولار/مقعد.",
            "<strong>مكتبة prompts جاهزة لـ4 قطاعات MENA:</strong> — 48–192 دولار/تحميل.",
        ],
        "tags": ["Blueshift", "Marketing", "Customer AI", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Pallet Parallel Agents Arabic: تنفيذ شحن متوازٍ — عروض أسعار وتفاوض "
            "وتتبّع بعشرة أضعاف الإنتاجية!"
        ),
        "lead": (
            "«بريد واحد فيه عشر شحنات — والفريق يتنقل بين جداول وبوابات ناقلين». في 15 "
            "ديسمبر 2025، أعلنت <strong>Pallet</strong> عن "
            "<strong>Pallet Parallel Agents Arabic</strong>: أتمتة شحن تُنفّذ العطاءات "
            "والشحنات والتتبع والمراسلات <strong>بالتوازي</strong> لا تسلسليًا. عند ورود "
            "طلب شحنة، تُحلّل نماذج مُخصّصة للشحن رسائل البريد وملفات PDF وتُستخرج "
            "البيانات إلى نظام إدارة النقل (TMS)، ثم تُطلَق عمال ذكاء متخصصون "
            "للتفاوض مع عدة ناقلين في آنٍ واحد — مع دمج النتائج في جدول مقارنة جاهز. "
            "عملاء يستخدمون الوكلاء لعروض النقل يُبلّغون عن تخفيض يصل إلى "
            "<strong>10٪</strong> في تكلفة الشحن، مع إنتاجية أعلى بكثير ومراجعة بشرية "
            "للحقول منخفضة الثقة فقط (حوالي 5٪ من الحالات)."
        ),
        "why": (
            "لماذا يهمّك: قطاع لوجستيات ضخم في المنطقة العربية؛ يفتح استشارات لشركات "
            "3PL ومستوردين؛ يُبرز قيمة «التنفيذ المتوازي» كمنتج مستقل عن شات بوت؛ "
            "يتكامل مع TMS وWMS وبوابات الناقلين؛ عقود بناءً على توفير التكلفة."
        ),
        "caps": (
            "القدرات الأساسية: معالجة متوازية للشحنات؛ عروض أسعار آلية عبر البريد؛ "
            "تفاوض سياقي مع الناقلين؛ استخراج BOL والفواتير؛ تتبّع موحّد؛ تزامن "
            "فوري مع TMS؛ تسجيل ثقة على مستوى الحقل؛ مراجعة بشرية انتقائية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «مسار عرض سعر متوازٍ» لشركة نقل أو 3PL في دبي أو "
            "الرياض خلال 12–18 يومًا بـ720–5760 دولار مع مقياس أداء أسبوعي للعميل."
        ),
        "money_title": "💡 كيف تربح من Pallet Parallel Agents Arabic؟",
        "money": [
            "<strong>تكامل Parallel Agents مع TMS/البريد للعميل الأول:</strong> 12–18 يومًا — 720–5760 دولار.",
            "<strong>مراقبة دقة الاستخراج وتدريب الناقلين شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>ورشة «لوجستيات متوازية — ليس بوت دردشة» لمديري العمليات:</strong> — 40–160 دولار/مقعد.",
            "<strong>قائمة تحقق جاهزة لعروض الشحن متعددة الوجهات:</strong> — 45–180 دولار.",
        ],
        "tags": ["Pallet", "Freight", "Logistics", "Parallel AI", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Fulcrum Lunette Arabic: وكلاء مدقّقون يُعيدون تشغيل بيئتك — "
            "لماذا يفشل وكيلك حقًا؟"
        ),
        "lead": (
            "«الوكيل نجح في العرض التجريبي — وفشل في الإنتاج، ولا أحد يعرف السبب». في 15 "
            "ديسمبر 2025، أطلقت <strong>Fulcrum</strong> منصة "
            "<strong>Fulcrum Lunette Arabic</strong>: نظام يستخدم <strong>وكلاء "
            "محققين</strong> لمراجعة وكلاءك واختباراتك (evals) والبيئات التي يعملون "
            "فيها. المحقق يقرأ مسار التنفيذ، يُشغّل أوامرًا في نفس بيئة الاختبار لاختبار "
            "فرضيات، ويُنتج أدلة (مخرجات أوامر، محتوى ملفات، نتائج اختبارات) يُتحقق "
            "منها مدقّقون مستقلون — لا تخمين من نص طويل منخفض الإشارة. المنصة تُجيب: "
            "هل هناك خطأ في الاختبار نفسه؟ ما أنماط الفشل المتكررة؟ هل بيانات الإنتاج "
            "تختلف عن الاختبار؟ الفريق استخدم Lunette لاكتشاف مهام غير قابلة للحل حتى "
            "في معايير مرجعية مشهورة — درس لمن يبيع وكيلًا بسعر مرتفع دون تدقيق."
        ),
        "why": (
            "لماذا يهمّك: طلب متزايد على «ضمان الجودة للوكلاء» في السوق العربي؛ "
            "مناسب لاستوديوهات تبني وكلاء لمؤسسات؛ يقلّل نزاعات العملاء بعد التسليم؛ "
            "يفتح خدمة تدقيق قبل الإطلاق؛ يكمّل المطوّرين لا يستبدلهم."
        ),
        "caps": (
            "القدرات الأساسية: وكلاء محققون؛ إعادة دخول بيئة الاختبار؛ تجارب مُتحقَّق "
            "منها؛ فلترة جودة للنتائج؛ واجهة استكشاف + محادثة؛ مناسب لتحليل evals "
            "وأنماط الإنتاج؛ إطلاق ديسمبر 2025."
        ),
        "creators": (
            "للمبدعين العرب: عرض «تدقيق Lunette قبل Go-Live» — تحليل 20–40 مسارًا "
            "فاشلًا ولوحة أسباب جذرية خلال 7–11 يومًا بـ550–4400 دولار لشركات ناشئة "
            "تبيع وكلاء B2B."
        ),
        "money_title": "💡 كيف تربح من Fulcrum Lunette Arabic؟",
        "money": [
            "<strong>تدقيق evals ومسارات فاشلة قبل إطلاق المنتج:</strong> 7–11 يومًا — 550–4400 دولار/مشروع.",
            "<strong>مراجعة شهرية لأنماط الفشل في الإنتاج:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>ورشة «هندسة اختبار الوكلاء — أدلة لا انطباعات»:</strong> — 44–176 دولار/مقعد.",
            "<strong>قالب مواصفات تحقيق (investigation spec) لثلاثة أنواع وكلاء:</strong> — 50–200 دولار.",
        ],
        "tags": ["Fulcrum", "Lunette", "Agent QA", "Evals", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 16 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 16 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 16 ديسمبر 2026 — 08 صباحاً (UTC)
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