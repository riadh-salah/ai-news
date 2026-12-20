#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 362-20-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 362
FILE_STEM = f"{EDITION_NUM}-20-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Microsoft GPT-image-2.6 Flare Arabic · Google Lyria 4 Arabic · "
    "Mistral 5 Nano Flash Arabic · Anthropic Claude Live Translation Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Microsoft GPT-image-2.6 Flare وSunburst Arabic اللذين يُصدّران شعارات "
    "بصيغة SVG لفرق التسويق في Foundry، إلى Google Lyria 4 Arabic الذي يُعيد "
    "مقطعًا واحدًا في أغنية مدتها خمس دقائق دون إعادة التأليف من الصفر، "
    "ومن Mistral 5 Nano وFlash Arabic بأوزان مفتوحة وسياق مليون رمز يُنافس "
    "الخدمات السحابية بأسعار أقل، إلى Anthropic Claude Live Translation "
    "Arabic الذي يجعل هاتفًا واحدًا مترجمًا فوريًا بين شخصين — أربع قصص "
    "صباحية في 20 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع أول قهوة!"
)

HERO_SUB = (
    "صباح المبدعين: اليوم الصور تُولَّد وتُحرَّر وتُصدَّر كملفات متجهة، "
    "والموسيقى تصبح منتجًا قابلًا للتعديل مثل الفيديو، والنماذج المفتوحة "
    "تمنحك سيادة بيانات بلا فاتورة مفاجئة، والترجمة الحية تفتح أبواب السياحة "
    "والتجارة العابرة للحدود. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق "
    "ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل اجتماعات الصباح."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Microsoft GPT-image-2.6 Flare وSunburst Arabic: توليد وتحرير صور "
            "مع تصدير SVG — سرعة للحملات وجودة للهوية البصرية في Foundry!"
        ),
        "lead": (
            "«الشعار جاهز لكن المصمم في إجازة والعميل يريد نسخة متجهة قبل الظهر». "
            "في 14 ديسمبر 2026، أطلقت <strong>Microsoft</strong> في "
            "<strong>Microsoft Foundry</strong> نموذجَي "
            "<strong>Microsoft GPT-image-2.6 Flare Arabic</strong> و"
            "<strong>GPT-image-2.6 Sunburst Arabic</strong> من عائلة "
            "<strong>GPT-image-2.6</strong> لـ<strong>OpenAI</strong>. "
            "<strong>Flare</strong> مُصمَّم للسرعة في الحملات والتكرار السريع، "
            "و<strong>Sunburst</strong> للجودة والاتساق عبر جولات التحرير "
            "المتعددة. الفرق التي تبني تطبيقات مُحكومة على Azure تحصل على "
            "توليد وتحرير وتصدير — بما في ذلك مخرجات <strong>SVG</strong> "
            "للشعارات والأيقونات — على نفس منصة الحوكمة والتوسع. للوكالات "
            "العربية: بدل شراء اشتراكات متفرقة، بِع «حزمة هوية AI» تدمج "
            "Flare للمسودات وSunburst للتسليم النهائي."
        ),
        "why": (
            "لماذا يهمّك: وكالات إعلان خليجية تُقلّص دورة الموافقات؛ متاجر "
            "تجارة إلكترونية تُولّد صور منتجات بلغات متعددة؛ فرق منتج تُسرّع "
            "نماذج واجهة دون انتظار فريق التصميم."
        ),
        "caps": (
            "القدرات الأساسية: Flare للسرعة؛ Sunburst للجودة؛ تحرير متعدد "
            "الجولات؛ تصدير SVG؛ Foundry؛ 14 ديسمبر 2026؛ حوكمة Azure؛ "
            "مناسب للتسويق والهوية البصرية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «هوية أسبوع Foundry» — 20 مسودة Flare + "
            "5 تسليمات Sunburst + ملف SVG — خلال 4–7 أيام "
            "بـ1200–6500 دولار لعلامة تجارية متوسطة."
        ),
        "money_title": "💡 كيف تربح من Microsoft GPT-image-2.6 Flare Arabic؟",
        "money": [
            "<strong>إعداد خط أنابيب Flare/Sunburst + قوالب علامة تجارية في Foundry:</strong> 4–7 أيام — 1200–6500 دولار/عميل.",
            "<strong>اشتراك شهري: حملات صور منتجات وسوشيال بمراجعة بشرية:</strong> — 400–2200 دولار/علامة/شهر.",
            "<strong>ورشة «من الوصف إلى SVG» لفرق التسويق غير التقنية:</strong> — 45–180 دولار/مقعد.",
            "<strong>حزمة قوالب عربية لتحرير الصور دون كسر الهوية:</strong> — 60–240 دولار/مجال (تجزئة، سياحة، عقار).",
        ],
        "tags": ["Microsoft", "Foundry", "GPT-image", "SVG", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Lyria 4 Arabic: أغانٍ من 45 ثانية إلى 5 دقائق — "
            "أعد المقطع أو بدّل الآلة دون إعادة الأغنية من البداية!"
        ),
        "lead": (
            "«أحبّ اللحن لكن الطبل عالٍ جدًا — أعدّ التسجيل كاملًا؟». في 15 "
            "ديسمبر 2026، أطلقت <strong>Google</strong> "
            "<strong>Google Lyria 4 Arabic</strong> كنموذج موسيقى يُنتج "
            "مقاطع من نحو <strong>45 ثانية إلى 5 دقائق</strong>، مع قدرة "
            "فريدة: إعادة توليد <strong>قسم واحد</strong> أو استبدال "
            "<strong>آلة واحدة</strong> بعد اللقطة الأولى دون هدم الباقي. "
            "السعر على واجهة <strong>Gemini API</strong> المدفوعة "
            "<strong>0.10 دولار لكل طلب</strong> بدون طبقة مجانية، مع "
            "توفر في <strong>Google Flow Music</strong> ومعاينة مبكرة في "
            "تطبيق Gemini لمشتركي <strong>Google AI Ultra</strong> "
            "المؤهلين. للمبدعين العرب: موسيقى إعلانات، انترو بودكاست، "
            "وخلفيات فيديو قصيرة — ثم بِع الترخيص أو التحرير كخدمة."
        ),
        "why": (
            "لماذا يهمّك: صنّاع محتوى يوتيوب يختصرون أيام المكساج؛ وكالات "
            "فعاليات تُخصّص جingles بالعربية والإنجليزية؛ مدارس موسيقى "
            "تُدرّب الطلاب على «المنتج القابل للتعديل» لا الملف النهائي "
            "الواحد."
        ),
        "caps": (
            "القدرات الأساسية: 45 ث–5 دقائق؛ تعديل قسم أو آلة؛ Flow Music؛ "
            "API 0.10$/طلب؛ معاينة Ultra؛ 15 ديسمبر 2026؛ بدون طبقة مجانية "
            "على API؛ مناسب للإعلانات والمحتوى."
        ),
        "creators": (
            "للمبدعين العرب: عرض «3 مقاطع Lyria + 2 مراجعات قسم» لحملة "
            "فيديو أو بودكاست — خلال 3–5 أيام بـ350–1800 دولار لصانع محتوى "
            "أو متجر إلكتروني."
        ),
        "money_title": "💡 كيف تربح من Google Lyria 4 Arabic؟",
        "money": [
            "<strong>باقة موسيقى حملة: 3 مقاطع + تعديل قسمين حسب ملاحظات العميل:</strong> 3–5 أيام — 350–1800 دولار/حملة.",
            "<strong>اشتراك شهري لصناع المحتوى: انترو وأوترو وخلفيات بلا حقوق معقدة:</strong> — 150–700 دولار/قناة/شهر.",
            "<strong>ورشة «موسيقى AI للمسوقين» مع Flow Music وقواعد الامتثال:</strong> — 40–160 دولار/مقعد.",
            "<strong>دليل عربي لترخيص الاستخدام التجاري ومقارنة مع المكتبات التقليدية:</strong> — 55–220 دولار.",
        ],
        "tags": ["Google", "Lyria", "Music", "Flow", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Mistral 5 Nano وFlash Arabic: أوزان مفتوحة وسياق مليون رمز — "
            "Nano اقتصادي وFlash للمهام الثقيلة على Mistral API!"
        ),
        "lead": (
            "«نريد نموذجًا نستضيفه داخل الدولة ولا نرسل بيانات العملاء إلى "
            "سحابة أجنبية». في 17 ديسمبر 2026، أعلنت <strong>Mistral</strong> "
            "عن <strong>Mistral 5 Nano Arabic</strong> و"
            "<strong>Mistral 5 Flash Arabic</strong> في معاينة عامة بأوزان "
            "مفتوحة بالتعاون مع <strong>NVIDIA</strong>، وكلاهما "
            "بسياق <strong>مليون رمز</strong>. <strong>Nano</strong> "
            "(نحو 95 مليار معامل) بـ<strong>0.105 دولار إدخال</strong> و"
            "<strong>0.30 دولار إخراج</strong> لكل مليون رمز، و"
            "<strong>Flash</strong> (نحو 422 مليار) بـ<strong>0.21</strong> "
            "و<strong>0.60</strong>. للشركات العربية التي تبني مساعدين داخل "
            "مراكز البيانات أو على GPU محلي: تنزيل الأوزان + تكامل "
            "<strong>Mistral API</strong> يمنح مرونة بين الخصوصية والتكلفة."
        ),
        "why": (
            "لماذا يهمّك: بنوك وحكومات رقمية تُقيّم نشرًا محليًا؛ شركات "
            "برمجيات تُضيف مساعدًا لملفات عمل ضخمة؛ مطورون يختبرون Flash "
            "للوكلاء وNano للردود السريعة في نفس المشروع."
        ),
        "caps": (
            "القدرات الأساسية: أوزان مفتوحة؛ 1M سياق؛ Nano وFlash؛ NVIDIA؛ "
            "تسعير API؛ 17 ديسمبر 2026؛ معاينة عامة؛ مناسب للاستضافة "
            "الذاتية والوكلاء."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع نشر Mistral 5 محليًا» — تثبيت + "
            "حوكمة + مساعد داخلي لثلاثة استعلامات عمل — خلال 7–12 يومًا "
            "بـ4500–18000 دولار لجهة متوسطة."
        ),
        "money_title": "💡 كيف تربح من Mistral 5 Nano Flash Arabic؟",
        "money": [
            "<strong>نشر محلي Nano/Flash + سياسات بيانات + مساعد RAG داخلي:</strong> 7–12 يومًا — 4500–18000 دولار/مؤسسة.",
            "<strong>تشغيل شهري: مراقبة تكلفة API وتحديث الأوزان:</strong> — 500–2500 دولار/شهر.",
            "<strong>ورشة «متى Nano ومتى Flash» لفرق الهندسة:</strong> — 70–280 دولار/مقعد.",
            "<strong>قوائم تحقق عربية للامتثال عند استضافة أوزان مفتوحة:</strong> — 90–360 دولار.",
        ],
        "tags": ["Mistral", "Nano", "Flash", "OpenWeights", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic Claude Live Translation Arabic: هاتف واحد مترجمًا صوتيًا "
            "بين شخصين — 50 لغة في وضع الصوت لـPro وMax وUltra!"
        ),
        "lead": (
            "«سائق التاكسي والضيف لا يتكلمان لغة واحدة — والتطبيقات تتطلب "
            "إنترنتًا بطيئًا ونسخًا مزدوجة». في 17 ديسمبر 2026، أطلقت "
            "<strong>Anthropic</strong> "
            "<strong>Anthropic Claude Live Translation Arabic</strong> "
            "في نسخة تجريبية على <strong>iPhone</strong> و<strong>Android</strong>: "
            "شخصان يشاركان الهاتف، و<strong>Claude</strong> يترجم "
            "<strong>بصوت عالٍ</strong> بينهما في كل لغات "
            "<strong>وضع الصوت</strong> الـ<strong>50</strong>. متاح "
            "لمشتركي <strong>Pro</strong> و<strong>Max</strong> و"
            "<strong>Ultra</strong>. للسياحة والتجارة والفعاليات العربية: "
            "لا حاجة لجهازين — فقط هاتف واحد وموافقة الطرفين. يُكمّل "
            "إطلاق <strong>Quick Write</strong> على سطح المكتب لمن يكتب "
            "بصوته داخل أي تطبيق."
        ),
        "why": (
            "لماذا يهمّك: فنادق ومطارات تُقدّم تجربة ضيف فاخرة؛ معارض تجارية "
            "تُسرّع التفاوض؛ منظمات إنسانية تُسهّل المقابلات الميدانية دون "
            "فريق مترجمين ضخم."
        ),
        "caps": (
            "القدرات الأساسية: ترجمة صوتية حية؛ هاتف مشترك؛ 50 لغة صوت؛ "
            "Pro/Max/Ultra؛ iOS وAndroid؛ 17 ديسمبر 2026؛ تجريبي؛ "
            "مناسب للسياحة والتجارة والفعاليات."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «باقة فعالية» — تدريب موظفين + بروتوكول "
            "خصوصية + دعم على مدار اليوم — خلال يومين "
            "بـ800–3500 دولار لفعالية 200–1000 حضور."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Live Translation Arabic؟",
        "money": [
            "<strong>تجهيز فعالية: تدريب + خصوصية + دعم ترجمة حية يوم الفعالية:</strong> 2–4 أيام — 800–3500 دولار/فعالية.",
            "<strong>اشتراك فندقي: أجهزة جاهزة ومشرف ترجمة لوبّي الاستقبال:</strong> — 600–2800 دولار/فندق/شهر (موسمي).",
            "<strong>ورشة «ترجمة حية بلا أجهزة ثنائية اللغة» لمدراء العمليات:</strong> — 50–200 دولار/مقعد.",
            "<strong>نماذج موافقة ضيف عربية/إنجليزية عند تسجيل الصوت المشترك:</strong> — 45–180 دولار/حزمة.",
        ],
        "tags": ["Anthropic", "Translation", "Voice", "Mobile", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 20 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 20 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 20 ديسمبر 2026 — 08 صباحاً (UTC)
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