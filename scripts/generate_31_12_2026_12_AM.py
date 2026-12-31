#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 394-31-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 394
FILE_STEM = f"{EDITION_NUM}-31-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Gemini Helium Arabic · Google Gemini Titanium Arabic · "
    "Ant Group Ling-3.3-flash Arabic · OpenBMB MiniCPM-o 5.5 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Gemini Helium Arabic ذكاء يضاهي Hydrogen بأكثر من 40٪ أقل في الرموز المخرَجة وتكلفة برمجة حية أخف بنسب تصل إلى 30٪، إلى Google Gemini Titanium Arabic درع أمني صارم اكتشف ثغرة حرجة في 15 دقيقة حيث فشلت مئات ساعات الوكلاء السابقة، ومن Ant Group Ling-3.3-flash Arabic نموذج متعدد الوسائط بـ560 مليار معامل ونافذة مليون رمز يخفّض الهلوسة بنسبة 40٪، إلى OpenBMB MiniCPM-o 5.5 Arabic وكيل صوت وفيديو حيّ بأوزان مفتوحة يتكيّف مع المقاطعة ويُبنى واجهات تفاعلية — أربع قصص ليلية في 31 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء أول ساعات العام الجديد!"
)

HERO_SUB = (
    "ليلة روّاد الأعمال والمهندسين ووكلاء التسويق: نموذج أسرع وأرخص لسير عمل الشركات، ونموذج أمني يُباع كخدمة لفرق الحماية، وخط إنتاج صيني مفتوح للوكلاء طويلي السياق، وجهاز محلي يتحدّث ويرى ويُجيب على الشاشة. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Gemini Helium Arabic: ذكاء مرجعي بأقل تكلفة "
            "— يطابق Hydrogen ويُقلّص الرموز المخرَجة أكثر من 40٪!"
        ),
        "lead": (
            "«الفاتورة انفجرت لأن النموذج يكتب فقرات طويلة قبل أن يصل للحل». في 29 "
            "ديسمبر 2026، أطلقت <strong>Google</strong> "
            "<strong>Google Gemini Helium Arabic</strong>: نموذج يجمع ذكاءً من "
            "الدرجة الأولى مع سرعة وكفاءة، يبني على قوة <strong>Gemini Hydrogen</strong> "
            "لكنه يحقّق نفس درجة الذكاء في الاختبارات المرجعية مع استهلاك "
            "<strong>أكثر من 40٪</strong> أقل في الرموز المخرَجة، ويخفّض تقديرات تكلفة "
            "البرمجة الحية بنسبة <strong>20–30٪</strong> في تجارب Google الداخلية. "
            "يُوزَّع عبر <strong>Gemini API</strong> و<strong>Google AI Studio</strong> "
            "و<strong>Google Antigravity</strong> وتطبيق <strong>Gemini</strong> "
            "(وضع Auto) و<strong>AI Mode</strong> في البحث لمشتركي "
            "<strong>Google AI Pro</strong> و<strong>Ultra</strong>. للفرق العربية: "
            "مسار واحد لأتمتة تقارير، ودعم عملاء، ومسودات عقود دون إهدار ميزانية "
            "الرموز كل ليلة."
        ),
        "why": (
            "لماذا يهمّك: يُقرّب تكلفة الوكلاء الإنتاجية من المستوى الذي تحتمله "
            "الشركات الصغيرة؛ يحافظ على جودة Hydrogen؛ مناسب لسير عمل متعدد الخطوات؛ "
            "يتطلّب مراقبة الجودة عند المهام الحسّاسة؛ ليس بديلاً عن مراجعة بشرية "
            "للعقود."
        ),
        "caps": (
            "القدرات الأساسية: Gemini Helium؛ Hydrogen؛ Google API؛ Antigravity؛ "
            "كفاءة رموز؛ برمجة حية؛ Artificial Analysis؛ 29 ديسمبر 2026؛ "
            "سير عمل أعمال."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل تقارير أسبوعية بـHelium مع سقف تكلفة» — "
            "3–5 أيام بـ900–3600 دولار."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Helium Arabic؟",
        "money": [
            "<strong>تركيب وكيل أعمال على Gemini Helium مع ميزانية رموز:</strong> 3–5 أيام — 900–3600 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة الجودة وضبط المطالبات وتقارير التكلفة:</strong> — 320–1280 دولار/شهر.",
            "<strong>قوالب 15 مطالبة عربية لفرق المبيعات والموارد البشرية:</strong> — 45–180 دولار.",
            "<strong>ورشة «وكيل رخيص دون إجابات فارغة» للمديرين:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Google", "Gemini", "Helium", "Efficiency", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Gemini Titanium Arabic: نموذج أمن سيبراني متقدّم "
            "— 5× ثغرات مُثبتة واكتشاف حرج في 15 دقيقة!"
        ),
        "lead": (
            "«فريق الأمن أنفق أسابيع بالوكلاء ولم يجد الثغرة — والعميل ينتظر». "
            "في 29 ديسمبر 2026، أعلنت <strong>Google</strong> عن "
            "<strong>Google Gemini Titanium Arabic</strong>، نموذج "
            "<strong>سيبراني</strong> متقدّم موجّه لمواجهة هجمات مدعومة بالذكاء "
            "الاصطناعي. مع وكيل <strong>CodeMender</strong> في فريق <strong>Chrome</strong> "
            "اكتشف <strong>5×</strong> ثغرات مُثبتة مقارنة بنماذج من فئته؛ "
            "وفي اختبار <strong>Wiz Red Agent</strong> حقق تجاوز وصول حرج بلا مصادقة "
            "في <strong>15</strong> دقيقة بعد أن فشلت <strong>370</strong> ساعة وكيل "
            "سابقة. يُطرح عبر طبقة شركاء <strong>Fairwind Beacon</strong> للفرق "
            "المعتمدة. لوكالات الحماية العربية: منتج فرق بين «فحص آلـي» و«تدقيق "
            "يُغلق صفقات المؤسسات»."
        ),
        "why": (
            "لماذا يهمّك: يخدم شركات البرمجيات والبنوك والبنية الحرجة؛ يقلّل زمن "
            "الاستجابة للثغرات؛ الوصول محدود يعني فرصة استشارات مبكرة؛ يتطلّب مهندسي "
            "أمن لتحقيق النتائج؛ لا يُلغي الاختبار اليدوي القانوني."
        ),
        "caps": (
            "القدرات الأساسية: Gemini Titanium؛ أمن سيبراني؛ CodeMender؛ Wiz؛ "
            "Fairwind Beacon؛ ثغرات مُثبتة؛ 29 ديسمبر 2026؛ وكلاء أمن؛ Google."
        ),
        "creators": (
            "للمبدعين العرب: تقرير اختراق موجّه بـTitanium لشركة واحدة — "
            "5–8 أيام بـ3500–14000 دولار."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Titanium Arabic؟",
        "money": [
            "<strong>باقة تدقيق أمني مدعومة بـGemini Titanium + تقرير تنفيذي:</strong> 5–8 أيام — 3500–14000 دولار/مشروع.",
            "<strong>اشتراك شهري: مسح مستمر للمستودعات وإعادة الفحص بعد كل دمج:</strong> — 550–2200 دولار/شهر.",
            "<strong>تدريب فريق DevSecOps على سير عمل Titanium:</strong> — 70–280 دولار/مقعد.",
            "<strong>قائمة فحص عربية للامتثال قبل إطلاق التطبيق:</strong> — 60–240 دولار.",
        ],
        "tags": ["Google", "Gemini", "Titanium", "Security", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Ant Group Ling-3.3-flash Arabic: 560 مليار معامل ونافذة مليون رمز "
            "— هلوسة أقل 40٪ وأداء وكلاء أعلى!"
        ),
        "lead": (
            "«الوكيل يُجيب بثقة لكنه يختلق أرقامًا — والعميل يكتشف الخطأ». في نهاية "
            "ديسمبر 2026، أطلقت <strong>Ant Group</strong> عبر "
            "<strong>inclusionAI</strong> <strong>Ant Group Ling-3.3-flash Arabic</strong>: "
            "نموذج <strong>متعدد الوسائط</strong> من نوع "
            "<strong>MoE</strong> بـ<strong>560</strong> مليار معامل إجمالي و"
            "<strong>25</strong> مليار نشط لكل رمز، ونافذة سياق "
            "<strong>مليون</strong> رمز، يقبل نصًا وصورة وفيديو. على مقياس "
            "<strong>Artificial Analysis Intelligence Index</strong> ارتفعت درجة "
            "Ling-3.3 إلى <strong>41</strong> مقابل <strong>30</strong> لسابقه، "
            "مع تحسّن في <strong>Terminal-Bench-Science</strong> و"
            "<strong>HLE Diamond</strong> و<strong>AutomationBench</strong>، "
            "وهبوط <strong>40٪</strong> في معدل الهلوسة على "
            "<strong>AA-Omniscience</strong> (أرقام الشركة). ترخيص <strong>MIT</strong> "
            "ودعم <strong>vLLM</strong> و<strong>SGLang</strong> من اليوم الأول. "
            "لمزوّدي الحلول العرب: بنية وكيل طويل الذاكرة للتمويل واللوجستيات "
            "والتجارة الإلكترونية."
        ),
        "why": (
            "لماذا يهمّك: يجمع حجمًا ضخمًا مع تكلفة نشطة معتدلة؛ مناسب للوكلاء "
            "والأتمتة؛ مفتوح بترخيص MIT؛ يحتاج عتادًا قويًا للاستضافة الكاملة؛ "
            "يُقارن بـQwen وHy عند اختيار المورّد."
        ),
        "caps": (
            "القدرات الأساسية: Ling-3.3-flash؛ Ant Group؛ inclusionAI؛ MoE؛ "
            "1M سياق؛ فيديو وصورة؛ MIT؛ vLLM؛ SLLang؛ ديسمبر 2026؛ هلوسة أقل."
        ),
        "creators": (
            "للمبدعين العرب: نشر Ling-3.3-flash خاص على GPU مع واجهة عربية — "
            "7–10 أيام بـ2800–11200 دولار."
        ),
        "money_title": "💡 كيف تربح من Ant Group Ling-3.3-flash Arabic؟",
        "money": [
            "<strong>استضافة وكيل Ling-3.3-flash للعميل مع RAG عربي:</strong> 7–10 أيام — 2800–11200 دولار/مشروع.",
            "<strong>اشتراك شهري: صيانة النموذج ومراقبة الهلوسة وتحديث المعرفة:</strong> — 480–1920 دولار/شهر.",
            "<strong>حزمة مطالبات لوكلاء المستودعات والفوترة بالعربية:</strong> — 55–220 دولار.",
            "<strong>ورشة «متى تختار MoE ضخمًا لشركتك؟»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Ant Group", "Ling", "MoE", "Multimodal", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "OpenBMB MiniCPM-o 5.5 Arabic: وكيل صوت وفيديو حيّ بأوزان مفتوحة "
            "— يقاطعك ويغيّر الواجهة فورًا!"
        ),
        "lead": (
            "«المستخدم قاطع المساعد فتجمّد — والتجربة انكسرت». في 29 ديسمبر 2026، "
            "نشرت <strong>OpenBMB</strong> أوزان "
            "<strong>OpenBMB MiniCPM-o 5.5 Arabic</strong> تحت "
            "<strong>Apache 2.0</strong> بعد إتاحة الـAPI في 23 ديسمبر: نموذج "
            "<strong>MoE</strong> بحوالي <strong>35</strong> مليار معامل إجمالي و"
            "<strong>3</strong> مليارات نشطة، يعالج <strong>فيديو وصوتًا حيّين</strong> "
            "ويتحدّث ويستدعي أدوات ويتكيّف عند <strong>المقاطعة</strong> أو تغيير "
            "الطلب. يمكن ضبط ما يراقبه، ومتى يتكلم أو يتصرّف، وهل يجيب بصوت أو "
            "<strong>واجهة تفاعلية</strong> منظّمة. للمبدعين العرب: نموذج يُشغَّل "
            "محليًا أو على خادم خاص لمساعدين في التعليم والتجزئة والسياحة دون "
            "إرسال الكاميرا إلى سحابة أجنبية."
        ),
        "why": (
            "لماذا يهمّك: يجمع رؤية وصوتًا ووكلاء في حزمة مفتوحة؛ مناسب للتطبيقات "
            "التفاعلية؛ Apache 2.0 يُسهّل التضمين التجاري؛ يتطلّب ضبطًا دقيقًا للخصوصية "
            "والكاميرا؛ ليس بديلاً عن دعم بشري للشكاوى الحسّاسة."
        ),
        "caps": (
            "القدرات الأساسية: MiniCPM-o 5.5؛ OpenBMB؛ Apache 2.0؛ فيديو حي؛ "
            "صوت حي؛ مقاطعة؛ أدوات؛ واجهة تفاعلية؛ MoE؛ 29 ديسمبر 2026؛ محلي."
        ),
        "creators": (
            "للمبدعين العرب: مساعد متجر ذكي بالكاميرا عبر MiniCPM-o 5.5 — "
            "8–12 يومًا بـ2200–8800 دولار."
        ),
        "money_title": "💡 كيف تربح من OpenBMB MiniCPM-o 5.5 Arabic؟",
        "money": [
            "<strong>بناء مساعد تفاعلي صوت/فيديو للعلامة على MiniCPM-o 5.5:</strong> 8–12 يومًا — 2200–8800 دولار/مشروع.",
            "<strong>اشتراك شهري: ضبط السياسات ومراقبة الخصوصية والتحديثات:</strong> — 420–1680 دولار/شهر.",
            "<strong>دليل النشر المحلي بالعربية مع قوالب واجهة:</strong> — 65–260 دولار.",
            "<strong>ورشة «مساعد حيّ في المعرض والمتجر» للفرق التسويقية:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["OpenBMB", "MiniCPM", "Voice", "Video Agent", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 31 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 31 ديسمبر 2026</span>
        <span>🌙 12 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 31 ديسمبر 2026 — 12 صباحًا (UTC)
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