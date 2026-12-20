#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 363-20-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 363
FILE_STEM = f"{EDITION_NUM}-20-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Gemini Live 1 Arabic · Meta Muse Video 2 Image 2 Arabic · "
    "OpenAI Dot Apple Watch Arabic · Anthropic Claude Home Screen Widgets Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Gemini Live 1 Arabic الذي يُعطي مطوّريك صوتًا وفيديو حقيقيًا "
    "مزدوج الاتجاه بأكثر من 2000 صوت و70 لغة على Gemini API، إلى Meta Muse "
    "Video 2 وImage 2 Arabic اللذين يُنتجان مقاطع حتى 30 ثانية بصوت متزامن "
    "ويصلان واتساب وإنستغرام وماسنجر، ومن OpenAI Dot on Apple Watch Arabic "
    "الذي يُجيب نقّالك من المعصم دون إخراج الهاتف، إلى Anthropic Claude "
    "Home Screen Widgets Arabic التي تبني ويدجت iPhone أو Android من محادثة "
    "واحدة — أربع قصص مسائية في 20 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا "
    "يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء المطوّرين وصنّاع المحتوى وروّاد الخدمات: اليوم الصوت يصبح واجهة "
    "برمجية جاهزة للإنتاج، والفيديو القصير يحمل سعرًا واضحًا لكل ثانية، "
    "والساعة الذكية تُعيد تعريف «الوكيل في الجيب»، والويدجت يصبح منتجًا "
    "تبيعه لعملائك لا مجرد لعبة واجهة. أربع أخبار عالمية بأسلوب عربي جذّاب، "
    "مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل غروب الشمس."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Gemini Live 1 Arabic: صوت وفيديو للمطوّرين — "
            "Gemini Live Duplex 1 يشاهد إطارًا في الثانية ويتكلم على خط زمني واحد!"
        ),
        "lead": (
            "«بنينا تطبيق دعم بالصوت — لكن التأخير يُقتل التجربة». في 16 ديسمبر "
            "2026، أطلقت <strong>Google</strong> "
            "<strong>Google Gemini Live 1 Arabic</strong> كنموذج صوتي وفيديوي "
            "للإنتاج عبر <strong>Gemini API</strong> و<strong>AI Studio</strong>: "
            "أكثر من <strong>70 لغة</strong> وأكثر من <strong>2000 صوتًا</strong>، "
            "على الطبقات المجانية والمدفوعة. الإصدار "
            "<strong>Gemini Live Duplex 1</strong> يستمع ويشاهد "
            "<strong>إطارًا واحدًا في الثانية</strong> ويتحدث في آنٍ واحد — "
            "مع إمكانية المقاطعة كالمحادثة البشرية. للفرق العربية التي تبني "
            "مساعدين لقطاع التعليم أو الصحة أو التجزئة: لا حاجة لبناء pipeline "
            "صوت من الصفر؛ ادمج Live 1 في تطبيقك أو مركز اتصالك الرقمي."
        ),
        "why": (
            "لماذا يهمّك: مدارس لغات تُقدّم تدريبًا محادثةً حيًا؛ عيادات "
            "تشرح إجراءً بصريًا مع مريض كبير السن؛ متاجر إلكترونية تُرشد "
            "العميل أثناء تركيب جهاز عبر كاميرا الهاتف."
        ),
        "caps": (
            "القدرات الأساسية: Gemini Live 1؛ Duplex 1؛ 70+ لغة؛ 2000+ صوت؛ "
            "Gemini API مجاني ومدفوع؛ AI Studio؛ 16 ديسمبر 2026؛ فيديو + صوت؛ "
            "مناسب للمطوّرين ومراكز الاتصال الرقمية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع دعم Gemini Live» — بروتوتايب تطبيق "
            "صوتي ثنائي الاتجاه + قياس زمن الاستجابة — خلال 8–12 يومًا "
            "بـ2200–9800 دولار لشركة ناشئة أو بنك تجزئة."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Live 1 Arabic؟",
        "money": [
            "<strong>بناء تطبيق دعم صوتي/فيديو على Gemini Live Duplex 1:</strong> 8–12 يومًا — 2200–9800 دولار/عميل.",
            "<strong>اشتراك تشغيل شهري: مراقبة جودة الصوت وتكلفة API:</strong> — 450–2100 دولار/مؤسسة/شهر.",
            "<strong>ورشة «من WebRTC إلى Gemini Live» لفرق الهندسة:</strong> — 55–220 دولار/مقعد.",
            "<strong>حزمة سيناريوهات عربية لقطاعات (تعليم، سياحة، تجزئة):</strong> — 70–280 دولار/مجال.",
        ],
        "tags": ["Google", "Gemini Live", "Duplex", "API", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Meta Muse Video 2 وImage 2 Arabic: فيديو حتى 30 ثانية بصوت متزامن "
            "— 0.08 دولار/ثانية وصور بـ0.01 دولار على Meta Model API!"
        ),
        "lead": (
            "«الريلز جاهز لكن الموسيقى غير متطابقة والصورة الثابتة باهتة». في "
            "16 ديسمبر 2026، أعلنت <strong>Meta</strong> عن "
            "<strong>Meta Muse Video 2 Arabic</strong> و"
            "<strong>Muse Image 2 Arabic</strong>: نموذج فيديو يُنتج مقاطع "
            "حتى <strong>30 ثانية</strong> مع <strong>صوت متزامن</strong> "
            "ويُمدّد اللقطة بعد لقطة، ونموذج صور يصل إلى محادثات "
            "<strong>Meta AI</strong> على <strong>WhatsApp</strong> و"
            "<strong>Messenger</strong> و<strong>Instagram</strong>. "
            "للمطوّرين عبر <strong>Meta Model API</strong> التسعير "
            "<strong>0.08 دولار لكل ثانية فيديو</strong> و"
            "<strong>0.01 دولار لكل صورة</strong>. للوكالات العربية: "
            "حزمة إعلانات سوشيال كاملة — صورة حملة + ثلاثة مقاطع فيديو "
            "قصيرة — بسعر تكلفة واضح قبل بيعها للعميل بهامش ربح."
        ),
        "why": (
            "لماذا يهمّك: صنّاع محتوى يختصرون يوم تصوير إلى ساعة توليد؛ "
            "وكالات رمضان تُنتج عشرات الاختلافات لنفس المنتج؛ متاجر تربط "
            "واتساب مباشرة بتجربة بصرية دون استوديو."
        ),
        "caps": (
            "القدرات الأساسية: فيديو 30 ث + صوت؛ تمديد shot-by-shot؛ Image 2؛ "
            "WhatsApp وInstagram؛ Muse؛ API 0.08$/ث و0.01$/صورة؛ 16 ديسمبر "
            "2026؛ مناسب للإعلانات والمحتوى."
        ),
        "creators": (
            "للمبدعين العرب: باقة «حملة Muse أسبوع» — 12 صورة + 4 فيديوهات "
            "15 ثانية + مراجعتان — خلال 4–6 أيام بـ650–3200 دولار لعلامة "
            "محلية أو مطعم سلسلة."
        ),
        "money_title": "💡 كيف تربح من Meta Muse Video 2 Image 2 Arabic؟",
        "money": [
            "<strong>باقة حملة سوشيال: صور + فيديوهات قصيرة بصوت متزامن:</strong> 4–6 أيام — 650–3200 دولار/علامة.",
            "<strong>اشتراك شهري لصناع المحتوى: دفعة فيديو أسبوعية بمراجعات:</strong> — 280–1400 دولار/قناة/شهر.",
            "<strong>ورشة «تسعير فيديو AI لكل ثانية» لوكالات الإعلان:</strong> — 45–180 دولار/مقعد.",
            "<strong>قوالب برومبت عربية لقطاعات (مطاعم، عقار، موضة):</strong> — 55–220 دولار/مجال.",
        ],
        "tags": ["Meta", "Muse Video", "Muse Image", "WhatsApp", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "OpenAI Dot on Apple Watch Arabic: اقرأ واترك واتصل بـDot "
            "من ساعتك — watchOS 26+ دون الهاتف بجانبك لـPlus وPro وBusiness!"
        ),
        "lead": (
            "«المكالمة مهمة لكن الهاتف في الحقيبة واليد مشغولة». في 17 ديسمبر "
            "2026، أطلقت <strong>OpenAI</strong> "
            "<strong>OpenAI Dot on Apple Watch Arabic</strong>: تطبيق "
            "<strong>Dot</strong> على <strong>Apple Watch</strong> مع "
            "<strong>watchOS 26</strong> أو أحدث يتيح <strong>القراءة</strong> "
            "و<strong>الإملاء</strong> و<strong>الاتصال</strong> بمساعدك "
            "<strong>Dot</strong> دون أن يكون <strong>iPhone</strong> قريبًا "
            "من المعصم. متاح لمستخدمي <strong>ChatGPT Plus</strong> و"
            "<strong>Pro</strong> و<strong>Business</strong> من عمر "
            "<strong>18</strong> فأكثر. يُكمّل عائلة Dot الاستباقية مع "
            "<strong>Skydive</strong> على المكتب و<strong>GPT-Live-1.2</strong> "
            "على الهاتف: مساعد واحد، ثلاث شاشات مختلفة. للمستقلين العرب في "
            "الوقت والحركة: بِع إعداد Dot كخدمة «مكتب على المعصم»."
        ),
        "why": (
            "لماذا يهمّك: مندوبو مبيعات ميدانيون يُسجلون ملاحظات أثناء الزيارة؛ "
            "أطباء وممرضون يطلبون تلخيصًا سريعًا بين الجولات؛ مدربون يُراجعون "
            "خطط تدريب أثناء المشي."
        ),
        "caps": (
            "القدرات الأساسية: Apple Watch؛ watchOS 26+؛ قراءة وإملاء واتصال؛ "
            "بلا iPhone قريب؛ Plus وPro وBusiness؛ 18+؛ 17 ديسمبر 2026؛ "
            "Dot استباقي؛ مناسب للميدان والمهنيين المتحركين."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «Dot للمندوب» — إعداد مساعد، اختصارات صوتية، "
            "وسياسة خصوصية — خلال 3–5 أيام بـ350–1800 دولار لشركة توزيع أو "
            "فريق مبيعات 10–40 شخصًا."
        ),
        "money_title": "💡 كيف تربح من OpenAI Dot on Apple Watch Arabic؟",
        "money": [
            "<strong>إعداد Dot على Apple Watch لفرق ميدانية + تدريب يوم واحد:</strong> 3–5 أيام — 350–1800 دولار/فريق.",
            "<strong>اشتراك دعم شهري: تحديث الاختصارات ومراجعة السجلات:</strong> — 120–600 دولار/فريق/شهر.",
            "<strong>ورشة «مكتب على المعصم» للمستقلين والمبيعات:</strong> — 40–160 دولار/مقعد.",
            "<strong>دليل عربي لسياسات الاستخدام في بيئات العمل (صحة، مالية):</strong> — 50–200 دولار.",
        ],
        "tags": ["OpenAI", "Dot", "Apple Watch", "Wearable", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic Claude Home Screen Widgets Arabic: اطلب من Claude ويدجت "
            "لشاشتك الرئيسية — 30 طلبًا يوميًا لكل ويدجت على Pro وMax وUltra!"
        ),
        "lead": (
            "«أريد عدّادًا لمشروعي على الشاشة الرئيسية — لكن لا أعرف Swift "
            "ولا Kotlin». في 14 ديسمبر 2026، أطلقت <strong>Anthropic</strong> "
            "<strong>Anthropic Claude Home Screen Widgets Arabic</strong> في "
            "نسخة تجريبية: تطلب من <strong>Claude</strong> في المحادثة أن "
            "يبني <strong>ويدجت</strong> لـ<strong>iPhone</strong> أو "
            "<strong>iPad</strong> أو <strong>Android</strong>، ثم تثبته على "
            "الشاشة الرئيسية. متاح لمشتركي <strong>Pro</strong> و"
            "<strong>Max</strong> و<strong>Ultra</strong> <strong>دون رسوم "
            "إضافية</strong>، مع <strong>30 طلبًا يوميًا لكل ويدجت</strong>. "
            "للمبدعين العرب: لا تبِع «تطبيقًا كاملًا» فقط — بِع «ويدجت مخصص "
            "للعلامة» (مؤشر مبيعات، عد تنازلي لإطلاق، لوحة دعم) يُحدَّث من "
            "Claude بجملة واحدة."
        ),
        "why": (
            "لماذا يهمّك: مدربون يبيعون ويدجت تتبع عادات لعملائهم؛ وكالات "
            "تُقدّم ويدجت حملة لعميل إطلاق منتج؛ مجتمعات تعليمية تُنشئ "
            "لوحات متابعة جماعية بسرعة."
        ),
        "caps": (
            "القدرات الأساسية: ويدجت iOS وAndroid؛ من المحادثة؛ Pro/Max/Ultra؛ "
            "30 طلب/يوم/ويدجت؛ 14 ديسمبر 2026؛ تجريبي؛ بدون رسوم إضافية؛ "
            "مناسب للعلامات والمجتمعات."
        ),
        "creators": (
            "للمبدعين العرب: منتج «ويدجت إطلاق أسبوع» — تصميم + تثبيت + شرح "
            "تحديث يومي — خلال 2–4 أيام بـ280–1400 دولار لشركة ناشئة أو فعالية."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Home Screen Widgets Arabic؟",
        "money": [
            "<strong>ويدجت مخصص لإطلاق أو حملة + تدريب عميل على التحديث:</strong> 2–4 أيام — 280–1400 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث محتوى الويدجت ومراقبة الاستخدام:</strong> — 90–450 دولار/علامة/شهر.",
            "<strong>ورشة «من الفكرة إلى الشاشة الرئيسية» لغير المبرمجين:</strong> — 35–140 دولار/مقعد.",
            "<strong>مجموعة ويدجت قوالب للقطاعات (لياقة، تعليم، تجزئة):</strong> — 60–240 دولار/حزمة.",
        ],
        "tags": ["Anthropic", "Widgets", "Claude", "Mobile", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 20 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 20 ديسمبر 2026</span>
        <span>🌆 04 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 20 ديسمبر 2026 — 04 مساءً (UTC)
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