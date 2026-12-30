#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 393-30-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 393
FILE_STEM = f"{EDITION_NUM}-30-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Alibaba Qwen-Audio-4 Arabic · Alibaba Qwen-Image-3.5 Arabic · "
    "ByteDance SeedWorld Arabic · Meta Muse Spark Open Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Alibaba Qwen-Audio-4 Arabic عائلة صوت ذكية تتحدّث وتستمع وتُركّب 138 لغة ودفعها أجزاء من التدريب على رقائق Zhenwu، إلى Alibaba Qwen-Image-3.5 Arabic مولّد صور يحافظ على التفاصيل بعد أكثر من مئة تعديل متتالي، ومن ByteDance SeedWorld Arabic عالم برمجي رباعي الأبعاد فيزياء وصوت وذاكرة طويلة لتدريب روبوتات وتصميم ألعاب، إلى Meta Muse Spark Open Arabic أقوى نموذج أمريكي مفتوح الأوزان يعمل على زوج من Mac Studio بمعالج M5 Ultra مع Apple — أربع قصص مسائية في 30 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء ما قبل المساء!"
)

HERO_SUB = (
    "مساء المبدعين وروّاد المحتوى ومشغّلي الاستوديوهات: صوت عربي احترافي من API واحد، وتحرير صور بلا تشويه بعد عشرات الجولات، وعوالم تفاعلية قابلة للبرمجة بدل فيديوهات ثابتة، ونموذج مفتوح يُشغَّل محليًا على أجهزة Apple للفرق التي تخشى السحابة. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Alibaba Qwen-Audio-4 Arabic: استماع وحديث وتوليف صوت "
            "— 138 لغة ودفع التدريب على رقائق Zhenwu!"
        ),
        "lead": (
            "«العميل يريد بودكاستًا بالعربية ونسخة إنجليزية وردًا فوريًا في المكالمة — وفريقك ثلاثة أشخاص». في 30 "
            "ديسمبر 2026، أطلقت <strong>Alibaba</strong> عائلة "
            "<strong>Alibaba Qwen-Audio-4 Arabic</strong>: ثلاثة نماذج صوتية — "
            "<strong>Live</strong> للمحادثة الفورية مع فهم السياق والنبرة ووقف الكلام، "
            "<strong>TTS</strong> لتوليف الكلام بـ138 لغة و24 لهجة (أول الترتيب في "
            "<strong>Artificial Analysis</strong> للإنجليزية في التوليف والاستنساخ)، "
            "و<strong>ASR</strong> للتعرف على الكلام. يدعم <strong>Live</strong> أوامر "
            "صوتية أثناء التشغيل — تعديل مهمة برمجة أو إلغاؤها دون إيقاف الجلسة. جزء من "
            "مرحلة ما بعد التدريب أُنجز على رقائق <strong>Zhenwu</strong> من فرع "
            "<strong>T-Head</strong>. التسعير يبدأ من نحو 0.18 يوان صيني (حوالي 0.027 "
            "دولار) للدقيقة للتفاعل الفوري عبر منصة <strong>Qwen API</strong>. للوكالات "
            "العربية: خط إنتاج صوتي واحد يخدم التعليم والألعاب والدعم."
        ),
        "why": (
            "لماذا يهمّك: يوحّد التوليف والنسخ والمحادثة؛ يقلّل تكلفة الدبلجة؛ يبرهن "
            "قدرة Alibaba على التدريب على رقائقها؛ مناسب لتطبيقات الصوت العربية "
            "المحلية؛ يتطلّب مراجعة حقوق الأصوات والموافقات."
        ),
        "caps": (
            "القدرات الأساسية: Qwen-Audio-4؛ Live وTTS وASR؛ 138 لغة؛ Zhenwu؛ "
            "Artificial Analysis؛ Qwen API؛ أوامر صوتية؛ 30 ديسمبر 2026؛ توليف "
            "واستنساخ."
        ),
        "creators": (
            "للمبدعين العرب: باقة «قناة بودكاست ثنائية اللغة بالصوت الذكي» — "
            "5–7 أيام بـ1200–4800 دولار."
        ),
        "money_title": "💡 كيف تربح من Alibaba Qwen-Audio-4 Arabic؟",
        "money": [
            "<strong>ربط Qwen-Audio-4 بتطبيق دعم أو تعليم صوتي:</strong> 5–7 أيام — 1200–4800 دولار/مشروع.",
            "<strong>اشتراك شهري: مراقبة الجودة وضبط الأصوات واللهجات:</strong> — 350–1400 دولار/شهر.",
            "<strong>مكتبة 12 شخصية صوتية عربية معتمدة للعلامات:</strong> — 60–240 دولار.",
            "<strong>ورشة «من النص إلى صوت احترافي في ساعة»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Alibaba", "Qwen", "Audio", "TTS", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Alibaba Qwen-Image-3.5 Arabic: تحرير صور متعدد الجولات "
            "— أكثر من 100 تعديل دون تشويه ما لم تلمسه!"
        ),
        "lead": (
            "«عدّلت الخلفية خمس مرات فاختفى الشعار — والعميل غاضب». في 30 ديسمبر 2026، "
            "أطلق فريق <strong>Qwen</strong> <strong>Alibaba Qwen-Image-3.5 Arabic</strong>: "
            "نموذج توليد وتحرير صور أسرع من سابقه، يتبع التعليمات بدقة أعلى ويحافظ على "
            "أجزاء الصورة التي لم تُطلب تغييرها — حتى بعد أكثر من <strong>100</strong> "
            "جولة تحرير متتالية (المشكلة القديمة كانت تظهر بعد 3–5 تعديلات). يدعم "
            "توليدًا من نص أو من صورة، تحريرًا متعدد الأدوار، حتى <strong>10</strong> "
            "صور مرجعية، وخلفيات شفافة أصلية. متاح عبر "
            "<strong>Model Studio</strong> و<strong>QwenCloud</strong> من نحو 0.012 "
            "دولار للصورة. للمصممين العرب: مسار إعلانات ومنتجات دون إعادة بناء الملف "
            "من الصفر كل مساء."
        ),
        "why": (
            "لماذا يهمّك: يُصلح ألم الوكالات في تحرير المنتجات؛ يقلّل إعادة التصوير؛ "
            "يتنافس مع أقوى مولّدات الصور؛ مناسب لتجارة إلكترونية وعلامات محلية؛ "
            "يحتاج سياسة حقوق الصور المرجعية."
        ),
        "caps": (
            "القدرات الأساسية: Qwen-Image-3.5؛ تحرير متعدد؛ 10 مراجع؛ شفافية؛ "
            "Model Studio؛ QwenCloud؛ 30 ديسمبر 2026؛ حفظ التفاصيل؛ توليد صور."
        ),
        "creators": (
            "للمبدعين العرب: خط إنتاج «كتالوج منتجات 200 صورة محرّرة بالوكيل» — "
            "أسبوع بـ1500–6000 دولار."
        ),
        "money_title": "💡 كيف تربح من Alibaba Qwen-Image-3.5 Arabic؟",
        "money": [
            "<strong>إعداد سير عمل تحرير منتجات عبر Qwen-Image-3.5:</strong> 4–6 أيام — 1500–6000 دولار/علامة.",
            "<strong>اشتراك شهري: مراجعة جودة وضبط قوالب المرجع:</strong> — 400–1600 دولار/شهر.",
            "<strong>حزمة 50 قالب تحرير (إعلان، عبوة، سوشيال) بالعربية:</strong> — 70–280 دولار.",
            "<strong>ورشة «تحرير بلا كارثة بعد الجولة العاشرة»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Alibaba", "Qwen", "Image", "Editing", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "ByteDance SeedWorld Arabic: عالم رباعي الأبعاد قابل للبرمجة "
            "— فيزياء وصوت وذاكرة طويلة وتدريب روبوتات!"
        ),
        "lead": (
            "«الفيديو جميل لكن الكرة لا ترتد كما يجب — والروبوت لا يتعلّم». في 30 "
            "ديسمبر 2026، أطلقت <strong>ByteDance</strong> <strong>ByteDance SeedWorld "
            "Arabic</strong>، نموذج عالم «قابل للبرمجة»: يبني مشاهد ثلاثية الأبعاد مع "
            "<strong>فيزياء</strong> و<strong>صوت</strong> وتحكّم منفصل في المكان والزمن "
            "والتفاعل — من نص أو صورة أو فيديو أو رسم أو شكل ثلاثي الأبعاد. تُحدَّد "
            "مسارات الحركة وزوايا الكاميرا والأحداث؛ الذاكرة تحافظ على الأشياء حتى بعد "
            "خروجها من الإطار؛ التفاعل اللحظي بلوحة المفاتيح والفأرة وتعليمات لغة طبيعية. "
            "معاينة <strong>SeedWorld 1.0</strong> بدعوة للشركاء مع قائمة انتظار عامة؛ "
            "تجارب مبكرة رفعت نجاح روبوتات حقيقية بعد تدريب سياسات "
            "<strong>VLA</strong> داخل المحاكي. للمبدعين العرب: استوديو عوالم تفاعلية "
            "لتعليم وتسويق وألعاب واقع معزّز دون بناء محرك فيزياء من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يجمع التوليد والمحاكاة والتعلم المعزّز؛ يخدم الألعاب والتصميم "
            "والروبوتات؛ وصول محدود الآن يخلق فرصة استشارات مبكرة؛ يتطلّب عتادًا قويًا "
            "للتدريب؛ ليس بديلاً عن تصوير منتج حقيقي."
        ),
        "caps": (
            "القدرات الأساسية: SeedWorld؛ ByteDance؛ 4D؛ فيزياء وصوت؛ ذاكرة طويلة؛ "
            "برمجة مشهد؛ VLA وروبوتات؛ قائمة انتظار؛ 30 ديسمبر 2026؛ محاكاة تفاعلية."
        ),
        "creators": (
            "للمبدعين العرب: عرض تجريبي «عالم تعليمي تفاعلي لعلامة واحدة» عبر SeedWorld — "
            "10–14 يومًا بـ2500–10000 دولار."
        ),
        "money_title": "💡 كيف تربح من ByteDance SeedWorld Arabic؟",
        "money": [
            "<strong>تصميم عالم تفاعلي للعلامة أو المعرض الافتراضي:</strong> 10–14 يومًا — 2500–10000 دولار/مشروع.",
            "<strong>اشتراك شهري: صيانة المشهد وتحديث الفيزياء والأحداث:</strong> — 520–2080 دولار/شهر.",
            "<strong>دليل «من الفكرة إلى عالم 4D قابل للبرمجة» بالعربية:</strong> — 55–220 دولار.",
            "<strong>ورشة عوالم تفاعلية للمصممين والمطوّرين:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["ByteDance", "SeedWorld", "4D", "Simulation", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Meta Muse Spark Open Arabic: أقوى نموذج أمريكي مفتوح الأوزان "
            "— يعمل على Mac Studio المزدوج مع Apple!"
        ),
        "lead": (
            "«نريد نموذجًا قويًا لكن البيانات لا تغادر المكتب». في 30 ديسمبر 2026، "
            "أعلنت <strong>Meta</strong> عن <strong>Meta Muse Spark Open Arabic</strong> "
            "ووصفته بأنه أقوى نموذج أمريكي <strong>مفتوح الأوزان</strong> حتى هذا "
            "التاريخ، بالتعاون مع <strong>Apple</strong>: يُشغَّل على إعداد سطح مكتب "
            "بجهازي <strong>Mac Studio</strong> بسعة 512 جيجابايت لكل منهما ومعالج "
            "<strong>M5 Ultra</strong> عبر إطار <strong>MLX</strong> الأحدث. يمنح الفرق "
            "العربية في القانون والإعلام والبحث قدرة نمذجة محلية دون إرسال مستندات "
            "حسّاسة إلى سحابة عامة، مع إمكانية ضبط الأوزان لاحقًا. للمبدعين: باقة "
            "«مركز ذكاء خاص على Apple» للبيع للشركات الصغيرة والمتوسطة التي تلتزم "
            "بخصوصية صارمة."
        ),
        "why": (
            "لماذا يهمّك: يعزّز الاستضافة المحلية؛ تحالف Meta وApple يُسهّل النشر على "
            "macOS؛ مفتوح الأوزان يقلّل حبس المورّد؛ التكلفة الأولية للعتاد عالية؛ "
            "يحتاج مهندسين لضبط وصيانة."
        ),
        "caps": (
            "القدرات الأساسية: Muse Spark Open؛ Meta؛ Apple؛ MLX؛ Mac Studio؛ M5 Ultra؛ "
            "مفتوح الأوزان؛ محلي؛ 30 ديسمبر 2026؛ خصوصية؛ نمذجة."
        ),
        "creators": (
            "للمبدعين العرب: تركيب وتشغيل مجموعة Mac Studio مع Muse Spark — 6–10 أيام "
            "بـ4000–16000 دولار."
        ),
        "money_title": "💡 كيف تربح من Meta Muse Spark Open Arabic؟",
        "money": [
            "<strong>تجهيز cluster محلي Muse Spark على Apple للعميل:</strong> 6–10 أيام — 4000–16000 دولار/عميل.",
            "<strong>اشتراك شهري: تحديثات نموذج ومراقبة أداء ونسخ احتياطي:</strong> — 600–2400 دولار/شهر.",
            "<strong>دليل ضبط MLX وMuse للفرق العربية ذات البيانات الحسّاسة:</strong> — 80–320 دولار.",
            "<strong>ورشة «ذكاء خاص على سطح المكتب — متى يستحق الاستثمار؟»:</strong> — 70–280 دولار/مقعد.",
        ],
        "tags": ["Meta", "Muse", "Open Weights", "Apple", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 30 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 30 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 30 ديسمبر 2026 — 04 مساءً (UTC)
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