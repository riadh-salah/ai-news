#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 392-30-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 392
FILE_STEM = f"{EDITION_NUM}-30-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Cosmon Argus Arabic · Hindsight Flywheel Arabic · "
    "OpenAI Dots in Meetings Arabic · NVIDIA NOCA Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Cosmon Argus Arabic وكيل هندسة الأجهزة الذي يبني نماذج CAD بارامترية ويشغّل محاكاة متعددة الفيزياء عبر Solidworks وAnsys في مسار واحد، إلى Hindsight Flywheel Arabic فرق وكلاء مفتوحة المصدر تملك هدفًا تجاريًا وتتعلّم من نتائجها أسبوعًا بعد أسبوع، ومن OpenAI Dots in Meetings Arabic حيث يُنسَخ الاجتماع من صوت جهازك ويجيب على أسئلتك الخاصة أثناء الحديث ثم يُسلّم ملخصًا ومهامًا، إلى NVIDIA NOCA Arabic وكيل حاسوب مفتوح المصدر لأتمتة آمنة على سطح المكتب — أربع قصص صباحية في 30 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء بداية اليوم!"
)

HERO_SUB = (
    "صباح المهندسين وروّاد الأعمال ومشغّلي الوكلاء: تصميم ميكانيكي من وصف نصي، وفريق ذكاء اصطناعي يُخطّط ويُقيس ويُعدّل الخطة دون أن تبدأ من الصفر كل صباح، واجتماعات بلا دفتر ملاحظات يدوي، وأتمتة حاسوب تحترم الحوكمة. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Cosmon Argus Arabic: وكيل هندسة الأجهزة من CAD إلى محاكاة "
            "— Solidworks وNX وAnsys في مسار ذكاء واحد!"
        ),
        "lead": (
            "«المهندس يقضي أسبوعًا بين الرسم والمحاكاة والمراجعة — والعميل "
            "ينتظر رقمًا واحدًا». في 29 ديسمبر 2026، أطلقت شركة "
            "<strong>Cosmon</strong> <strong>Cosmon Argus Arabic</strong>، وكيل "
            "ذكاء اصطناعي لهندسة الأجهزة: يولّد نماذج <strong>CAD</strong> "
            "بارامترية، يشغّل محاكاة <strong>متعددة الفيزياء</strong>، ينتج "
            "رسومات تقنية، ويجري مراجعات تصميم عبر تكامل مع "
            "<strong>Solidworks</strong> و<strong>Siemens NX</strong> و"
            "<strong>Catia</strong> و<strong>Creo</strong> و<strong>Ansys</strong> "
            "و<strong>Comsol Multiphysics</strong>. تُحفظ الإجراءات المتكررة "
            "كمهارات — مثل تطبيق التسامحات على معيار — وتُشغَّل سير عمل جاهز "
            "لتكديس التسامحات وإنشاء الرسومات. تجربة مجانية على موقع الشركة؛ "
            "واجهة <strong>Hub</strong> الموحّدة متوقعة أوائل 2027. لمكاتب "
            "الهندسة العربية: وكيل واحد عبر أدوات متعددة بدل نسخ يدوي بين البرامج."
        ),
        "why": (
            "لماذا يهمّك: يختصر دورة التصميم الصناعي؛ يقلّل أخطاء النقل بين "
            "البرامج؛ يفتح خدمات استشارية عالية القيمة للمصانع الإقليمية؛ يتماشى "
            "مع موجة وكلاء التصميم الميكانيكي؛ لا يستبدل مهندس التوقيع النهائي."
        ),
        "caps": (
            "القدرات الأساسية: Argus؛ Cosmon؛ CAD بارامتري؛ محاكاة؛ Solidworks؛ "
            "NX؛ Ansys؛ مهارات مخصّصة؛ 29 ديسمبر 2026؛ Hub قريبًا؛ مراجعة تصميم؛ "
            "هندسة ميكانيكية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «تسريع تصميم قطعة ميكانيكية بالوكيل» — أسبوع "
            "بـ1800–7200 دولار لورش ومصانع صغيرة."
        ),
        "money_title": "💡 كيف تربح من Cosmon Argus Arabic؟",
        "money": [
            "<strong>تطبيق Argus على مشروع CAD قائم مع تدريب الفريق:</strong> 5–10 أيام — 1800–7200 دولار/مشروع.",
            "<strong>اشتراك شهري: صيانة مهارات الوكيل ومراجعة تصاميم:</strong> — 420–1680 دولار/شهر.",
            "<strong>مكتبة 10 سير عمل هندسة جاهزة بالعربية:</strong> — 55–220 دولار.",
            "<strong>ورشة «من الفكرة إلى رسومة معتمدة بالوكيل»:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["Cosmon", "Argus", "CAD", "Engineering", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Hindsight Flywheel Arabic: فرق وكلاء مفتوحة المصدر تملك الهدف "
            "— تخطّط وتقيس وتتعلّم من أخطائها لأسابيع!"
        ),
        "lead": (
            "«أنشأت خمسة وكلاء لكن لا أحد يحفظ ما نجح الأسبوع الماضي». في 29 "
            "ديسمبر 2026، أطلقت <strong>Hindsight</strong> نظام "
            "<strong>Hindsight Flywheel Arabic</strong> مفتوح المصدر: فريق "
            "وكلاء يملك <strong>نتيجة تجارية</strong> — مثل عشر اجتماعات مبيعات "
            "مؤهّلة أسبوعيًا أو الرد على كل تذكرة دعم ضمن المهلة — يكتب خطة، "
            "ينفّذ، يقيس، ويُعدّل الخطة لأسابيع. يعمل على ذاكرة "
            "<strong>Hindsight</strong> المفتوحة: كل قراءة للمؤشر تُسجَّل كحقيقة "
            "لا تُحذف، والتصحيح حقيقة جديدة. القائد يقترح نجمة شمالية وتوظيف "
            "وكلاء فرعيين بعد موافقتك؛ صندوق الوارد يجمع المسودات والأسئلة؛ "
            "صلاحيات الأدوات <strong>allow</strong> أو <strong>ask</strong> أو "
            "<strong>off</strong>؛ حدود تكلفة وتشغيل لكل وكيل. الكتالوج يضم "
            "16 فريقًا جاهزًا في التسويق والمبيعات والدعم والبحث."
        ),
        "why": (
            "لماذا يهمّك: يحوّل الوكلاء من مهام عشوائية إلى ملكية نتيجة؛ الذاكرة "
            "تمنع إعادة الأخطاء؛ مفتوح المصدر يقلّل الاعتماد على بائع واحد؛ "
            "مناسب لوكالات عربية تُدير عدة عملاء؛ يتطلب حوكمة واضحة منك."
        ),
        "caps": (
            "القدرات الأساسية: Flywheel؛ Hindsight؛ مفتوح المصدر؛ نجمة شمالية؛ "
            "قياس وحقائق؛ كتالوج 16 فريقًا؛ موافقات؛ حدود تكلفة؛ 29 ديسمبر 2026؛ "
            "تسويق ومبيعات ودعم."
        ),
        "creators": (
            "للمبدعين العرب: تثبيت فريق Flywheel لعميل بغرض مبيعات أو دعم — "
            "10–14 يومًا بـ2200–8800 دولار."
        ),
        "money_title": "💡 كيف تربح من Hindsight Flywheel Arabic؟",
        "money": [
            "<strong>نشر فريق Flywheel مخصّص لنتيجة عميل (مبيعات أو دعم):</strong> 10–14 يومًا — 2200–8800 دولار/عميل.",
            "<strong>اشتراك شهري: إدارة الذاكرة والموافقات وضبط المؤشرات:</strong> — 480–1920 دولار/شهر.",
            "<strong>دليل عربي «16 فريقًا من الكتالوج — أيّها لعملك؟»:</strong> — 50–200 دولار.",
            "<strong>ورشة «امتلك النتيجة لا المهمة الواحدة»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Hindsight", "Flywheel", "Open Source", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "OpenAI Dots in Meetings Arabic: نقطة واحدة تُنسخ الاجتماع "
            "— أسئلة خاصة أثناء الحديث وملخص ومهام عند الانتهاء!"
        ),
        "lead": (
            "«خرجت من الاجتماع ولا أتذكر من وافق على الميزانية». في 22 ديسمبر "
            "2026، أطلقت <strong>OpenAI</strong> ميزة <strong>OpenAI Dots in "
            "Meetings Arabic</strong> لمشتركي <strong>Business</strong> و"
            "<strong>Enterprise</strong> المؤهّلين في تطبيق <strong>Mac</strong>: "
            "بموافقة الجميع، <strong>Dot</strong> يُنسخ الاجتماع من صوت "
            "حاسوبك، يجيب على أسئلتك <strong>الخاصة</strong> أثناء الحديث دون "
            "إزعاج المشاركين، ويُسلّم ملاحظات و<strong>بنود مهام</strong> بعد "
            "الانتهاء. يكمّل عائلة <strong>Dots</strong> الاستباقية لا يستبدلها؛ "
            "الحوكمة والموافقة الصريحة أمامية. للشركات العربية عن بُعد: مدير "
            "مشاريع افتراضي يحضر كل اجتماع عميل ويُلخّص بالعربية."
        ),
        "why": (
            "لماذا يهمّك: يقلّل فقدان القرارات؛ يُسرّع المتابعة بعد الاجتماعات؛ "
            "يمنح قيمة واضحة لخطط Business؛ يتطلّب ثقافة موافقة شفافة؛ مناسب "
            "للمؤسسات التي تُدير فرقًا موزّعة."
        ),
        "caps": (
            "القدرات الأساسية: Dots في الاجتماعات؛ OpenAI؛ Mac؛ Business وEnterprise؛ "
            "نسخ صوت الحاسوب؛ أسئلة خاصة؛ ملخص ومهام؛ 22 ديسمبر 2026؛ موافقة "
            "المشاركين؛ Dot."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «تشغيل Dots للاجتماعات + قالب متابعة عربي» — "
            "3–5 أيام بـ900–3600 دولار لكل شركة."
        ),
        "money_title": "💡 كيف تربح من OpenAI Dots in Meetings Arabic؟",
        "money": [
            "<strong>إعداد Dots للاجتماعات وسياسة موافقة للفريق:</strong> 3–5 أيام — 900–3600 دولار/شركة.",
            "<strong>اشتراك شهري: مراجعة ملخصات وربط المهام بأدوات المشروع:</strong> — 320–1280 دولار/شهر.",
            "<strong>قالب 8 أنواع اجتماعات (مبيعات، تقنية، مجلس) بالعربية:</strong> — 45–180 دولار.",
            "<strong>ورشة «اجتماع بلا دفتر — بلا نسيان»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "Dots", "Meetings", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "NVIDIA NOCA Arabic: وكيل حاسوب مفتوح المصدر "
            "— أتمتة آمنة على سطح المكتب لفرق تقنية المعلومات!"
        ),
        "lead": (
            "«الموظفون يريدون أتمتة — وأمن المعلومات يريد سجلات وحدودًا». في 29 "
            "ديسمبر 2026، أعلنت <strong>NVIDIA</strong> عن <strong>NVIDIA NOCA "
            "Arabic</strong> (<strong>NVIDIA Open Computer Agent</strong>): وكيل "
            "ذكاء اصطناعي <strong>مفتوح المصدر</strong> لأتمتة الحاسوب بطريقة "
            "قابلة للحوكمة، صُمّم لبيئات تتطلّب ضبط الصلاحيات والمراجعة. يُكمّل "
            "مسار NVIDIA في الوكلاء المحليين والسحابيين؛ مناسب لفرق تقنية "
            "المعلومات التي تختبر أتمتة المكتب قبل التوسيع. للمبدعين العرب: "
            "ابنِ حزمة «وكيل مكتب مُدار» للشركات الصغيرة مع سياسات واضحة "
            "وتدريب موظفين."
        ),
        "why": (
            "لماذا يهمّك: مفتوح المصدر يقلّل حبس البيانات؛ تركيز على الأتمتة "
            "الآمنة يُسرّع اعتماد المؤسسات؛ منافسة مباشرة لأدوات التحكم "
            "بالحاسوب؛ يتطلّب بنية ومراقبة؛ لا يعفى من سياسات الشركة."
        ),
        "caps": (
            "القدرات الأساسية: NOCA؛ NVIDIA؛ مفتوح المصدر؛ أتمتة حاسوب؛ حوكمة؛ "
            "29 ديسمبر 2026؛ وكيل مكتب؛ تقنية معلومات؛ أتمتة آمنة."
        ),
        "creators": (
            "للمبدعين العرب: نشر NOCA داخليًا مع دليل سياسات — 5–8 أيام "
            "بـ1500–6000 دولار."
        ),
        "money_title": "💡 كيف تربح من NVIDIA NOCA Arabic؟",
        "money": [
            "<strong>نشر NOCA داخلي مع سياسات أتمتة ومراجعة:</strong> 5–8 أيام — 1500–6000 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة سجلات الوكيل وتحديث المهارات:</strong> — 380–1520 دولار/شهر.",
            "<strong>دليل «10 مهام مكتب آمنة للوكيل» بالعربية:</strong> — 50–200 دولار.",
            "<strong>ورشة أتمتة مكتب للمديرين التقنيين:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["NVIDIA", "NOCA", "Open Source", "Automation", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 30 ديسمبر 2026 | 8 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 30 ديسمبر 2026</span>
        <span>☀️ 8 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 30 ديسمبر 2026 — 8 صباحًا (UTC)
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
    if len(data) > 1 and data[1:2] == b"\x00":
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