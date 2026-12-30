#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 391-30-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 391
FILE_STEM = f"{EDITION_NUM}-30-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI Codex Cloud iOS Preview Arabic · Google Nano Banana 3 Arabic · "
    "Sand.ai MAGI-2 Arabic · Vercel Auto Routing Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI Codex Cloud iOS Preview Arabic الذي يُشغّل معاينة iPhone وiPad حيّة من داخل السحابة بلا إعداد Xcode في البداية، إلى Google Nano Banana 3 Arabic حيث تُقسَّم الصورة إلى طبقات قابلة للتحرير وتُرفَع حتى دقة 8K، ومن Sand.ai MAGI-2 Arabic نموذج فيديو وصوت ستيريو متزامن بأوزان مفتوحة يُولّد المشهد والمؤثرات في مرور واحد، إلى Vercel Auto Routing Arabic التي تُوجّه طلبات vercel/auto تلقائيًا إلى أفضل نموذج في فئته مع تثبيت الجلسة للحفاظ على الذاكرة المؤقتة — أربع قصص ليلية في 30 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "ليلة المطوّرين وصنّاع المحتوى ومبني الوكلاء: تطبيق iOS يُولَّد ويُختبَر من هاتفك، والتصميم يتحوّل إلى طبقات حقيقية لا صورة مسطّحة واحدة، والفيديو القصير صار يحمل صوتًا احترافيًا من prompt واحد، والبوابة السحابية اختارت النموذج عنك بلا عشرة مفاتيح API. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI Codex Cloud iOS Preview Arabic: معاينة iPhone وiPad حيّة "
            "من السحابة — صِف التطبيق وشاهد النتيجة على جوّالك فورًا!"
        ),
        "lead": (
            "«العميل يريد نموذجًا أوليًا على iOS غدًا — وفريقك لا يزال يُثبّت "
            "Xcode». في 28 ديسمبر 2026، أضافت <strong>OpenAI</strong> معاينات "
            "تطبيقات <strong>iPhone</strong> و<strong>iPad</strong> الحيّة إلى "
            "<strong>Codex Cloud</strong> ضمن اسم <strong>OpenAI Codex Cloud iOS "
            "Preview Arabic</strong> لمشتركي <strong>ChatGPT Plus</strong> و"
            "<strong>Pro</strong> و<strong>Business</strong> الذين يملكون وصول "
            "Codex Cloud: تصف التطبيق من الحاسوب أو الجوال، تُشغّل معاينة "
            "بجانب المحادثة وتطلب تعديلات دون إعداد بيئة Apple في البداية؛ "
            "على الهاتف تفتح المعاينة عبر رابط خاص من الدردشة. "
            "<strong>Android</strong> و<strong>Apple Watch</strong> غير مدعومين "
            "حاليًا، وبناء وتوقيع وتثبيت التطبيق الأصلي ما زال يتطلب "
            "<strong>Mac</strong> مع <strong>Xcode</strong>. لوكالات التطبيقات "
            "العربية: بِع «نموذج أولي iOS في 48 ساعة» كخدمة عرض قبل العقد."
        ),
        "why": (
            "لماذا يهمّك: يختصر حلقة الموافقة مع العملاء؛ يُقلّل تكلفة الاستكشاف "
            "قبل البرمجة الكاملة؛ يُبقي الوكيل السحابي في مسار واحد من الفكرة "
            "إلى شاشة جوّال؛ يناسب روّاد الأعمال والوكالات؛ يكمّل سجل Codex "
            "Cloud السابق ولا يستبدل بناء الإنتاج."
        ),
        "caps": (
            "القدرات الأساسية: Codex Cloud؛ معاينة iOS؛ iPhone؛ iPad؛ رابط خاص؛ "
            "Plus وPro وBusiness؛ 28 ديسمبر 2026؛ بدون Xcode في البداية؛ "
            "تعديلات تكرارية؛ Mac وXcode للإنتاج."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «نموذج أولي تطبيق iOS للعميل» — 3–5 أيام "
            "بـ1200–4800 دولار مع فيديو عرض بالعربية."
        ),
        "money_title": "💡 كيف تربح من Codex Cloud iOS Preview Arabic؟",
        "money": [
            "<strong>ورشة توليد نموذج أولي iOS من فكرة عربية:</strong> 3–5 أيام — 1200–4800 دولار/عميل.",
            "<strong>اشتراك شهري: تكرار المعاينة وتعديلات ما قبل العقد:</strong> — 380–1520 دولار/شهر.",
            "<strong>دليل 12 سيناريو معاينة من الجوال بالعربية:</strong> — 45–180 دولار.",
            "<strong>ورشة «اعرض التطبيق قبل كتابة سطر كود»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "Codex Cloud", "iOS", "Mobile", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Nano Banana 3 Arabic: تحرير صور بطبقات وخلفية شفافة "
            "— اتساق الشخصية عبر عدة جولات حتى 8K!"
        ),
        "lead": (
            "«الصورة جميلة لكني أريد فصل النص عن الخلفية دون Photoshop لساعات». "
            "في ديسمبر 2026، وسّعت <strong>Google</strong> جيل التحرير "
            "<strong>Nano Banana 3</strong> تحت اسم <strong>Google Nano Banana 3 "
            "Arabic</strong> في تدفقات الإبداع المرتبطة بـ<strong>Gemini API</strong> "
            "و<strong>AI Studio</strong> وتطبيق <strong>Gemini</strong> ومنصات "
            "الأعمال: تُقسّم المرئيات إلى <strong>طبقات قابلة للتحرير</strong>، "
            "تُولّد <strong>خلفيات شفافة</strong>، وتحافظ على <strong>اتساق "
            "الشخصية</strong> عبر تعديلات متعددة، مع <strong>تكبير حتى 8K</strong>. "
            "للمصممين والمسوّقين العرب: استوديو «حزمة علامة بصرية» من صورة "
            "واحدة — شعار بخلفية شفافة، نسخة سوشيال، ولافتة مطبوعة بنفس الهوية."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل الذكاء الاصطناعي من صورة واحدة إلى أصول متعددة؛ "
            "يقلّل الاعتماد على أدوات يدوية ثقيلة؛ مناسب للتجزئة والتعليم والفعاليات؛ "
            "يدعم سير عمل عربي-إنجليزي؛ يتماشى مع مسار Google نحو تحرير مهني."
        ),
        "caps": (
            "القدرات الأساسية: Nano Banana 3؛ طبقات؛ خلفية شفافة؛ اتساق شخصية؛ "
            "تكبير 8K؛ Gemini API؛ AI Studio؛ ديسمبر 2026؛ تحرير متعدد الجولات؛ "
            "تسويق وتصميم."
        ),
        "creators": (
            "للمبدعين العرب: باقة «10 أصول علامة من صورة واحدة» — أسبوع "
            "بـ900–3600 دولار لكل عميل تجزئة أو مطعم."
        ),
        "money_title": "💡 كيف تربح من Nano Banana 3 Arabic؟",
        "money": [
            "<strong>حزمة أصول علامة بصرية (شفاف + سوشيال + مطبوع):</strong> 5–7 أيام — 900–3600 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث مواسم وحملات بالطبقات:</strong> — 320–1280 دولار/شهر.",
            "<strong>قوالب 15 prompt تحرير بالعربية لقطاعات مختلفة:</strong> — 50–200 دولار.",
            "<strong>ورشة «من لقطة واحدة إلى حملة كاملة»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Google", "Nano Banana 3", "Image", "Design", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Sand.ai MAGI-2 Arabic: فيديو وصوت ستيريو 44.1 كيلوهرتز "
            "في مرور واحد — أوزان مفتوحة لصنّاع المحتوى الطموحين!"
        ),
        "lead": (
            "«الفيديو جاهز لكن المؤثرات الصوتية تأخرت أسبوعًا». في 28 ديسمبر "
            "2026، نشرت <strong>Sand.ai</strong> أوزان <strong>MAGI-2</strong> "
            "ضمن <strong>Sand.ai MAGI-2 Arabic</strong>: نموذج توليد صوت-فيديو "
            "بحوالي <strong>482 مليار</strong> معاملًا ونحو <strong>27 مليار</strong> "
            "نشط لكل رمز، يُنتج فيديو وصوتًا ستيريو متزامنًا بمعدل "
            "<strong>44.1 كيلوهرتز</strong> من نص أو إطار أول أو مراجع صورة "
            "وفيديو وصوت، بدقة <strong>540p</strong> أو <strong>720p</strong> "
            "وإطار <strong>25</strong> أو <strong>12.5</strong> في الثانية. "
            "الإعداد المرجعي يحتاج <strong>8 وحدات معالجة رسومات</strong> "
            "بذاكرة كبيرة؛ الاستدلال المكمّم مدعوم عبر أدوات مفتوحة. الترخيص "
            "المجتمعي يتطلب اتفاقًا منفصلاً للاستخدام التجاري — للمبدعين العرب: "
            "محتوى تجريبي وتقارير تقنية قبل العقود الكبرى."
        ),
        "why": (
            "لماذا يهمّك: يدمج الصورة والصوت في خط إنتاج واحد؛ يفتح تجارب "
            "للاستوديوهات الإقليمية؛ أوزان مفتوحة للبحث والتخصيص؛ تحدٍّ تقني "
            "واضح يبرر خدمات استضافة استدلال؛ مناسب للإعلانات القصيرة والموسيقى "
            "البصرية."
        ),
        "caps": (
            "القدرات الأساسية: MAGI-2؛ Sand.ai؛ فيديو؛ صوت ستيريو؛ 44.1 كيلوهرتز؛ "
            "أوزان مفتوحة؛ 28 ديسمبر 2026؛ 540p و720p؛ مراجع متعددة؛ ترخيص مجتمعي؛ "
            "استدلال مكمّم."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «مقطع إعلاني 30 ثانية بصوت متزامن» للعلامات "
            "الصغيرة — 7–14 يومًا بـ1600–6400 دولار عند توفر البنية."
        ),
        "money_title": "💡 كيف تربح من MAGI-2 Arabic؟",
        "money": [
            "<strong>إنتاج مقاطع قصيرة بصوت متزامن للحملات:</strong> 7–14 يومًا — 1600–6400 دولار/حملة.",
            "<strong>اشتراك شهري: استوديو استدلال مُدار للفرق الإبداعية:</strong> — 450–1800 دولار/شهر.",
            "<strong>دليل تقني «متى تختار MAGI-2 مقابل أدوات أخرى» بالعربية:</strong> — 55–220 دولار.",
            "<strong>ورشة «فيديو وصوت من prompt واحد»:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["Sand.ai", "MAGI-2", "Video", "Open Weights", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Vercel Auto Routing Arabic: معرّف vercel/auto يختار النموذج "
            "— فئات Light إلى Frontier مع تثبيت الجلسة بلا رسوم توجيه!"
        ),
        "lead": (
            "«اخترت نموذجًا رخيصًا ففشل في البرمجة، ثم انتقلت لنموذج باهظ "
            "وفاتورتك انفجرت». في 26 ديسمبر 2026، أطلقت <strong>Vercel</strong> "
            "تجربة <strong>Auto Routing</strong> العامة على <strong>AI Gateway</strong> "
            "تحت اسم <strong>Vercel Auto Routing Arabic</strong>: الطلبات إلى "
            "معرّف <strong>vercel/auto</strong> تُصنَّف أولًا بنموذج قرار داخلي "
            "إلى <strong>Light</strong> أو <strong>Standard</strong> أو "
            "<strong>Advanced</strong> أو <strong>Frontier</strong>، ثم تُوجَّه "
            "إلى أفضل نموذج مؤهل في الفئة حسب القدرة ثم السعر المُعدَّل بالذاكرة "
            "المؤقتة. <strong>تثبيت الجلسة</strong> يُبقي المحادثات متعددة "
            "الأدوار على نفس المزود لدفء الذاكرة المؤقتة، مع إمكانية التوجيه "
            "بلغة طبيعية وتسجيل كل قرار. يعمل مع <strong>AI SDK 6</strong> "
            "وموائمات OpenAI وAnthropic؛ <strong>لا رسوم توجيه إضافية</strong> "
            "في التجربة. لمطوري التطبيقات العربية: بوابة واحدة بدل عشرة عقود."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل هدر التكلفة والجودة؛ يُبسّط تشغيل الوكلاء "
            "متعددة الخطوات؛ يُسجّل القرارات للامتثال؛ يتحدّث مع إصدارات نماذج "
            "جديدة تلقائيًا؛ مناسب للشركات الناشئة التي تبني منتجات ذكاء "
            "اصطناعي عربية."
        ),
        "caps": (
            "القدرات الأساسية: Vercel؛ AI Gateway؛ vercel/auto؛ Auto Routing؛ "
            "Light وStandard وAdvanced وFrontier؛ تثبيت جلسة؛ AI SDK 6؛ "
            "26 ديسمبر 2026؛ بدون رسوم توجيه؛ تسجيل قرارات؛ OpenAI وAnthropic."
        ),
        "creators": (
            "للمبدعين العرب: تكامل Auto Routing في تطبيق SaaS عربي — 4–8 أيام "
            "بـ1400–5600 دولار مع لوحة مراقبة تكلفة."
        ),
        "money_title": "💡 كيف تربح من Vercel Auto Routing Arabic؟",
        "money": [
            "<strong>تكامل AI Gateway مع Auto Routing لتطبيقك:</strong> 4–8 أيام — 1400–5600 دولار/منتج.",
            "<strong>اشتراك شهري: مراقبة تكلفة وضبط توجيه بلغة طبيعية:</strong> — 350–1400 دولار/شهر.",
            "<strong>قالب بدء سريع «بوابة واحدة لعشرة نماذج» بالعربية:</strong> — 60–240 دولار.",
            "<strong>ورشة «لا تختر النموذج يدويًا بعد اليوم»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Vercel", "AI Gateway", "Auto Routing", "Developers", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 30 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 30 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 30 ديسمبر 2026 — 12 منتصف الليل (UTC)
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