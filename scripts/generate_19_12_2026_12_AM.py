#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 358-19-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 358
FILE_STEM = f"{EDITION_NUM}-19-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Gemini Helium Arabic · OpenAI GPT-Live-1.2 Arabic · "
    "Anthropic FlashProve Arabic · Anthropic Rattle Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Gemini Helium Arabic الذي يُطابق ذكاء Hydrogen بأكثر من "
    "40% أقل من رموز الإخراج ويُخفّض فاتورة الوكلاء المتوازيين، إلى "
    "OpenAI GPT-Live-1.2 Arabic الذي يستمع ويتكلم ويرى الفيديو ومشاركة "
    "الشاشة في آنٍ واحد بصوت مزدوج الاتجاه، ومن Anthropic FlashProve "
    "Arabic الذي يُسرّع إثباتات الاستدلال المشفّرة حتى 30 مرة ويُثبت "
    "تطبيق الضمانات، إلى Anthropic Rattle Arabic لغة مفتوحة المصدر تشبه "
    "Rust وتُثبت العقود حتى بايتات التنفيذ — أربع قصص ليلية في 19 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "منتصف ليل المهندسين وروّاد الأعمال: اليوم المعركة ليست على «من أذكى» "
    "بل على «من يُكلف أقل لكل مهمة»، و«من يُحوّل الدعم الصوتي إلى تجربة "
    "حية»، و«من يُبيع الثقة المشفّرة للمؤسسات»، و«من يُؤسّس برمجةً مُثبتة "
    "من المصدر». أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل "
    "خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل أذان الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Gemini Helium Arabic: نموذج العمل الثقيل بفاتورة أخف — "
            "40%+ أقل رموزًا ومتوازي مع Neon في Antigravity!"
        ),
        "lead": (
            "«كنا نُشغّل عشرة وكلاء فرعيين وكل ضغطة محفظة ترتجف». في 18 "
            "ديسمبر 2026، أعلنت <strong>Google DeepMind</strong> عن "
            "<strong>Google Gemini Helium Arabic</strong> ليحلّ محل "
            "<strong>Hydrogen</strong> كنموذج <strong>عمل ثقيل</strong>: "
            "سياق <strong>مليون رمز</strong>، تسعير API "
            "<strong>1.50 دولار/مليون إدخال</strong> و"
            "<strong>7.50 دولار/مليون إخراج</strong>، وعلى مؤشر "
            "<strong>Artificial Analysis v5.1</strong> يبلغ "
            "<strong>55 نقطة</strong> مقابل 50 لـHydrogen عند أعلى مستوى "
            "تفكير — بأكثر من <strong>40%</strong> أقل من رموز الإخراج "
            "لنفس الذكاء. في <strong>Antigravity</strong> يُشغَّل Helium "
            "كوكلاء فرعيين بجانب <strong>Neon</strong> للتخطيط؛ Google "
            "تقول إن تكلفة الترميز المباشر تنخفض <strong>20–30%</strong> "
            "وأن دورات البرمجة تصبح أسرع حتى مرتين. النموذج متاح في "
            "<strong>Gemini API</strong> و<strong>AI Studio</strong> "
            "وتطبيق Gemini و<strong>AI Mode</strong> في البحث وWorkspace "
            "لمشتركي <strong>AI Pro</strong> و<strong>Ultra</strong>."
        ),
        "why": (
            "لماذا يهمّك: مثالي لفرق عربية تُشغّل خطوط وكلاء متعددة؛ "
            "يُبسّط عرض «تخفيض فاتورة API» للعملاء؛ يكمّل Helium مع GPT-Live "
            "في قصة مقارنة صوت مقابل نص؛ فرصة شريك Google في الخليج."
        ),
        "caps": (
            "القدرات الأساسية: يحل محل Hydrogen؛ 1M سياق؛ 40%+ توفير رموز؛ "
            "وكلاء فرعيون في Antigravity؛ إصلاح أخطاء وطلبات دمج؛ أمان أعلى "
            "في حقن الأوامر؛ API وWorkspace؛ 18 ديسمبر 2026؛ تفكير xhigh."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «تبديل Helium في خط أنابيب الوكلاء» — "
            "قياس أسبوع من الفواتير قبل وبعد — خلال 5–10 أيام بـ500–4000 "
            "دولار لشركة تقنية أو وكالة DevOps."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Helium Arabic؟",
        "money": [
            "<strong>تدقيق تكلفة API + إعداد وكلاء فرعيين في Antigravity:</strong> 5–10 أيام — 500–4000 دولار/عميل.",
            "<strong>مراقبة شهرية: رموز الإخراج وزمن المهمة لكل وكيل:</strong> — 125–500 دولار/عميل/شهر.",
            "<strong>ورشة «فاتورة أخف لكل مهمة متوازية» لفرق الهندسة:</strong> — 40–160 دولار/مقعد.",
            "<strong>قوالب إعداد Helium لثلاثة سيناريوهات (إصلاح، مراجعة، تحقيق):</strong> — 50–200 دولار/حزمة.",
        ],
        "tags": ["Google", "Gemini Helium", "Antigravity", "Cost", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "OpenAI GPT-Live-1.2 Arabic: صوت يتكلم ويستمع ويرى الكاميرا "
            "والشاشة معًا — 40 صوتًا ومعلمة speech_eagerness!"
        ),
        "lead": (
            "«العميل يريد إرشادًا حيًا وهو يُصوّر الجهاز — لا نصًّا بعد "
            "الانتظار». في 18 ديسمبر 2026، أطلقت <strong>OpenAI</strong> "
            "<strong>OpenAI GPT-Live-1.2 Arabic</strong> كنموذج صوت "
            "<strong>مزدوج الاتجاه</strong> افتراضي لخطط ChatGPT المدفوعة "
            "(مع نسخة <strong>Quip</strong> للمستخدمين المجانيين وGo): "
            "فيديو حي عبر الكاميرا، ومشاركة شاشة الهاتف للمساعدة في "
            "النماذج والتطبيقات، و<strong>15 صوتًا جديدًا</strong> في "
            "التطبيق (الكتالوج الكامل <strong>40 صوتًا</strong> عبر "
            "المنصّات). للمطورين، معلمة <strong>speech_eagerness</strong> "
            "تضبط سرعة الرد؛ النموذج يعمل أيضًا في <strong>Codex</strong> "
            "و<strong>Dots</strong>. شركاء مثل <strong>Intercom Fin</strong> "
            "و<strong>HubSpot</strong> أبلغوا عن موثوقية أعلى في الدعم "
            "الصوتي والإجراءات على CRM."
        ),
        "why": (
            "لماذا يهمّك: يفتح منتجات «مرشد مباشر» للتجارة والتعليم "
            "بالعربية؛ يُسرّع وكالات تُضيف طبقة صوت لعملاء SaaS؛ مقارنة "
            "تنافسية مع Inkling وMuse؛ تسعير واضح عبر خطط ChatGPT."
        ),
        "caps": (
            "القدرات الأساسية: مزدوج الاتجاه؛ فيديو حي؛ مشاركة شاشة؛ "
            "speech_eagerness؛ 40 صوتًا؛ iOS/Android؛ Codex/Dots؛ شركاء "
            "Fin/HubSpot؛ 18 ديسمبر 2026؛ Quip للمجاني."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «دعم صوتي GPT-Live لمتجرك» — سيناريو "
            "تركيب منتج بالكاميرا + سياسات خصوصية — خلال 7–12 يومًا "
            "بـ560–4480 دولار لتجارة إلكترونية أو أكاديمية."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-Live-1.2 Arabic؟",
        "money": [
            "<strong>تصميم تجربة صوت+فيديو + اختبار 30 جلسة حقيقية:</strong> 7–12 يومًا — 560–4480 دولار/عميل.",
            "<strong>ضبط شهري: speech_eagerness وجودة العربية:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>ورشة «دعم حيّ لا روبوت متقطع» لفرق CX:</strong> — 38–152 دولار/مقعد.",
            "<strong>سكربتات عربية لثلاثة قطاعات (سياحة، صحة منزلية، إلكترونيات):</strong> — 48–192 دولار/حزمة.",
        ],
        "tags": ["OpenAI", "GPT-Live", "Voice", "Video", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic FlashProve Arabic: إثباتات مشفّرة أن الرد جاء من "
            "النموذج المعلن — أسرع حتى 30× ويُثبت الضمانات!"
        ),
        "lead": (
            "«العميل Enterprise يسأل: كيف أثبت أنكم شغّلتم النموذج والسياسات "
            "التي وعدتم بها؟». في 18 ديسمبر 2026، حدّثت <strong>Anthropic</strong> "
            "النموذج الأولي المفتوح <strong>Anthropic FlashProve Arabic</strong> "
            "لـ<strong>استدلال قابل للإثبات</strong>: إنشاء أدلة "
            "<strong>zero-knowledge</strong> بأن ردًا مُعيَّنًا صدر من "
            "نموذج مُحدَّد مسبقًا مع تطبيق <strong>ضمانات الأمان</strong>، "
            "دون كشف الأوزان. الإنتاجية ارتفعت إلى نحو "
            "<strong>3680 رمزًا/ثانية لكل H100</strong> (مقابل 110 سابقًا)؛ "
            "إضافات تشمل إخفاء معمارية النموذج وإثبات تشغيل المصنّفات. "
            "الكود والأدوات على GitHub للمؤسسات ومدققي السلامة المستقلين "
            "الذين يحتاجون <strong>ثقة قابلة للتحقق</strong> في عقود "
            "الذكاء الاصطناعي."
        ),
        "why": (
            "لماذا يهمّك: قصة مبيعات قوية للبنوك والحكومات والفينتك العربي؛ "
            "استشارات امتثال AI؛ يكمّل Rattle من نفس الشركة بزاوية مختلفة؛ "
            "محتوى تعليمي تقني عميق."
        ),
        "caps": (
            "القدرات الأساسية: ZK proofs؛ إثبات الضمانات؛ إخفاء المعمارية؛ "
            "3680 tok/s/H100؛ مفتوح المصدر؛ مدققون مستقلون؛ Enterprise؛ "
            "18 ديسمبر 2026؛ بدون كشف الأوزان."
        ),
        "creators": (
            "للمبدعين العرب: ورقة «خارطة طريق إثبات قابل للتدقيق» لعقد "
            "ذكاء اصطناعي — متطلبات + POC FlashProve — خلال 10–14 يومًا "
            "بـ800–6400 دولار لبنك أو مشغّل سحابة."
        ),
        "money_title": "💡 كيف تربح من Anthropic FlashProve Arabic؟",
        "money": [
            "<strong>تقييم جاهزية + POC إثبات على حالة Enterprise:</strong> 10–14 يومًا — 800–6400 دولار/عميل.",
            "<strong>مراجعة ربع سنوية: سلسلة الإثبات وسياسات الاحتفاظ:</strong> — 200–800 دولار/عميل/ربع.",
            "<strong>ورشة «ثقة مشفّرة للذكاء الاصطناعي» لفرق الامتثال:</strong> — 55–220 دولار/مقعد.",
            "<strong>قالب RFP عربي لمتطلبات inference verifiable:</strong> — 60–240 دولار.",
        ],
        "tags": ["Anthropic", "FlashProve", "ZK", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic Rattle Arabic: لغة مفتوحة المصدر شبيهة بـRust "
            "تُثبت العقود حتى بايتات التنفيذ — Apache-2.0 على GitHub!"
        ),
        "lead": (
            "«أردنا سرعة Rust مع ضمان رياضي قبل الإطلاق». في 18 ديسمبر "
            "2026، أعلنت <strong>Anthropic</strong> عن "
            "<strong>Anthropic Rattle Arabic</strong> كمشروع بحثي مفتوح "
            "المصدر (<strong>Apache-2.0</strong>): لغة تشبه <strong>Rust</strong> "
            "مع عقود <strong>requires/ensures</strong> تمر عبر مساعد الإثبات "
            "<strong>AnTT</strong> وتنتج التزامات على <strong>MIR</strong> "
            "حتى بايتات التنفيذ. الفريق يقول إن البناء التدريجي أقل من "
            "<strong>100ms</strong> وأسرع بـ<strong>10×</strong> من Rust في "
            "وضع debug؛ عرض توضيحي: ضاغط zlib مُثبت يتفوق مبدئيًا على "
            "libdeflate بحوالي <strong>1.5×</strong>. الحالة: "
            "<strong>معاينة بحثية</strong> — Linux x86-64 فقط، بلا مساهمات "
            "خارجية بعد، بلا تدقيق أمني للإنتاج. مناسب لفرق أبحاث وبنية "
            "تحتية تستكشف البرمجة المُثبتة."
        ),
        "why": (
            "لماذا يهمّك: محتوى تقني عربي نادر؛ دورات تدريب للجامعات؛ "
            "فرصة استشارات POC للقطاع الدفاعي والفضاء؛ يجذب جمهورًا مختلفًا "
            "عن أخبار الوكلاء التجارية."
        ),
        "caps": (
            "القدرات الأساسية: requires/ensures؛ AnTT؛ بايتات قابلة للإثبات؛ "
            "تجميع سريع؛ zlib demo؛ Apache-2.0؛ معاينة بحثية؛ x86-64 Linux؛ "
            "18 ديسمبر 2026؛ لا إنتاج بعد."
        ),
        "creators": (
            "للمبدعين العرب: سلسلة فيديو «أول برنامج Rattle مُثبت» + ورقة "
            "مقارنة مع Rust للجامعات — خلال 14 يومًا بـ700–2800 دولار "
            "لمركز ابتكار أو معهد تقني."
        ),
        "money_title": "💡 كيف تربح من Anthropic Rattle Arabic؟",
        "money": [
            "<strong>ورشة بحثية + تشغيل أمثلة Rattle لفرق النظام:</strong> 5–8 أيام — 400–3200 دولار/عميل.",
            "<strong>ترجمة وتعليق عربي لمسار التعلم الرسمي (فيديو + تمارين):</strong> — 300–1200 دولار/حزمة.",
            "<strong>جلسة استكشافية ربع سنوية: جاهزية الإنتاج لـRattle:</strong> — 150–600 دولار/عميل.",
            "<strong>قوالب عقود requires/ensures لثلاثة خوارزميات شائعة:</strong> — 45–180 دولار.",
        ],
        "tags": ["Anthropic", "Rattle", "Verified", "Open Source", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 19 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 19 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 19 ديسمبر 2026 — 12 منتصف الليل (UTC)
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