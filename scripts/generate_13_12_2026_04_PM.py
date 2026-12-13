#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 342-13-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 342
FILE_STEM = f"{EDITION_NUM}-13-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AWS Security Agent Arabic · AWS DevOps Agent Arabic · "
    "SecurityPal Concierge Agents Arabic · iOPEX Command Agents Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من AWS Security Agent Arabic المهندس الأمني الافتراضي الذي يفرض معاييرك على التصميم "
    "ومراجعة الشيفرة واختبار الاختراق، إلى AWS DevOps Agent Arabic عضو فريق العمليات "
    "الذي يستجيب للحوادث ويكشف السبب الجذري ويمنع تكرارها، ومن SecurityPal Concierge Agents "
    "Arabic بدايةً مع «ليبي» أمينة المعرفة لاستبيانات الأمن والامتثال بسرعة الآلة وضبط "
    "بشري عند الحساسية، إلى iOPEX Command Agents Arabic المبنية في استوديو وكيلي للمؤسسات "
    "وفق أكثر من 450 وكيلًا في الإنتاج — أربع قصص مسائية في 13 ديسمبر 2026 لمن يريد "
    "دخلًا من أمن التطوير وموثوقية الأنظمة وضمان المبيعات وتشغيل ذاتي يُقاس بالنتائج!"
)

