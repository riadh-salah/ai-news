#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 373-24-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 373
FILE_STEM = f"{EDITION_NUM}-24-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Opal Gemini Arabic · xAI Grok Voice Agent API Arabic · "
    "YouTube Playables Builder Arabic · OpenAI ChatGPT App Directory Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Opal Gemini Arabic الذي يحوّل وصفك بالعربية إلى تطبيق مصغّر "
    "داخل Gems بمحرّر بصري بلا كود، إلى xAI Grok Voice Agent API Arabic "
    "بواجهة صوتٍ فوري ثنائية الاتجاه لمراكز الاتصال والمساعدين، ومن "
    "YouTube Playables Builder Arabic الذي يُولّد ألعابًا قابلة للنشر من "
    "نص أو صورة أو فيديو عبر Gemini 3، إلى OpenAI ChatGPT App Directory "
    "Arabic الذي يفتح باب تطبيقات الطرف الثالث أمام مئات الملايين — أربع "
    "قصص ليلية في 24 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع "
    "أول دقائق اليوم!"
)

HERO_SUB = (
    "ليلة المطوّرين والمبدعين ووكالات الصوت والتسويق: بِع تطبيقات مصغّرة "
    "لا منصات ضخمة، أطلق وكلاء صوتًا يتحدثون لغتك، حوّل قناة يوتيوب إلى "
    "استوديو ألعاب تفاعلية، وسجّل منتجك في متجر ChatGPT قبل أن يمتلئ "
    "الرف. أربع أخبار عالمية بأسلوب عربي يشدّ من السطر الأول، مع صندوق "
    "ذهبي لكل خبر يُقابل الاشتراك الليلي بخطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Opal Gemini Arabic: من جملة عربية إلى تطبيق مصغّر داخل "
            "Gems — محرّر بصري يُجمّع الخطوات بلا سطر كود!"
        ),
        "lead": (
            "«أريد أداة تُلخّص طلبات العملاء باللهجة الخليجية — لكن لا أملك "
            "فريقًا لبناء واجهة». في 17 ديسمبر 2025، أعلنت <strong>Google</strong> "
            "دمج أداة <strong>Opal</strong> داخل تطبيق <strong>Gemini</strong> "
            "على الويب تحت اسم <strong>Google Opal Gemini Arabic</strong>: تكتب "
            "باللغة الطبيعية ما تريد أن يفعله التطبيق المصغّر، فيستخدم Opal "
            "نماذج <strong>Gemini</strong> لبنائه داخل مدير <strong>Gems</strong> "
            "— نسخ مخصّصة من المساعد لمهام محددة. المحرّر البصري يعرض "
            "الخطوات كمخطّط تدفق: تُعيد ترتيبها وربطها دون برمجة، وتعرض "
            "جديدة تُحوّل مطالباتك المكتوبة إلى قائمة خطوات واضحة. للتخصيص "
            "الأعمق، تنتقل إلى المحرّر المتقدّم على opal.google.com، وتُعيد "
            "استخدام التطبيقات بعد إنشائها. للمستشارين والمدربين العرب: "
            "بِع «Gem عربي جاهز» لكل قطاع قبل أن يغرق العميل في منصات "
            "no-code متفرقة."
        ),
        "why": (
            "لماذا يهمّك: فرق تسويق تحتاج أدوات داخلية سريعة؛ مدربون "
            "يُغلّفون Gems كمنتج؛ مؤسسات تقلّل اعتمادها على مطورين "
            "للنماذج الأولية؛ واجهة واحدة مع Gemini المألوف."
        ),
        "caps": (
            "القدرات الأساسية: Opal؛ Gems؛ محرّر بصري؛ بناء بلا كود؛ "
            "خطوات قابلة للسحب؛ opal.google.com؛ 17 ديسمبر 2025؛ تكامل "
            "Gemini؛ مناسب للوكالات والتدريب."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع Gem» — 3 تطبيقات Opal عربية "
            "لعميل واحد + تدريب استخدام — خلال 5–9 أيام بـ1650–7200 "
            "دولار لشركة 20–120 موظفًا."
        ),
        "money_title": "💡 كيف تربح من Google Opal Gemini Arabic؟",
        "money": [
            "<strong>تصميم Gems وتطبيقات Opal مخصّصة للقطاع (تجزئة، تعليم، خدمات):</strong> 5–9 أيام — 1650–7200 دولار/عميل.",
            "<strong>اشتراك شهري: صيانة التدفقات وتحديث المطالبات العربية:</strong> — 290–1250 دولار/مؤسسة/شهر.",
            "<strong>ورشة «ابنِ أداتك داخل Gemini بلا كود» للفرق غير التقنية:</strong> — 52–210 دولار/مقعد.",
            "<strong>مكتبة قوالب Opal عربية (دعم عملاء، تلخيص، تسعير):</strong> — 48–185 دولار.",
        ],
        "tags": ["Google", "Opal", "Gems", "No-Code", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "xAI Grok Voice Agent API Arabic: صوتٌ فوري ثنائي الاتجاه "
            "— ابنِ وكيل اتصال يتحدث العربية بزمن استجابة منخفض!"
        ),
        "lead": (
            "«العميل يقطع المكالمة لأن الرد الآلي يتأخر ثانية كاملة». "
            "أطلقت <strong>xAI</strong> واجهة <strong>Grok Voice Agent API Arabic</strong>: "
            "طبقة كلام إلى كلام لبناء وكلاء صوت يعملون في الوقت الفعلي "
            "— مناسبة لمراكز الاتصال، المساعدين الشخصيين، والتطبيقات "
            "التفاعلية الصوتية. تتصل عبر <strong>WebSocket</strong> "
            "لتبادل صوتي ونصي كامل الازدواجية: تُرسل الصوت أو النص "
            "ويتدفّق الرد مخلوطًا بين نص منطوق وكلام مُولَّد. الموضع "
            "واضح للسوق العربي: بنك يحتاج وكيل مواعيد بالفصحى واللهجة، "
            "منصة تعليم صوتية، أو متجر يستبدل قائمة IVR الطويلة بحوار "
            "طبيعي. للمطوّرين: فرصة بيع «مساعد صوتي علامة» دون بناء "
            "بنية تحتية صوتية من الصفر."
        ),
        "why": (
            "لماذا يهمّك: طلب متزايد على دعم صوتي بالعربية؛ تقليل تكلفة "
            "مراكز الاتصال مع الحفاظ على الجودة؛ تطبيقات موبايل تبحث "
            "عن تفاعل حيّ؛ API واحد بدل دمج STT وTTS وLLM يدويًا."
        ),
        "caps": (
            "القدرات الأساسية: Grok Voice Agent API؛ WebSocket؛ "
            "كلام إلى كلام؛ ثنائي الاتجاه؛ زمن منخفض؛ متعدد اللغات؛ "
            "مراكز اتصال؛ مساعدين؛ مناسب للتكامل المؤسسي."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل صوت 14 يومًا» — شخصية علامة + "
            "12 سيناريو عربي + قياس زمن الاستجابة — بـ2200–9600 دولار "
            "لشركة خدمات أو تجزئة."
        ),
        "money_title": "💡 كيف تربح من xAI Grok Voice Agent API Arabic؟",
        "money": [
            "<strong>بناء وكيل صوت مخصّص مع اختبارات لهجات وامتثال:</strong> 10–16 يومًا — 2200–9600 دولار/عميل.",
            "<strong>اشتراك شهري: ضبط النبرة ومراقبة جودة المكالمات:</strong> — 340–1480 دولار/علامة/شهر.",
            "<strong>ورشة «من IVR إلى حوار Grok» لمديري تجربة العملاء:</strong> — 58–235 دولار/مقعد.",
            "<strong>حزمة سيناريوهات عربية جاهزة (بنوك، توصيل، صحة):</strong> — 55–220 دولار.",
        ],
        "tags": ["xAI", "Grok", "Voice API", "Contact Center", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "YouTube Playables Builder Arabic: ألعاب ويب من مطالبة واحدة "
            "— يوتيوب يدخل عصر المحتوى التفاعلي بقوة Gemini 3!"
        ),
        "lead": (
            "«قناتي فيديو فقط — والخوارزمية تكافئ التفاعل الذي لا أملكه». "
            "في 23 ديسمبر 2025، بدأت <strong>YouTube</strong> اختبارًا مغلقًا "
            "لـ<strong>YouTube Playables Builder Arabic</strong> بالتعاون مع "
            "<strong>Google DeepMind</strong>: تطبيق ويب يستخدم <strong>Gemini 3</strong> "
            "ليُحوّل وصفًا نصيًا أو صورة مرجعية أو مقطع فيديو قصيرًا "
            "إلى لعبة ويب بسيطة قابلة للعب دون برمجة — ثم مشاركتها على "
            "المنصة. يدعو يوتيوب مبدعين مختارين كمختبرين موثوقين في "
            "أسواق محددة؛ الهدف توسيع ما بعد الفيديو إلى تجارب تفاعلية "
            "يُنتجها غير المطورين. للمبدعين العرب في الألعاب التعليمية "
            "والترفيه والتسويق: قناة جديدة لربح المحتوى — ألعاب ترويجية "
            "لمنتج، تحديات تعليمية للأطفال، أو تجارب قصة تخدم العلامة "
            "قبل أن ينتشر النموذج للجميع."
        ),
        "why": (
            "لماذا يهمّك: منافسة على انتباه الجمهور؛ علامات تبحث عن "
            "حملات تفاعلية؛ مدارس ومنصات تعليم عربية؛ مبدعون يريدون "
            "تمييزًا دون استوديو ألعاب كامل."
        ),
        "caps": (
            "القدرات الأساسية: Playables Builder؛ Gemini 3؛ نص وصورة "
            "وفيديو؛ ألعاب ويب؛ مشاركة على YouTube؛ بيتا مغلقة؛ 23 "
            "ديسمبر 2025؛ محتوى تفاعلي؛ مناسب للمبدعين والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «حزمة 5 playable» لحملة موسمية — "
            "مفاهيم عربية + اختبار تجربة لعب — خلال 7–12 يومًا "
            "بـ1800–7800 دولار لعلامة تجارية."
        ),
        "money_title": "💡 كيف تربح من YouTube Playables Builder Arabic؟",
        "money": [
            "<strong>تصميم ألعاب ترويجية قصيرة لعلامات وقنوات يوتيوب:</strong> 7–12 يومًا — 1800–7800 دولار/حملة.",
            "<strong>اشتراك شهري: تحديث ألعاب موسمية وتحليل التفاعل:</strong> — 310–1320 دولار/عميل/شهر.",
            "<strong>دورة «من الفيديو إلى playable تفاعلي» للمبدعين العرب:</strong> — 45–180 دولار/مقعد.",
            "<strong>قوالب أفكار ألعاب عربية (تعليم، تسوق، مجتمع):</strong> — 42–168 دولار.",
        ],
        "tags": ["YouTube", "Playables", "Gemini 3", "Gaming", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "OpenAI ChatGPT App Directory Arabic: تطبيقك داخل المحادثة "
            "— بوابة مطوّرين مفتوحة أمام مئات الملايين من المستخدمين!"
        ),
        "lead": (
            "«المنتج رائع لكن اكتشافه يتطلب حملة إعلانية ضخمة». في 17 ديسمبر "
            "2025، فتحت <strong>OpenAI</strong> باب تقديم التطبيقات لـ"
            "<strong>OpenAI ChatGPT App Directory Arabic</strong>: مسار "
            "مراجعة ونشر يتيح لمطوّري الطرف الثالث إدراج تطبيقات داخل "
            "<strong>ChatGPT</strong> بعد الموافقة — في خطوة توسّع "
            "منظومة التطبيقات بما يشبه متجرًا داخل المحادثة. الشركاء "
            "الأوائل يشملون عمالقة مثل <strong>Adobe</strong> و"
            "<strong>Canva</strong> و<strong>Stripe</strong>، لكن الفرصة "
            "الحقيقية للفرق العربية: أدوات متخصصة بالعربية (محاسبة، "
            "قانون، تعليم، حجز خدمات) تصل لمستخدم يتحدث بالفعل مع "
            "المساعد. بِع «تطبيق ChatGPT لقطاعك» كاشتراك أو عمولة، "
            "لا كموقع ويب منعزل يحتاج SEO لسنوات."
        ),
        "why": (
            "لماذا يهمّك: قناة توزيع جديدة؛ تقليل تكلفة اكتساب المستخدم؛ "
            "منتجات B2B صغيرة تصل لجمهور عالمي؛ وكالات تبني تطبيقات "
            "نيابة عن العملاء."
        ),
        "caps": (
            "القدرات الأساسية: ChatGPT App Directory؛ تقديم مطوّرين؛ "
            "مراجعة ونشر؛ تكامل داخل المحادثة؛ 17 ديسمبر 2025؛ شركاء "
            "أوليون؛ مناسب للمطوّرين والوكالات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «تطبيق ChatGPT MVP» — وظيفة واحدة "
            "حاسمة بالعربية + تقديم للمراجعة — خلال 14–21 يومًا "
            "بـ3500–14500 دولار لشركة ناشئة أو قسم رقمي."
        ),
        "money_title": "💡 كيف تربح من OpenAI ChatGPT App Directory Arabic؟",
        "money": [
            "<strong>بناء وتقديم تطبيق ChatGPT لقطاع عربي (محاسبة، تعليم، خدمات):</strong> 14–21 يومًا — 3500–14500 دولار/عميل.",
            "<strong>اشتراك شهري: صيانة التكامل وتحديثات السياسات:</strong> — 420–1750 دولار/تطبيق/شهر.",
            "<strong>ورشة «أول تطبيقك في ChatGPT» للفرق التقنية العربية:</strong> — 72–285 دولار/مقعد.",
            "<strong>قائمة تحقق عربية للمراجعة والامتثال قبل التقديم:</strong> — 55–210 دولار.",
        ],
        "tags": ["OpenAI", "ChatGPT", "Apps", "Marketplace", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 24 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 24 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 24 ديسمبر 2026 — 12 منتصف الليل (UTC)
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
    readme = ROOT / "README.md"
    new = f"news/{FILE_STEM}.html"
    encoded = FILE_STEM.replace(" ", "%20")
    content = readme.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/{encoded}.html) — أحدث إصدار #{EDITION_NUM} ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if FILE_STEM in line:
                print(f"README already points to latest: {readme}")
                return
            lines[i] = new_line
            break
    else:
        raise SystemExit("ERROR: could not find README latest edition line")
    with open(readme, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Written: {readme}")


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