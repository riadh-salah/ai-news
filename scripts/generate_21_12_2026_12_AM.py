#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 364-21-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 364
FILE_STEM = f"{EDITION_NUM}-21-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Flow Agent Arabic · DeepSeek V4.1 Flash Arabic · "
    "Anthropic Sign in with Claude Arabic · FLUX 3.1 Video Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Flow Agent Arabic الذي يُخطّط ويُصوّر ويُحرّر فيديوًا متعدد "
    "اللقطات حتى 60 ثانية في خيط محادثة واحد مع صوت وموسيقى Lyria، إلى "
    "DeepSeek V4.1 Flash Arabic الذي يُشغّل الحاسوب ويُجري أدوات متوازية "
    "عبر API دون تغيير التسعير، ومن Anthropic Sign in with Claude Arabic "
    "الذي يُسجّل المستخدم في 22 إضافة بنقرة واحدة دون مشاركة رصيد الخطة، "
    "إلى FLUX 3.1 Video Arabic الذي يُحوّل صورًا ومقاطع وصوتًا إلى فيديو "
    "متسق للشخصية والمنتج — أربع قصص ليلية في 21 ديسمبر 2026 لمن يريد "
    "أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "منتصف ليل صنّاع الفيديو والمطوّرين وروّاد الخدمات: اليوم المخرج الرقمي "
    "يصبح وكيلًا يُخطّط اللقطات ويُصلّحها دون إعادة التصوير من الصفر، "
    "والوكيل المفتوح يقترب من استخدام الحاسوب الحقيقي، وتسجيل الدخول "
    "يتحول إلى منتج SaaS تبيعه لعملائك، والفيديو المرجعي يُباع لعلامات "
    "تحتاج ثباتًا بصريًا. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق "
    "ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل أذان الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Flow Agent Arabic: فيديو حتى 60 ثانية متعدد اللقطات "
            "— تخطيط وصوت وموسيقى Lyria وتعديلات موجّهة دون البدء من جديد!"
        ),
        "lead": (
            "«كل لقطة جميلة وحدها — لكن الحملة تحتاج قصة متصلة». في 15 ديسمبر "
            "2026، أعادت <strong>Google</strong> تصميم وكيل "
            "<strong>Google Flow Agent Arabic</strong> داخل "
            "<strong>Google Flow</strong>: يُخطّط ويُولّد ويُسجّل الصوت "
            "ويُحرّر مقاطع <strong>متعددة اللقطات</strong> حتى "
            "<strong>60 ثانية</strong> في <strong>خيط محادثة واحد</strong>. "
            "وضعا <strong>Standard</strong> و<strong>Deep Thinking</strong> "
            "يُساعدان على إنتاجات أطول: قائمة لقطات، مراجع بصرية، سرد متعدد "
            "اللقطات، مزامنة مع <strong>Lyria</strong>، موشن غرافيك للشعار، "
            "وتعديلات على نص البطاقة أو توقيت الصوت دون إعادة المشروع كاملًا. "
            "الوصول المبكر لمشتركي <strong>Google AI Ultra</strong> على "
            "<strong>الويب</strong> عبر flow.google.com؛ تخطيط الوكيل "
            "<strong>دون تكلفة إضافية</strong> خلال المعاينة بينما الصور "
            "والفيديو تستهلك رصيد Flow المعتاد. للوكالات العربية: بِع "
            "«فيديو إطلاق 60 ثانية» كمنتج أسبوعي لا كمقطع واحد عشوائي."
        ),
        "why": (
            "لماذا يهمّك: علامات إقلاع منتج تختصر أسبوع مونتاج؛ وكالات سياحة "
            "تُنتج ثلاث نسب (16:9 و9:16 و1:1) من مشروع واحد؛ مدربون يُضيفون "
            "شرحًا مرئيًا لدورة دون استوديو."
        ),
        "caps": (
            "القدرات الأساسية: فيديو 60 ث متعدد اللقطات؛ خيط واحد؛ صوت "
            "وLyria؛ موشن غرافيك؛ تعديلات موجّهة؛ Ultra ويب؛ 15 ديسمبر "
            "2026؛ توسيع 2027؛ مناسب للحملات والإطلاقات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع Flow إطلاق» — بريف علامة + ثلاث "
            "نسب تصدير + جولتان مراجعة — خلال 5–8 أيام بـ1200–5800 دولار "
            "لشركة ناشئة أو متجر إلكتروني."
        ),
        "money_title": "💡 كيف تربح من Google Flow Agent Arabic؟",
        "money": [
            "<strong>فيديو إطلاق 60 ثانية متعدد اللقطات + ثلاث نسب سوشيال:</strong> 5–8 أيام — 1200–5800 دولار/حملة.",
            "<strong>اشتراك شهري: دفعتان فيديو مع مراجعة بشرية للعلامة:</strong> — 450–2200 دولار/عميل/شهر.",
            "<strong>ورشة «من الفكرة إلى قائمة لقطات في Flow» لصنّاع المحتوى:</strong> — 50–200 دولار/مقعد.",
            "<strong>قوالب بريف عربية (إطلاق، عقار، مطاعم):</strong> — 65–260 دولار/مجال.",
        ],
        "tags": ["Google", "Flow", "Video", "Ultra", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "DeepSeek V4.1 Flash Arabic: استخدام حاسوب أقوى ونداءات أدوات "
            "متوازية — تحديث 14 ديسمبر على الويب والتطبيق وdeepseek-flash!"
        ),
        "lead": (
            "«الوكيل يتوقف عند كل خطوة — والعميل ينتظر». في 14 ديسمبر 2026، "
            "أطلقت <strong>DeepSeek</strong> "
            "<strong>DeepSeek V4.1 Flash Arabic</strong> كتحديث لـ"
            "<strong>DeepSeek-V4.1-Flash-1214</strong>: قدرات "
            "<strong>computer use</strong> أقوى للمهام طويلة الأفق، مع "
            "<strong>نداءات أدوات متوازية</strong> تُقلّل زمن إنجاز سير العمل. "
            "DeepSeek تُؤكد أن <strong>تسعير API لم يتغيّر</strong> وأن "
            "المعرّف في الواجهة البرمجية يبقى "
            "<strong>deepseek-flash</strong> على الويب والتطبيق وواجهة "
            "المطوّرين. للفرق العربية التي تبني أتمتة دعم أو بحث أو تحليل "
            "مستندات: نموذج سريع بأسعار تنافسية يقترب أكثر من «موظف رقمي» "
            "يُحرّك المتصفح والأدوات — بشرط سياسات موافقة واضحة."
        ),
        "why": (
            "لماذا يهمّك: شركات تقنية تُختبر وكلاء داخلية بمهام 30–90 دقيقة؛ "
            "مكاتب محتوى تُجمع مصادر من عدة مواقع دفعة واحدة؛ متاجر تُراقب "
            "منافسين وتُلخّص تغييرات الأسعار آلياً."
        ),
        "caps": (
            "القدرات الأساسية: V4.1 Flash؛ computer use؛ أدوات متوازية؛ "
            "deepseek-flash؛ API دون تغيير سعر؛ 14 ديسمبر 2026؛ ويب وتطبيق؛ "
            "مناسب للأتمتة والوكلاء الداخلية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل Flash أسبوع» — ثلاث مهام محددة "
            "(تجميع، تقرير، إشعار) + حوكمة موافقات — خلال 7–12 يومًا "
            "بـ1800–9200 دولار لشركة خدمات أو fintech صغيرة."
        ),
        "money_title": "💡 كيف تربح من DeepSeek V4.1 Flash Arabic؟",
        "money": [
            "<strong>بناء وكيل داخلي بثلاث مهام + سياسة موافقات:</strong> 7–12 يومًا — 1800–9200 دولار/عميل.",
            "<strong>تشغيل شهري: مراقبة تكلفة API ومراجعة عينات مهام:</strong> — 380–1750 دولار/فريق/شهر.",
            "<strong>ورشة «وكيل اقتصادي دون فاتورة مفاجئة» للمؤسسات:</strong> — 55–210 دولار/مقعد.",
            "<strong>قوائم تحقق عربية لمهام مسموحة وممنوعة على الحاسوب:</strong> — 45–180 دولار.",
        ],
        "tags": ["DeepSeek", "Flash", "Agents", "API", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic Sign in with Claude Arabic: تسجيل دخول واحد "
            "لـ22 إضافة — هوية فقط دون مشاركة رصيد Pro أو Max مع التطبيق!"
        ),
        "lead": (
            "«Claude اقترح Zapier — فتوقفت عند إنشاء حساب جديد». في 16 ديسمبر "
            "2026، أطلقت <strong>Anthropic</strong> "
            "<strong>Anthropic Sign in with Claude Arabic</strong> في نسخة "
            "<strong>تجريبية</strong>: يُسجّل المستخدم في الإضافات والتطبيقات "
            "المدعومة بحساب <strong>Claude</strong> الحالي دون كلمة مرور "
            "منفصلة. عند الإطلاق أكثر من <strong>22 إضافة</strong> منها "
            "<strong>Airtable</strong> و<strong>Zapier</strong> و"
            "<strong>Vercel</strong> و<strong>Supabase</strong> و"
            "<strong>WordPress.com</strong> و<strong>Wix</strong>، مع "
            "<strong>HubSpot</strong> و<strong>Plaud</strong> قريبًا. متاح "
            "لخطط <strong>Free</strong> و<strong>Pro</strong> و"
            "<strong>Max</strong> و<strong>Ultra</strong> و<strong>Team</strong> "
            "لإنشاء الحساب وتسجيل الدخول <strong>فقط</strong> — بلا مشاركة "
            "محادثات أو ملفات أو <strong>رصيد الخطة</strong> مع التطبيق، على "
            "عكس نماذج تسجيل دخول أخرى تربط الاستهلاك. للمطوّرين العرب: "
            "أضف الخيار من <strong>Claude Console</strong> واختبر حتى "
            "<strong>10 مستخدمين</strong> قبل النشر."
        ),
        "why": (
            "لماذا يهمّك: قلّ ترك المستخدم عند ربط أداة؛ شركات SaaS ترفع "
            "معدل التحويل في التسجيل؛ فرق داخلية تُبسّط onboarding للإضافات "
            "عبر سياسة موحّدة."
        ),
        "caps": (
            "القدرات الأساسية: Sign in with Claude؛ 22+ إضافة؛ Console؛ "
            "10 مستخدمين اختبار؛ Free إلى Team؛ تسجيل فقط؛ 16 ديسمبر 2026؛ "
            "بلا رصيد مشترك؛ مناسب للمطوّرين والمنصات."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «تفعيل تسجيل Claude في أسبوع» — تطبيق "
            "Console + صفحة موافقة عربية/إنجليزية + مراجعة خصوصية — خلال "
            "4–7 أيام بـ950–4800 دولار لمنصة B2B ناشئة."
        ),
        "money_title": "💡 كيف تربح من Anthropic Sign in with Claude Arabic؟",
        "money": [
            "<strong>دمج Sign in with Claude + صفحة موافقات ثنائية اللغة:</strong> 4–7 أيام — 950–4800 دولار/منتج.",
            "<strong>اشتراك شهري: مراقبة طلبات النطاق وتحديث سياسة الخصوصية:</strong> — 200–900 دولار/عميل/شهر.",
            "<strong>ورشة «تسجيل دخول ذكي دون مشاركة الرصيد» للمنتجات:</strong> — 45–175 دولار/مقعد.",
            "<strong>قوالب نصوص موافقة عربية متوافقة مع GDPR محلي:</strong> — 60–240 دولار.",
        ],
        "tags": ["Anthropic", "Sign in", "Plugins", "SaaS", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "FLUX 3.1 Video Arabic: من مرجع صورة وفيديو وصوت إلى فيديو "
            "بصوت — ثبات شخصية ومنتج عبر اللقطات على BFL API!"
        ),
        "lead": (
            "«الإعلان يحتاج نفس الوجه في خمس مشاهد — لكن كل توليد يغيّر "
            "الملامح». في 9 ديسمبر 2026، أعلنت <strong>Black Forest Labs</strong> "
            "عن <strong>FLUX 3.1 Video Arabic</strong> كنموذج "
            "<strong>reference-to-video</strong>: يجمع "
            "<strong>صورًا ومقاطع وصوتًا</strong> في طلب واحد ليُنتج "
            "<strong>فيديو مع صوت</strong> مع الحفاظ على ثبات الشخصيات "
            "والمنتجات من لقطة إلى أخرى. متاح عبر <strong>BFL API</strong> "
            "بإعدادات سرعة وجودة. للوكالات العربية في الموضة والعقار "
            "والإلكترونيات: بِع «حزمة ثبات بصري» — مرجع علامة + ثلاثة "
            "مشاهد سردية — قبل موسم التخفيضات والعروض الموسمية."
        ),
        "why": (
            "لماذا يهمّك: علامات موضة تُكرّر عارضة واحدة في سياقات مختلفة؛ "
            "مطوّرون عقاريون يُظهرون نفس الوحدة بزوايا متعددة؛ متاجر "
            "إلكترونية تُنتج فيديو منتج دون جلسة تصوير أسبوعية."
        ),
        "caps": (
            "القدرات الأساسية: reference-to-video؛ صورة وفيديو وصوت؛ ثبات "
            "شخصية؛ BFL API؛ سرعة/جودة؛ 9 ديسمبر 2026؛ صوت مدمج؛ مناسب "
            "للإعلان والتجزئة."
        ),
        "creators": (
            "للمبدعين العرب: منتج «ثلاث مشاهد FLUX» — مرجع علامة + سيناريو "
            "قصير + مراجعتان — خلال 3–5 أيام بـ780–3900 دولار لعلامة محلية "
            "أو سلسلة مطاعم."
        ),
        "money_title": "💡 كيف تربح من FLUX 3.1 Video Arabic؟",
        "money": [
            "<strong>حزمة ثلاث مشاهد فيديو بمرجع ثابت للعلامة:</strong> 3–5 أيام — 780–3900 دولار/عميل.",
            "<strong>اشتراك شهري: دفعة فيديو أسبوعية + دليل مراجع علامة:</strong> — 320–1550 دولار/علامة/شهر.",
            "<strong>ورشة «مرجع بصري قبل البرومبت» لوكالات الإبداع:</strong> — 40–165 دولار/مقعد.",
            "<strong>مكتبة مراجع جاهزة لقطاعات (عطور، عقار، أجهزة):</strong> — 55–230 دولار/حزمة.",
        ],
        "tags": ["FLUX", "BFL", "Video", "Reference", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 21 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 21 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 21 ديسمبر 2026 — 12 منتصف الليل (UTC)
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