HERO_SUB = (
    "مساء المستشارين وقادة العمليات: الوكيل لم يعد يكتب فقط — بل يمرّر مراجعة أمن، "
    "يملأ استبيان العميل، ويغلق حادثة قبل أن يهدّد الإيراد. من يبيع «حزمة امتثال وكيلية» "
    "أو «فرقة حوادث بالذكاء» أو «أتمتة استبيانات المؤسسة» يملك ثلاثة عروض جاهزة قبل "
    "نهاية الأسبوع. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — لغة عربية تُشعل الطموح "
    "وأرقام واقعية يمكن وضعها في عرض السعر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "AWS Security Agent Arabic: مهندس أمن افتراضي طوال دورة التطوير — "
            "معاييرك مرة واحدة ومراجعة تلقائية على كل تصميم ودمج!"
        ),
        "lead": (
            "«الثغرة تظهر في الإنتاج لأن قائمة التحقق العامة لا تعرف سياسة شركتنا». "
            "في 2 ديسمبر 2025، ضمن إعلان <strong>AWS</strong> عن وكلاء الحدود الجديدة "
            "(Frontier agents)، كشفت الشركة عن <strong>AWS Security Agent Arabic</strong>: "
            "مهندس أمن افتراضي يُضمّن الخبرة الأمنية في تصميم التطبيقات ومراجعات الشيفرة "
            "واختبار الاختراق. تُعرّف معايير الأمن التنظيمية مرة واحدة، فيراجع الوكيل "
            "وثائق التصميم ويقارن طلبات الدمج بالثغرات الشائعة والمتطلبات الداخلية — "
            "لا قوائم عامة بلا سياق، بل مخاطر تهمّ عملك فعلًا. الهدف: تقليل ما يصل "
            "إلى الإنتاج من أخطاء قابلة للاستغلال مع إبقاء البشر على القرارات الحساسة "
            "والتفسير السياسي الدقيق."
        ),
        "why": (
            "لماذا يهمّك: طلب متزايد في البنوك والتقنية المالية العربية على «أمن بلا "
            "توسيع فريق ثابت»؛ فرصة استشارة تغليف سياسة أمن ثم ربطها بالوكيل؛ مناسب "
            "لوكالات برمجيات تخدم عملاء متعددين بسياسات مختلفة؛ يكمّل بناء الوكلاء دون "
            "تكرار خبر Kiro في الإصدارات السابقة."
        ),
        "caps": (
            "القدرات الأساسية: Frontier agents؛ AWS Security Agent؛ مراجعة تصميم؛ مسح "
            "طلبات الدمج؛ معايير تنظيمية مخصّصة؛ اختبار اختراق؛ أمن دورة حياة التطوير؛ "
            "استقلالية تشغيلية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «سياسة أمن + تفعيل وكيل أمن AWS» — ورشة سياسة، "
            "ربط بالمستودعات، وتقرير جاهزية بـ640–5120 دولار + 160–640 دولار/شهر "
            "للمراجعة الدورية يخدم شركات تقنية وشركات ناشئة في الإمارات ومصر والسعودية."
        ),
        "money_title": "💡 كيف تربح من AWS Security Agent Arabic؟",
        "money": [
            "<strong>ورشة سياسة + ربط مستودعات + تقرير جاهزية:</strong> 8–18 يومًا — 640–5120 دولار/عميل.",
            "<strong>مراجعة طلبات دمج أسبوعية عبر الوكيل:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>قائمة ضوابط أمن قطاعية جاهزة للوكيل:</strong> — 48–192 دولار/قائمة.",
            "<strong>ندوة «أمن التطوير بالوكلاء» لغير خبراء الأمن:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["AWS", "Security Agent", "DevSecOps", "Frontier", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "AWS DevOps Agent Arabic: فريق عمليات افتراضي على الخط — "
            "استجابة فورية للحوادث ومعرفة تطبيقك وعلاقات المكوّنات!"
        ),
        "lead": (
            "«المنبه يصدر من الساعة الثالثة صباحًا ولا أحد يعرف أي خدمة سببت الانهيار». "
            "في نفس إطلاق ديسمبر 2025، قدّمت <strong>AWS</strong> "
            "<strong>AWS DevOps Agent Arabic</strong> كعضو افتراضي في فريق العمليات: "
            "يستجيب عند وقوع الحوادث، ويستخدم معرفة بتطبيقك وعلاقات المكوّنات لتحديد "
            "السبب الجذري، ويعمل على منع تكرار المشكلات مع تحسين الموثوقية والأداء "
            "باستمرار. من فكرة الوكلاء الحدودية: استقلالية لساعات أو أيام، وتوزيع "
            "مهام عبر وكلاء متعددين، وتوجيه نحو هدف دون تدخل مستمر. للفرق العربية "
            "التي تعمل على بنية سحابية مختلطة، هذا يقلّل متوسط زمن الحل ويحوّل "
            "المعرفة المبعثرة في الدردشات إلى سجل قابل للتعلّم."
        ),
        "why": (
            "لماذا يهمّك: فرصة عقد «حوادث كخدمة» للشركات بلا فريق ليلي كامل؛ مناسب "
            "لمزودي خدمات مُدارة؛ يُسعّر حسب تقليل وقت التعطّل لا بالساعة فقط؛ يجذب "
            "قطاعات التجارة الإلكترونية والاتصالات حيث كل دقيقة توقف مكلفة."
        ),
        "caps": (
            "القدرات الأساسية: AWS DevOps Agent؛ استجابة حوادث؛ سبب جذري؛ معرفة "
            "تطبيق؛ علاقات مكوّنات؛ منع تكرار؛ موثوقية؛ أداء؛ Frontier agents؛ تشغيل "
            "مستقل."
        ),
        "creators": (
            "للمبدعين العرب: عرض «تشغيل حوادث بالوكيل» — خريطة تبعيات، قواعد تصعيد، "
            "وتشغيل تجريبي 30 يومًا بـ720–5760 دولار + 180–720 دولار/شهر للمراقبة "
            "يخدم منصات رقمية وشركات اتصالات في قطر والكويت والأردن."
        ),
        "money_title": "💡 كيف تربح من AWS DevOps Agent Arabic؟",
        "money": [
            "<strong>خريطة تبعيات + تصعيد + تجربة 30 يومًا:</strong> 10–22 يومًا — 720–5760 دولار/عميل.",
            "<strong>مراقبة حوادث وتحسين شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>دليل تشغيل حوادث للوكلاء (قوالب Slack وPagerDuty):</strong> — 55–220 دولار/دليل.",
            "<strong>ورشة «من منبه إلى سبب جذري في ساعة»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["AWS", "DevOps Agent", "SRE", "Incidents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "SecurityPal Concierge Agents Arabic: «ليبي» وأسلافها العشرة — "
            "ضمان أمني بسرعة الآلة وخبراء بشر على مدار الساعة!"
        ),
        "lead": (
            "«عميل المؤسسة أرسل استبيانًا من 400 سؤالًا قبل أن نغلق الصفقة — والفريق "
            "غرق أسبوعًا كاملاً». في 11 ديسمبر 2025، أعلنت <strong>SecurityPal AI</strong> "
            "عن <strong>SecurityPal Concierge Agents Arabic</strong>، بدايةً بوكيل "
            "«ليبي» أمينة المعرفة، وأولى عشرة وكلاء متخصصين يعملون كامتداد لفرق الأمن "
            "والامتثال والمبيعات عبر المناطق الزمنية. يمكن التفاعل عبر Slack وTeams "
            "والبريد أو واجهة المنصة — مرونة «توظيف» زملاء آليين يديرون استبيانات "
            "الأمن، مراجعات المورّدين، مركز الثقة، وتعزيز تنبيهات مركز العمليات، "
            "ومراجعات بنود الأمان في العقود، والجاهزية للتدقيق. الردود مُؤسّسة على "
            "محتوى مُدقّق وليس على الويب المفتوح، مع مستويات استقلالية متدرّجة تشبه "
            "قيود القيادة الذاتية: أتمتة للحجم المتكرر، وبشر للتفسير الحساس. التسعير "
            "حسب الاستخدام لا بعدد المستخدمين — كل وكيل قادر نظريًا على نحو عشرة "
            "مشاريع كبيرة شهريًا مع إمكانية التوسع."
        ),
        "why": (
            "لماذا يهمّك: كل شركة عربية تبيع لعملاء أوروبيين أو أمريكيين تحتاج ضمانًا "
            "أسرع؛ فرصة إعادة بيع «إدارة استبيانات كخدمة» دون بناء منصة من الصفر؛ "
            "مناسب لوكالات امتثال ومدققي أمن معلومات؛ يقلّل اختناق المبيعات بسبب "
            "بطء الرد على طلبات الأمن."
        ),
        "caps": (
            "القدرات الأساسية: Concierge Agents؛ Libby؛ استبيانات أمن؛ TPRM؛ مركز "
            "ثقة؛ SOC؛ عقود؛ تدقيق؛ Slack وTeams؛ استخدام لا مقاعد؛ بيانات مُؤسّسة؛ "
            "خبراء بشر."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «رد استبيان خلال 72 ساعة» — إعداد مكتبة إجابات، "
            "ربط بالوكيل، ومراجعة بشرية نهائية بـ520–4160 دولار + 130–520 دولار "
            "لكل استبيان كبير يخدم شركات SaaS في لبنان والمغرب ومصر."
        ),
        "money_title": "💡 كيف تربح من SecurityPal Concierge Agents Arabic؟",
        "money": [
            "<strong>مكتبة إجابات + ربط وكيل + مراجعة بشرية:</strong> 5–14 يومًا — 520–4160 دولار/عميل.",
            "<strong>معالجة استبيان كبير (حتى 400 سؤال):</strong> — 130–520 دولار/استبيان.",
            "<strong>اشتراك شهري لصيانة المكتبة والامتثال:</strong> — 260–1040 دولار/عميل/شهر.",
            "<strong>ندوة «أغلق الصفقة دون غرق الاستبيان»:</strong> — 35–140 دولار/مقعد.",
        ],
        "tags": ["SecurityPal", "Concierge", "Compliance", "Libby", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "iOPEX Command Agents Arabic: وكلاء تشغيل جاهزون للمؤسسة — "
            "من الاستوديو إلى الإنتاج في 30–60 يومًا وأكثر من 450 وكيلًا يعملون فعلًا!"
        ),
        "lead": (
            "«لدينا عشرون فكرة أتمتة — ولا نعرف أيها يصل للإنتاج قبل نهاية الربع». "
            "في 9 ديسمبر 2025، أعلنت <strong>iOPEX Technologies</strong> عن "
            "<strong>iOPEX Command Agents Arabic</strong> ضمن بنية «الذكاء كخدمة»: وكلاء "
            "مُصمَّمون لأقسام مالية وتقنية معلومات ومبيعات وتجربة عملاء وإعلام، يدمجون "
            "ذكاء عمليات الذكاء الاصطناعي مع ضمان بشري داخل الحلقة عند الحاجة. تُبنى "
            "في <strong>Agentic AI Studio</strong> للمؤسسات: قوالب قابلة لإعادة الاستخدام، "
            "مساحات هندسة مطالبات، ضوابط بشر في الحلقة، واختبار أداء مدمج — نشر "
            "متوقع خلال 30 إلى 60 يومًا. الشركة تذكر أكثر من 450 وكيلًا في الإنتاج "
            "مع مكاسب كفاءة تصل إلى نحو 40٪ وتحسين تكلفة بنحو 15٪ في حالات الاستخدام "
            "المبكرة — أرقام يمكن استخدامها في حوار المشتري العربي الذي يريد نتائج "
            "قابلة للقياس لا عروضًا تجريبية لا نهائية."
        ),
        "why": (
            "لماذا يهمّك: فرصة شراكة تنفيذ مع عملاء كبار في الخليج وشمال أفريقيا؛ "
            "مناسب لمن يبيع «حزمة قسم واحد» (مالية أو دعم عملاء)؛ يختلف عن بناء وكيل "
            "عام بوجود قوالب قطاعية؛ يجذب مجموعات تملك عمليات مركّبة وتبحث عن تنفيذ "
            "سريع مع حوكمة."
        ),
        "caps": (
            "القدرات الأساسية: Command Agents؛ iOPEX؛ Agentic AI Studio؛ AIOps؛ "
            "بشر في الحلقة؛ قوالب؛ 30–60 يوم نشر؛ مالية؛ IT؛ مبيعات؛ CX؛ إعلام؛ "
            "450+ إنتاج."
        ),
        "creators": (
            "للمبدعين العرب: عرض «قسم واحد بالوكلاء» — اختيار حالة استخدام، نشر في "
            "الاستوديو، وقياس قبل/بعد خلال 60 يومًا بـ600–4800 دولار + 150–600 دولار/شهر "
            "للتحسين يخدم مجموعات تجزئة واتصالات في السعودية والإمارات."
        ),
        "money_title": "💡 كيف تربح من iOPEX Command Agents Arabic؟",
        "money": [
            "<strong>حالة استخدام واحدة + نشر استوديو + قياس 60 يومًا:</strong> 14–28 يومًا — 600–4800 دولار/عميل.",
            "<strong>تحسين مطالبات وأداء شهريًا:</strong> — 150–600 دولار/عميل/شهر.",
            "<strong>حزمة قوالب «قسم مالي» أو «دعم عملاء»:</strong> — 50–200 دولار/حزمة.",
            "<strong>ورشة «من فكرة إلى وكيل إنتاجي في شهرين»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["iOPEX", "Command Agents", "Enterprise", "AIOps", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 13 ديسمبر 2026 | 4 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 13 ديسمبر 2026</span>
        <span>🌆 4 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 13 ديسمبر 2026 — 4 مساءً (UTC)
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