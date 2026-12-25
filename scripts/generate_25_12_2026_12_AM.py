#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 376-25-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 376
FILE_STEM = f"{EDITION_NUM}-25-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI ChatGPT Codex Sound Arabic · Tencent Hy4.1 flash Arabic · "
    "H Hover Mac Arabic · Anthropic Claude 3D Builds Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI ChatGPT Codex Sound Arabic الذي يُحوّل وصفك إلى مؤثرات وموسيقى "
    "ومشهد صوتي طبقي داخل نفس جلسة البرمجة أو العمل، إلى Tencent Hy4.1 flash "
    "Arabic بنموذج مفتوح الوزن بسياق مليون رمز ومهارات مكتبية وتحكّم بالحاسوب، "
    "ومن H Hover Mac Arabic تطبيق مفتوح المصدر يُشغّل جهاز Mac بصوتك ونظرته للشاشة "
    "مع طبقة أذونات واضحة، إلى Anthropic Claude 3D Builds Arabic الذي يحوّل نصًا "
    "أو صورة إلى ملفات قابلة للطباعة ثلاثية الأبعاد — أربع قصص ليلية في 25 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع أول ضربات منتصف الليل!"
)

HERO_SUB = (
    "ليلة صنّاع المحتوى والمطوّرين وروّاد التجارة الإلكترونية: اليوم الصوت لم يعد "
    "ملفًا منفصلًا بل طبقة داخل الذكاء الاصطناعي، والنماذج الصينية المفتوحة تُنافس "
    "في المكتب والأتمتة، ووكلاء التحكّم بالحاسوب دخلوا منصة Mac بشفافية مفتوحة "
    "المصدر، والتصميم الصناعي أصبح جملة عربية وطابعة ثلاثية الأبعاد. أربع أخبار "
    "عالمية بأسلوب عربي يشدّ من السطر الأول، مع صندوق ذهبي لكل خبر يُحوّل الخبر "
    "إلى خطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI ChatGPT Codex Sound Arabic: وصف نصي يصبح مؤثرات وموسيقى "
            "ومشهدًا صوتيًا طبقيًا — داخل Codex ووضع Work في ChatGPT!"
        ),
        "lead": (
            "«الفيديو جاهز — لكن الصوت ما زال يأخذ يومًا كاملًا». في 23 ديسمبر 2025، "
            "أطلقت <strong>OpenAI</strong> <strong>OpenAI ChatGPT Codex Sound Arabic</strong>: "
            "توليد صوت استريو طبقي من وصف نصي داخل <strong>Codex</strong> وفي وضع "
            "<strong>Work</strong> بخطط ChatGPT المدفوعة على الويب وسطح المكتب. تصف "
            "المؤثرات والأجواء والموسيقى الآلية والكلام، وتُحدّد توقيت كل طبقة، ثم "
            "تُعدّل بجملة مثل «أخفض المطر» أو «اضف رعدًا بعد ثانيتين». نموذج مخصّص "
            "للصوت يُنتج النتيجة، مع علامة <strong>SynthID</strong> مائية غير مسموعة. "
            "القيود واضحة: لا أغاني كاملة بكلمات، لا تقليد فنان، لا استنساخ صوت، "
            "ولا تحرير ملفات مسجّلة مسبقًا — والميزة ليست في واجهة API بعد. للمبدعين "
            "العرب: بِع «حزمة صوت لديمو» في نفس جلسة بناء المنتج."
        ),
        "why": (
            "لماذا يهمّك: دمج الصوت مع البرمجة يختصر دورة النموذج الأولي للألعاب "
            "والعروض التقديمية؛ تعديل باللغة الطبيعية أسرع من استوديوهات التحرير "
            "الثقيلة؛ العلامة المائية تدعم الامتثال في المحتوى التجاري؛ فرصة خدمات "
            "تصميم صوت للوكالات؛ يكمّل مهارات Codex والوكلاء الجاهزين."
        ),
        "caps": (
            "القدرات الأساسية: توليد صوت من نص؛ طبقات استريو؛ مؤثرات وأجواء وموسيقى "
            "آلية وكلام؛ Work + Codex؛ خطط مدفوعة؛ ويب وسطح مكتب؛ SynthID؛ 23 ديسمبر "
            "2025؛ غير متاح في API بعد؛ قيود حقوق وأسلوب."
        ),
        "creators": (
            "للمبدعين العرب: باقة «10 مشاهد صوتية لعلامتك» — سكربت عربي + توليد "
            "وتسليم ملفات جاهزة للفيديو — خلال 4–7 أيام بـ480–1920 دولار لشركة "
            "تسويق أو استوديو محتوى."
        ),
        "money_title": "💡 كيف تربح من OpenAI ChatGPT Codex Sound Arabic؟",
        "money": [
            "<strong>حزمة مؤثرات وطبقات صوتية لحملة أو لعبة مصغّرة:</strong> 4–7 أيام — 480–1920 دولار/عميل.",
            "<strong>اشتراك شهري: مكتبة أصوات عربية جاهزة وتعديلات سريعة:</strong> — 120–480 دولار/علامة/شهر.",
            "<strong>ورشة «الصوت داخل جلسة Codex» لصنّاع المحتوى:</strong> — 40–160 دولار/مقعد.",
            "<strong>دليل عربي لقوالب طبقات (مقدّمات بودكاست، إعلانات قصيرة):</strong> — 35–140 دولار.",
        ],
        "tags": ["OpenAI", "Codex", "Sound", "Creators", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Tencent Hy4.1 flash Arabic: 220 مليار مع 12B نشطة — سياق مليون رمز "
            "ومتعدّد الوسائط لمكتبك ووكيل الحاسوب!"
        ),
        "lead": (
            "«النموذج الرخيص لا يقرأ العرض التقديمي كاملًا». في 24 ديسمبر 2025، "
            "أطلقت <strong>Tencent</strong> <strong>Tencent Hy4.1 flash Arabic</strong>: "
            "نموذج <strong>MoE</strong> بحجم 220 مليار معرّفة و12 مليار نشطة لكل رمز، "
            "يقرأ النص والصور بسياق يصل إلى <strong>مليون رمز</strong>، مع تحسينات "
            "واضحة في تحرير الشرائح والمستندات والجداول. الأوزان متاحة للتشغيل الذاتي "
            "والوصول عبر <strong>OpenRouter</strong> بأسعار تنافسية (حوالي 0.035 دولار "
            "لكل مليون رمز إدخال وفق قوائم المنصة). الشركة تُبلغ عن نسبة نجاح 74.9٪ "
            "في اختبار <strong>OSWorld 2.1</strong> لاستخدام الحاسوب — ارتفاع نحو 6.8 "
            "نقطة. التنزيل الذاتي ثقيل (نسخ INT4 نحو 215 جيجابايت)، لكنه خيار للبنوك "
            "والجهات التي تريد نموذجًا مفتوح الوزن للمهام المكتبية العربية."
        ),
        "why": (
            "لماذا يهمّك: سياق ضخم يلائم عقودًا وملفات مؤسسية؛ تعدد الوسائط لقراءة "
            "الفواتير واللقطات؛ سعر منخفض للتجارب على نطاق واسع؛ أداء تحكّم بالحاسوب "
            "واعد للأتمتة الداخلية؛ بديل للاعتماد الكامل على نماذج مغلقة."
        ),
        "caps": (
            "القدرات الأساسية: Hy4.1 flash؛ MoE 220B/12B؛ سياق 1M؛ نص + صورة؛ مكتب "
            "وشرائح وجداول؛ أوزان مفتوحة؛ OpenRouter؛ OSWorld 2.1؛ vLLM/SGLang؛ "
            "24 ديسمبر 2025؛ ترخيص Tencent."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «مساعد مكتبي عربي على Hy4.1» — ربط بريد وملفات "
            "وتقارير أسبوعية — خلال 10–18 يومًا بـ1680–6720 دولار لمؤسسة تعليمية "
            "أو مجموعة عقارية."
        ),
        "money_title": "💡 كيف تربح من Tencent Hy4.1 flash Arabic؟",
        "money": [
            "<strong>تطبيق مساعد مكتبي عربي (شرائح، جداول، ملخصات):</strong> 10–18 يومًا — 1680–6720 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة التكلفة وضبط البرومبتات على OpenRouter:</strong> — 220–880 دولار/مؤسسة/شهر.",
            "<strong>ورشة «نموذج مفتوح الوزن للمهام الإدارية» للمديرين التقنيين:</strong> — 55–220 دولار/مقعد.",
            "<strong>قوالب برومبت عربية لمراجعة عقود طويلة (سياق مليون):</strong> — 45–180 دولار.",
        ],
        "tags": ["Tencent", "Hy4.1", "OpenRouter", "MoE", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "H Hover Mac Arabic: وكيل مفتوح المصدر يشاهد شاشتك وينقر ويكتب — "
            "بصوت أو نص على Apple Silicon!"
        ),
        "lead": (
            "«أريد أتمتة دون أن أبني تكاملًا لكل تطبيق». أطلقت الشركة الفرنسية "
            "<strong>H Company</strong> هدية المواسم: <strong>H Hover Mac Arabic</strong> "
            "— تطبيق <strong>macOS</strong> مفتوح المصدر يعمل على <strong>Apple "
            "Silicon</strong> و<strong>macOS 14+</strong>. تتكلّم أو تكتب الطلب، "
            "فيُلتقط لقطة شاشة ويُحرّك المؤشر واللوحة عبر نموذج <strong>Holo4 27B</strong> "
            "المفتوح الوزن. لا حاجة لـAPI خاص بكل برنامج. التصميم يطلب إذنك قبل "
            "الإرسال أو الحذف أو الدفع، ويترك البنوك و<strong>CAPTCHA</strong> لك. "
            "الشفافية مهمة: لقطات الشاشة تُرسل افتراضيًا إلى خوادم الشركة في الولايات "
            "المتحدة مع حذف بعد المعالجة (وفق إعلان الشركة)، ويمكن توجيه التطبيق "
            "إلى خادم نموذج خاص بك. للمستشارين العرب: بِع «أتمتة مكتب آمنة» مع "
            "سياسة بيانات واضحة."
        ),
        "why": (
            "لماذا يهمّك: كود مفتوح لمراجعة حدود الوكيل؛ أتمتة تطبيقات قديمة بلا "
            "تكامل؛ طبقة أذونات تناسب بيئات حساسة؛ خيار استضافة ذاتية للخصوصية؛ "
            "نموذج محلي للصوت يغطي لغات أوروبية مع إمكان ربط مزوّدي صوت خارجيين."
        ),
        "caps": (
            "القدرات الأساسية: Hover؛ Holo4 27B؛ macOS؛ Apple Silicon؛ تحكّم شاشة "
            "ومؤشر؛ صوت ونص؛ مفتوح المصدر؛ أذونات حساسة؛ خادم نموذج قابل للتوجيه؛ "
            "ديسمبر 2025؛ H Company؛ معاينة/إطلاق موسمي."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «يوم واحد آمن على Hover» — سيناريوهات مكتبية "
            "عربية + سياسة خصوصية + تدريب — خلال 3–5 أيام بـ890–3560 دولار "
            "لشركة خدمات أو عيادة."
        ),
        "money_title": "💡 كيف تربح من H Hover Mac Arabic؟",
        "money": [
            "<strong>إعداد Hover لسير عمل مكتبي عربي مع سياسة خصوصية:</strong> 3–5 أيام — 890–3560 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة السيناريوهات وتحديث القواعد:</strong> — 175–700 دولار/فريق/شهر.",
            "<strong>ورشة «وكيل الحاسوب بأذونات واضحة» للفرق القانونية والتقنية:</strong> — 50–200 دولار/مقعد.",
            "<strong>قائمة تحقق عربية: متى توقف الوكيل (دفع، بريد، بنك):</strong> — 30–120 دولار.",
        ],
        "tags": ["H Company", "Hover", "Computer Use", "macOS", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic Claude 3D Builds Arabic: من وصف عربي أو صورة إلى نموذج "
            "طباعة ثلاثية الأبعاد — تجربة بيتا للمصمّمين والتجار!"
        ),
        "lead": (
            "«المجسم في ذهني — لكن البرمجة ثلاثية الأبعاد تستغرق أسابيع». منذ 21 "
            "ديسمبر 2025، تتوفّر تجربة <strong>Claude 3D Builds</strong> ضمن "
            "<strong>Anthropic Claude 3D Builds Arabic</strong> (بيتا): تصف قطعةً "
            "بالنص أو ترفع صورة، فيُولّد <strong>Claude</strong> هندسة قابلة "
            "للطباعة ثلاثية الأبعاد بملفات جاهزة للتصدير إلى الطابعة أو البرامج "
            "الشائعة. المناسب للنماذج الأولية للمنتجات، قطع الغيار المخصّصة، "
            "الهدايا التذكارية، والتعليم STEAM بالعربية. يكمّل المشهد إطلاقات "
            "مثل <strong>Sage-NCP</strong> المتخصصة في <strong>Blender</strong>، "
            "لكن مسار Claude يركّز على من لا يجيد نمذجة يدوية. لروّاد التجارة "
            "الإلكترونية العرب: بِع «تصميم حسب الطلب» بسرعة ساعات لا أسابيع."
        ),
        "why": (
            "لماذا يهمّك: يختصر مسار من الفكرة إلى قطعة مطبوعة؛ يفتح متجر طباعة "
            "حسب الطلب دون مصمّم CAD بدوام كامل؛ ملائم للتعليم والمعارض؛ يتكامل "
            "مع اتجاه التصنيع المحلي والهدايا المخصّصة؛ بيتا تعني فرصة تبكير "
            "للوكالات."
        ),
        "caps": (
            "القدرات الأساسية: Claude 3D Builds؛ نص أو صورة؛ ملفات طباعة 3D؛ "
            "بيتا؛ 21 ديسمبر 2025؛ Anthropic؛ نماذج أولية؛ تعليم STEAM؛ يكمّل "
            "نماذج Blender المتخصصة؛ مناسب للتجارة والتصميم الصناعي."
        ),
        "creators": (
            "للمبدعين العرب: متجر «اطبع فكرتك» — صفحة عربية + سير عمل Claude "
            "3D + شحن محلي — خلال 12–20 يومًا بـ1420–5680 دولار لرائد أعمال "
            "أو مركز صناعي صغير."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude 3D Builds Arabic؟",
        "money": [
            "<strong>متجر طباعة ثلاثية الأبعاد حسب الطلب بسير عمل Claude:</strong> 12–20 يومًا — 1420–5680 دولار/مشروع.",
            "<strong>اشتراك شهري: كتالوج تصاميم عربية وتحديثات موسمية:</strong> — 145–580 دولار/متجر/شهر.",
            "<strong>ورشة «من رسمة طفل إلى مجسم مطبوع» للمدارس:</strong> — 38–152 دولار/مقعد.",
            "<strong>حزمة 20 قالبًا عربيًا (تذكارات، حوامل هاتف، شعارات):</strong> — 60–240 دولار.",
        ],
        "tags": ["Anthropic", "Claude", "3D Print", "Design", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 25 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 25 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 25 ديسمبر 2026 — 12 منتصف الليل (UTC)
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