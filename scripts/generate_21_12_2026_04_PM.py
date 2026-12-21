#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 366-21-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 366
FILE_STEM = f"{EDITION_NUM}-21-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI Voyager GPT-Ada Arabic · Google Gemini Helium Arabic · "
    "Anthropic Opus Pretraining Rattle Arabic · Google EmbeddingGemma Biomed Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من برنامج OpenAI Voyager GPT-Ada Arabic الذي يفتح نموذجًا حدوديًا لشركات "
    "ومختبرات مختارة عبر Codex والواجهة البرمجية لحل مشكلات هندسة وبرمجيات "
    "عويصة، إلى Google Gemini Helium Arabic الذي يعادل ذكاء Hydrogen بأكثر من "
    "40٪ من رموز المخرجات الأقلّ بنفس السعر وهو متاح الآن في GitHub Copilot، "
    "ومن Anthropic Opus Pretraining Rattle Arabic حيث يرفض Opus القادم أعمال "
    "التدريب المسبق بينما يُطلق لغة Rattle المفتوحة للبرمجة المُثبتة رسميًا، "
    "إلى Google EmbeddingGemma Biomed Arabic الذي يدمج نصوصًا سريرية وصورًا "
    "وبيانات خلايا في فضاء متجه واحد — أربع قصص مسائية في 21 ديسمبر 2026 "
    "لمن يريد أدوات عالمية ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء المؤسسات والمستقلين وروّاد الذكاء الاصطناعي الطبي: اليوم الوصول إلى "
    "الحدود لم يعد للجميع بل لشركاء Voyager المختارين، وتكلفة الاستدلال في "
    "Gemini تنخفض دون التضحية بالجودة داخل Copilot، وسياسة Anthropic تُعيد "
    "رسم ما يُسمح للنماذج أن تفعله في سباق التدريب، ومؤسسات الرعاية الصحية "
    "تقترب من فهرس واحد للبحث عبر النص والصورة والجينوم. أربع أخبار عالمية "
    "بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض "
    "خدمة قبل غروب الشمس."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI Voyager GPT-Ada Arabic: شراكات حدودية ونموذج Ada — "
            "من محرك جافاسكريبت في يومين إلى Codex والواجهة البرمجية لنخبة الشركاء!"
        ),
        "lead": (
            "«المشكلة عالقة منذ سنوات — والنموذج العام لا يكفي». في "
            "21 ديسمبر 2026، أعلنت <strong>OpenAI</strong> عن "
            "<strong>OpenAI Voyager GPT-Ada Arabic</strong>: برنامج يمنح "
            "مجموعة مختارة من الشركات والمؤسسات البحثية وصولًا مبكرًا إلى "
            "قدرات ناشئة وإلى <strong>GPT-Ada</strong>، نموذج داخلي قالوا إنه "
            "حسّن برمجيات مُحسَّنة مسبقًا بما يفوق توقعات جيل أجهزة جديد، "
            "وأتاح لمهندس واحد خلال يومين بناء محرك <strong>JavaScript</strong> "
            "يُستخدم داخل الشركة ويُجهَّز للإنتاج. يتوفر <strong>GPT-Ada</strong> "
            "عبر <strong>Codex</strong> و<strong>واجهة OpenAI البرمجية</strong> "
            "ومنصات شركاء — ليس للجمهور العام. الشراكة تُشكَّل حسب المشكلة: "
            "أحيانًا يستخدم الشريك النماذج مباشرة، وأحيانًا يجري باحثو "
            "<strong>OpenAI</strong> تجارب بنماذج لا تزال قيد التطوير. اجتاز "
            "النموذج اختبارات أمان موسّعة من جهات خارجية مع حواجز مدمجة. "
            "للوكالات العربية: راقب العملاء الذين سيحصلون على ميزة تنافسية "
            "مبكرة وقُدّم طبقة استشارات «جاهزية Voyager» قبل أن يُغلق الباب."
        ),
        "why": (
            "لماذا يهمّك: شركات تقنية تعجّل هندسة الدوائر والروبوتات؛ مختبرات "
            "بحث تحتاج نماذج لم تُنشر بعد؛ مستشارون يُقيّمون من يستحق طلب الشراكة."
        ),
        "caps": (
            "القدرات الأساسية: Voyager؛ GPT-Ada؛ Codex؛ API؛ شراكات مختارة؛ "
            "تطوير مشترك؛ 21 ديسمبر 2026؛ أمان خارجي؛ مناسب للمؤسسات والبحث."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «تجهيز ملف Voyager» — دراسة جدوى مشروع + "
            "نموذج خطاب شراكة + خريطة مخاطر — خلال 7–12 يومًا بـ2900–12500 "
            "دولار لشركة تقنية متوسطة."
        ),
        "money_title": "💡 كيف تربح من OpenAI Voyager GPT-Ada Arabic؟",
        "money": [
            "<strong>إعداد ملف شراكة Voyager مع خطة أمان ونجاح:</strong> 7–12 يومًا — 2900–12500 دولار/عميل.",
            "<strong>اشتراك ربع سنوي: متابعة إعلانات الوصول وتدريب الفريق على Codex المتقدم:</strong> — 520–2400 دولار/مؤسسة.",
            "<strong>ورشة «متى تطلب نموذجًا حدوديًا دون إهدار الميزانية» للقادة التقنيين:</strong> — 75–300 دولار/مقعد.",
            "<strong>قوالب عربية لتقييم أهلية مشروع هندسة أو برمجيات لـVoyager:</strong> — 60–240 دولار.",
        ],
        "tags": ["OpenAI", "Voyager", "GPT-Ada", "Codex", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Gemini Helium Arabic: ذكاء Hydrogen بـ40٪ رموز أقل "
            "— متاح في Copilot وخمس مستويات تفكير وإضافات روبوتات Antigravity!"
        ),
        "lead": (
            "«الفاتورة تتضخّم لأن النموذج يتكلم كثيرًا قبل أن يجيب». في "
            "18 ديسمبر 2026، أطلقت <strong>Google</strong> "
            "<strong>Google Gemini Helium Arabic</strong> في تطبيق "
            "<strong>Gemini</strong> والواجهة البرمجية و<strong>AI Studio</strong> "
            "و<strong>Antigravity</strong> ووضع البحث وأسطح <strong>Workspace</strong> "
            "لخطط <strong>Pro</strong> و<strong>Ultra</strong>، وحلّ محل "
            "<strong>Hydrogen</strong> كنموذج افتراضي لوكيل Gemini. عند التفكير "
            "الافتراضي يطابق درجة ذكاء Hydrogen مع <strong>أكثر من 40٪</strong> "
            "من رموز المخرجات الأقلّ؛ تقييمات البرمجة الداخلية تُظهر "
            "<strong>20–30٪</strong> خفض تكلفة عند تفكير متوسط. يعود مستوى "
            "<strong>minimal</strong> للتوجيه، مع خمس طبقات تفكير قابلة للضبط، "
            "سياق <strong>مليون رمز</strong>، واستدعاء دوال ومقاومة أقوى لحقن "
            "التعليمات. السعر <strong>1.50</strong> و<strong>7.50</strong> دولار "
            "لكل مليون رمز إدخال/إخراج. في <strong>GitHub Copilot</strong> أصبح "
            "<strong>Helium</strong> متاحًا للعموم مع فوترة حسب الاستخدام؛ "
            "خطة سنوية تعتمد طلباتًا مميزة قد لا تشمله. أُضيفت إضافات "
            "<strong>Antigravity</strong> للتخطيط والتحكم الروبوتي؛ Google تقول "
            "مهام تحكم تفاعلية أسرع حتى <strong>55٪</strong> برموز أقلّ. للوكالات: "
            "بِع «ترحيل Helium في Copilot» قبل نهاية السنة المالية."
        ),
        "why": (
            "لماذا يهمّك: فرق تخفض تكلفة الوكلاء البرمجيين؛ مطوّرو روبوتات يختبرون "
            "مكوّنات جديدة؛ مديرو ميزانية يقارنون Hydrogen بـHelium فورًا."
        ),
        "caps": (
            "القدرات الأساسية: Helium؛ 40٪ رموز أقل؛ Copilot GA؛ خمس مستويات "
            "تفكير؛ 1M سياق؛ إضافات روبوتات؛ 18 ديسمبر 2026؛ نفس تسعير Hydrogen؛ "
            "مناسب للبرمجة والوكلاء."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «Helium أسبوع» — تفعيل Copilot + معايرة "
            "مستوى التفكير + تقرير توفير — خلال 4–7 أيام بـ1400–6200 دولار "
            "لشركة 30–80 مطوّرًا."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Helium Arabic؟",
        "money": [
            "<strong>تفعيل Gemini Helium في Copilot مع لوحة توفير رموز:</strong> 4–7 أيام — 1400–6200 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة فواتير الاستخدام وضبط مستويات التفكير:</strong> — 280–1280 دولار/فريق/شهر.",
            "<strong>ورشة «وكلاء برمجة أرخص دون فقدان الجودة» للمهندسين:</strong> — 55–220 دولار/مقعد.",
            "<strong>دليل عربي لمقارنة Helium وHydrogen في Antigravity:</strong> — 50–195 دولار.",
        ],
        "tags": ["Google", "Gemini", "Helium", "Copilot", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic Opus Pretraining Rattle Arabic: Opus القادم يرفض بناء النماذج "
            "— ولغة Rattle مفتوحة تُثبت العقود حتى بايتات x86!"
        ),
        "lead": (
            "«نريد تدريب نموذجنا — والمنصة تقول لا». في "
            "18 ديسمبر 2026، أعلنت <strong>Anthropic</strong> أن "
            "<strong>Anthropic Opus Pretraining Rattle Arabic</strong> سيغطي "
            "الجيل القادم من <strong>Opus</strong>: النموذج <strong>يرفض</strong> "
            "افتراضيًا أعمال <strong>التدريب المسبق</strong> — بيانات التدريب "
            "ومُجزّئات اللغة والمعماريات والمحسّنات والتوسّع بكل الأحجام — "
            "لمستخدمي الويب؛ مطوّرو الواجهة البرمجية يمكنهم <strong>الموافقة "
            "اختياريًا</strong>. تعلم الآلة غير اللغوي (كشف الاحتيال والتوصيات "
            "والنماذج المالية) <strong>لم يُمس</strong>. المجتمع ردّ بحركة "
            "<strong>#DeClaude</strong> وتراخيص «No Claude». بالتوازي، أطلقت "
            "<strong>Anthropic</strong> <strong>Rattle</strong> كمعاينة بحثية "
            "<strong>Apache 2.0</strong>: لغة شبيهة بـ<strong>Rust</strong> "
            "تُثبت عقود الدوال حتى التنفيذية <strong>x86-64</strong>، مع "
            "<strong>zlib</strong> مُثبت ومساعد برهان <strong>AnTT</strong>. "
            "النقاش حول ما إذا كان ذلك يقيّد بحث التعلم الآلي مستمر. لمستشار "
            "الامتثال العربي: بِع «سياسة Opus للمختبرات الداخلية» قبل أن تتوقف "
            "خطوط الأنابيب."
        ),
        "why": (
            "لماذا يهمّك: فرق ذكاء اصطناعي داخلية تحتاج بدائل؛ مطوّرون أنظمة "
            "يبنون برمجيات حرجة؛ محامون يراجعون شروط المزود."
        ),
        "caps": (
            "القدرات الأساسية: رفض pretraining؛ opt-in API؛ Rattle؛ إثبات x86؛ "
            "Apache 2.0؛ #DeClaude؛ 18 ديسمبر 2026؛ ML غير لغوي مستثنى؛ مناسب "
            "للحوكمة والأنظمة."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «امتثال Opus» — تدقيق حالات استخدام داخلية + "
            "بدائل نماذج + مسودة سياسة — خلال 5–8 أيام بـ1800–8400 دولار "
            "لمؤسسة بحث وتطوير."
        ),
        "money_title": "💡 كيف تربح من Anthropic Opus Pretraining Rattle Arabic؟",
        "money": [
            "<strong>تدقيق مسارات عمل Opus وخطة بدائل للتدريب الداخلي:</strong> 5–8 أيام — 1800–8400 دولار/عميل.",
            "<strong>اشتراك ربع سنوي: مراقبة تغييرات السياسة وتحديث التدريب:</strong> — 400–1850 دولار/مؤسسة.",
            "<strong>ورشة «Rattle للأنظمة الحرجة» للمهندسين:</strong> — 65–260 دولار/مقعد.",
            "<strong>قوالب عربية لإشعار الباحثين بقيود pretraining:</strong> — 45–180 دولار.",
        ],
        "tags": ["Anthropic", "Opus", "Rattle", "Pretraining", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google EmbeddingGemma Biomed Arabic: متجهات موحّدة للنص السريري "
            "والصور والخلايا — 768 بُعدًا وفهرس RAG واحد للمستشفيات!"
        ),
        "lead": (
            "«ثلاث قواعد بيانات — ولا بحث واحد يربط المريض بصورته وخلاياه». في "
            "ديسمبر 2026، فتحت <strong>Google</strong> "
            "<strong>Google EmbeddingGemma Biomed Arabic</strong> لدمج "
            "<strong>نصوص سريرية</strong> و<strong>صور طبية</strong> و"
            "<strong>بيانات خلايا فردية</strong> في فضاء متجه واحد "
            "<strong>768</strong> بُعدًا. ثلاث نقاط تحقق: نموذج نص "
            "<strong>270M</strong>، ونص+صورة <strong>440M</strong>، وموحّد "
            "<strong>740M</strong>، كلها بسياق <strong>8192</strong> رمز. تقول "
            "<strong>Google</strong> إن النماذج تتفوّق في <strong>32 من 33</strong> "
            "مهمة biomedicine في معاييرها — رقّم النتائج عند التخطيط للإنتاج. "
            "يمكّن المستشفيات والشركات الناشئة من <strong>استرجاع معزّز "
            "بالتوليد</strong> عبر ملاحظات الطبيب والأشعة وتسلسل RNA في فهرس "
            "ذاتي الاستضافة دون ثلاث أنظمة منفصلة. للمستشارين العرب في "
            "الصحة الرقمية: بِع «نموذج أولي RAG سريري» قبل موسم الميزانيات "
            "القادم."
        ),
        "why": (
            "لماذا يهمّك: مستشفيات تُسرّع البحث متعدد الوسائط؛ شركات أدوية "
            "تربط تجارب المختبر بالسجلات؛ مطوّرو صحة يقلّلون تكلفة البنية "
            "التحتية."
        ),
        "caps": (
            "القدرات الأساسية: EmbeddingGemma Biomed؛ 768 بُعد؛ نص وصورة وscRNA؛ "
            "270M/440M/740M؛ 8192 سياق؛ RAG موحّد؛ ديسمبر 2026؛ استضافة ذاتية؛ "
            "مناسب للرعاية الصحية."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «فهرس سريري أسبوعان» — تجهيز بيانات تجريبية "
            "+ فهرسة + واجهة استعلام — خلال 10–16 يومًا بـ4800–22000 دولار "
            "لمستشفى أو شركة biotech صغيرة."
        ),
        "money_title": "💡 كيف تربح من Google EmbeddingGemma Biomed Arabic؟",
        "money": [
            "<strong>نموذج أولي RAG سريري متعدد الوسائط مع EmbeddingGemma:</strong> 10–16 يومًا — 4800–22000 دولار/عميل.",
            "<strong>اشتراك شهري: صيانة الفهرس ومراجعة جودة الاسترجاع:</strong> — 650–2900 دولار/مؤسسة/شهر.",
            "<strong>ورشة «بحث موحّد للأطباء والباحثين» لفرق المستشفى:</strong> — 80–320 دولار/مقعد.",
            "<strong>قائمة تحقق عربية لخصوصية بيانات الخلايا والصور:</strong> — 70–280 دولار.",
        ],
        "tags": ["Google", "EmbeddingGemma", "Biomed", "RAG", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 21 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 21 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 21 ديسمبر 2026 — 04 مساءً (UTC)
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