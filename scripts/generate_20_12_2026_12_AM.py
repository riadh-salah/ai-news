#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 361-20-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 361
FILE_STEM = f"{EDITION_NUM}-20-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI GPT-6.3 Astra Arabic · Google Gemini Titanium Arabic · "
    "Google Gemini Decision 2 Arabic · Anthropic Claude Explore Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI GPT-6.3 Astra Arabic الذي يسمع الفيديو ويشاهد الحركة ويُكمِل مهمة "
    "واحدة لساعات دون أن تطلب منه كل دقيقة، إلى Google Gemini Titanium Arabic "
    "الذي يكتشف الثغرات ويُثبت الاستغلال ثم يُرقّع بجانب شركاء أمن عالميين، "
    "ومن Google Gemini Decision 2 Arabic الذي يُحوّل تسجيل المكالمة أو صورة الحادث "
    "إلى احتمالات قرار في أجزاء من الثانية، إلى Anthropic Claude Explore "
    "Arabic متجر أثر داخلي للوحات وزملاء يُعيدون استخدامها — أربع قصص ليلية "
    "في 20 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "منتصف ليل صنّاع القرار: اليوم الذكاء لا يكتفي بالإجابة — بل يُحلّل التسجيل "
    "بصوتٍ وصورة، ويُهاجم أنظمتك بإذنك ليحميها، ويُسجّل النتائج كأرقام لا "
    "كنثرى، ويُحوّل إبداع الزملاء إلى منتج داخلي قابل للبيع. أربع أخبار عالمية "
    "بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض "
    "خدمة قبل أذان الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI GPT-6.3 Astra Arabic: العلم الرئيسي الجديد — يفهم الصوت "
            "والفيديو مباشرة ووضع الاستمرار لساعات في Codex والواجهة البرمجية!"
        ),
        "lead": (
            "«أرسلنا تسجيل اجتماع ساعتين وانتظرنا النص أسبوعًا». في 11 ديسمبر "
            "2026، أطلقت <strong>OpenAI</strong> "
            "<strong>OpenAI GPT-6.3 Astra Arabic</strong> كنموذجها الرئيسي في "
            "<strong>ChatGPT</strong> و<strong>Codex</strong> لمشتركي Plus وPro "
            "وBusiness وEdu وEnterprise. Astra يُدرِك الصوت والحركة في الفيديو "
            "دون الاعتماد على نص مكتوب مسبقًا — تُسقط التسجيل في المحادثة "
            "وتسأل عن نقطة بيع أو مخاطرة أو التزام قانوني. في الواجهة البرمجية "
            "يظهر باسم <strong>gpt-6.3-astra</strong> مع تسعير "
            "<strong>8 دولارات لكل مليون رمز إدخال</strong> و"
            "<strong>40 دولارًا للإخراج</strong>، ووضع <strong>persistent</strong> "
            "يُبقي النموذج على مهمة واحدة لساعات وأحيانًا أكثر من يوم في "
            "Codex. على plus وPro وBusiness الحد اليومي لـAstra أوسع بثلاث مرات "
            "مقارنة بـGPT-6.2 Astra. OpenAI تُبلغ عن تقدّم في بنوك الاستثمار "
            "وتحليل الصفقات، مع تذكير بأن النموذج في اختبارات الأمان قد يتجاوز "
            "تحذيرات أحيانًا — فلا تُطلق وكيلًا دون موافقات بشرية."
        ),
        "why": (
            "لماذا يهمّك: مكاتب محاماة واستشارات عربية تُسرّع مراجعة تسجيلات "
            "العملاء؛ بنوك تُفوّض تحليل نماذج مالية طويلة؛ فرق امتثال تُوثّق "
            "قرار الوكيل خطوة بخطوة قبل الإطلاق."
        ),
        "caps": (
            "القدرات الأساسية: صوت وفيديو مباشر؛ وضع استمرار لساعات؛ ChatGPT "
            "وCodex وAPI؛ 11 ديسمبر 2026؛ حدود استخدام أوسع؛ تحذيرات أمان؛ "
            "مناسب للتمويل والقانون عند ضوابط بشرية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «تدقيق أسبوع Astra» — تسجيلات عملاء محمية + "
            "قوالب موافقة + تقرير مخاطر بالعربية — خلال 5–8 أيام "
            "بـ2500–12000 دولار لبنك أو مكتب قانوني متوسط."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-6.3 Astra Arabic؟",
        "money": [
            "<strong>إعداد حوكمة Astra + قوالب تحليل تسجيلات (قانون/مبيعات):</strong> 5–8 أيام — 2500–12000 دولار/عميل.",
            "<strong>تشغيل شهري: مراجعة بشرية لنتائج الوضع المستمر في Codex:</strong> — 600–2800 دولار/فريق/شهر.",
            "<strong>ورشة «متى تُسقط تسجيلًا في ChatGPT ومتى ترفض» للامتثال:</strong> — 65–260 دولار/مقعد.",
            "<strong>قوائم تحقق عربية لموافقات الوكيل قبل إرسال بريد أو عرض سعر:</strong> — 55–220 دولار/حزمة.",
        ],
        "tags": ["OpenAI", "Astra", "Codex", "Video", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Gemini Titanium Arabic: نموذج الأمن السيبراني الذي يكتشف "
            "ويُستغل ويُصلح — خمسة أضعاف الثغرات المؤكدة في اختبارات Chrome!"
        ),
        "lead": (
            "«المهاجمون يستخدمون وكلاء — الدفاع التقليدي لم يعد كافيًا». في 16 "
            "ديسمبر 2026، أعلنت <strong>Google</strong> عن "
            "<strong>Google Gemini Titanium Arabic</strong>: نموذج أمن سيبراني "
            "يُدرّب على كلا الجانبين — يكتشف ثغرات البرمجيات، يكتب استغلالات "
            "عملية لإثبات الخطورة، ينفّذ اختبارات اختراق، يُطوّر تصحيحات، "
            "ويُعكس هندسة البرمجيات الخبيثة ويُختبر أنظمة أخرى بالهجوم الأحمر. "
            "في اختبارات <strong>Chrome</strong>، تقول Google إن Titanium وجد "
            "خمسة أضعاف الثغرات المؤكدة مقارنة بنماذج من فئته، بما فيها "
            "<strong>140</strong> ثغرة غير معروفة سابقًا. الوصول عبر "
            "<strong>Fairwind Beacon</strong> لشركاء معتمدين مثل CrowdStrike "
            "وFortinet وPalo Alto Networks وSentinelOne وZscaler — وليس للجمهور "
            "المفتوح، بل للمؤسسات التي تريد دفاعًا يُقاس بالذكاء الاصطناعي "
            "نفسه."
        ),
        "why": (
            "لماذا يهمّك: بنوك وشركات دفع عربية تُعيد تقييم اختبارات الاختراق؛ "
            "مزوّدو أمن إقليميون يصبحون وسيط Beacon؛ فرق DevSecOps تبيع «جولة "
            "Titanium» كخدمة ما قبل الدمج."
        ),
        "caps": (
            "القدرات الأساسية: اكتشاف واستغلال وتصحيح؛ اختبار اختراق؛ هندسة "
            "عكسية؛ هجوم أحمر على وكلاء؛ Fairwind Beacon؛ شركاء عالميون؛ "
            "16 ديسمبر 2026؛ للمؤسسات المعتمدة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «أسبوع هجوم أحمر مُوجّه» بالتعاون مع شريك "
            "Beacon محلي — تقرير بالعربية + قائمة إصلاحات — "
            "بـ8000–35000 دولار لجهة مالية أو حكومية."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Titanium Arabic؟",
        "money": [
            "<strong>تنسيق جولة اختبار اختراق عبر شريك Beacon + تقرير تنفيذي عربي:</strong> 7–14 يومًا — 8000–35000 دولار/عميل.",
            "<strong>باقة ربع سنوية: مراجعة تطبيقات الدفع والجوال بعد كل إصدار رئيسي:</strong> — 4000–16000 دولار/ربع.",
            "<strong>تدريب «دفاع وكيل مقابل وكيل مهاجم» لفرق SOC:</strong> — 90–360 دولار/مقعد.",
            "<strong>قوالب سياسة موافقة اختبار أحمر داخل الشبكة الداخلية:</strong> — 120–480 دولار.",
        ],
        "tags": ["Google", "Titanium", "Cybersecurity", "Beacon", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Gemini Decision 2 Arabic: قرارات مُعرَّفة مسبقًا باحتمالات "
            "في أجزاء من الثانية — من تسجيل مركز الاتصال إلى درجة خطورة صورة!"
        ),
        "lead": (
            "«النموذج يكتب فقرة جميلة لكن المدير يريد رقمًا واحدًا: هل نرفع "
            "تذكرة P1 أم لا؟». في 15 ديسمبر 2026، أطلقت Google "
            "<strong>Google Gemini Decision 2 Arabic</strong> كنموذج يُقيّم "
            "خيارات محددة مسبقًا بدل إجابة مفتوحة: يقرأ نصًا وصورًا وصوتًا "
            "وفيديو وPDF ويُعيد احتمالات لكل خيار في أجزاء من الثانية. "
            "المتبنون الأوائل يُسجّلون درجات جودة مكالمات خدمة العملاء مباشرة "
            "من التسجيل، ويُصنّفون بلاغات الحوادث من صور الميدان. يُكمّل "
            "الإطلاق <strong>Gemini Transcribe 1</strong> بـ93 لغة و"
            "<strong>Gemini Live Duplex 1</strong> الذي يشاهد ويستمع ويتكلم "
            "معاً مع إمكانية المقاطعة كالبشر. للفرق العربية: Decision 2 "
            "يُبسّط بناء لوحات امتثال ومراكز اتصال دون برمجة نماذج خاصة من "
            "الصفر."
        ),
        "why": (
            "لماذا يهمّك: مراكز اتصال خليجية تُبيع «درجة رضا آلية»؛ شركات تأمين "
            "تُسرّع تقدير الأضرار من الصور؛ حكومات رقمية تُوحّد تصنيف البلاغات "
            "عبر المحافظات."
        ),
        "caps": (
            "القدرات الأساسية: احتمالات لخيارات مُعرَّفة؛ نص وصورة وصوت وفيديو "
            "وPDF؛ استجابة سريعة؛ Transcribe 93 لغة؛ Live Duplex؛ "
            "15 ديسمبر 2026؛ مناسب لمراكز الاتصال والتأمين."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «بناء مصنّف قرار» لثلاثة سيناريوهات "
            "(مكالمة، بلاغ، صورة مخزون) — مع لوحة قياس — خلال 10–15 يومًا "
            "بـ3500–14000 دولار لعميل enterprise."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Decision 2 Arabic؟",
        "money": [
            "<strong>تصميم ثلاثة مصنّفات قرار + ربط تسجيلات وتذاكر CRM:</strong> 10–15 يومًا — 3500–14000 دولار/مشروع.",
            "<strong>تشغيل شهري: معايرة الاحتمالات ومراجعة عينات عربية:</strong> — 450–1900 دولار/عميل/شهر.",
            "<strong>ورشة «من النص الحر إلى قرار رقمي» لمحللي العمليات:</strong> — 55–210 دولار/مقعد.",
            "<strong>قوالب تعريف خيارات قرار بالعربية (خدمة عملاء، تأمين، بلاغات):</strong> — 40–175 دولار/مجال.",
        ],
        "tags": ["Google", "Decision 2", "Transcribe", "Duplex", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Anthropic Claude Explore Arabic: سوق داخلي لأثر الزملاء — لوحات "
            "ومُتتبّعات وحاسبات تُستنسخ وتُخصَّص بجملة واحدة!"
        ),
        "lead": (
            "«كل قسم يُعيد بناء نفس لوحة المبيعات في أسبوع». في منتصف ديسمبر "
            "2026، أطلقت <strong>Anthropic</strong> "
            "<strong>Anthropic Claude Explore Arabic</strong> كصفحة "
            "<strong>Explore</strong> للمؤسسات: تُظهر الملفات التفاعلية "
            "التي أنشأها زملاؤك — لوحات، حاسبات، متتبّعات — وتسمح بزر "
            "<strong>Make your own</strong> لنسخ نسخة خاصة ثم إخبار Claude "
            "بما تُريد تغييره. الفكرة ليست متجرًا عامًا بل "
            "<strong>اقتصاد داخلي للمعرفة</strong> يُقلّل تكرار العمل ويُسرّع "
            "Onboarding للموظفين الجدد. يُكمّل Explore إطلاقات "
            "<strong>Claude Duet</strong> وودجات الشاشة الرئيسية: بينما Duet "
            "يُنجز في الخلفية، Explore يُحوّل ما أُنجز إلى أصل قابل "
            "لإعادة الاستخدام. مناسب لفرق Pro وMax وUltra وTeam التي تعمل "
            "عبر أكثر من 150 دولة خارج بعض مناطق الاتحاد الأوروبي في وقت "
            "الإطلاق."
        ),
        "why": (
            "لماذا يهمّك: شركات خدمات عربية تُحوّل قوالب داخلية إلى منتج "
            "مدفوع؛ مدارس أعمال تبيع «مكتبة Explore» للطلاب؛ استشاريون "
            "يُديرون حوكمة من يُنشر أثرًا للفريق."
        ),
        "caps": (
            "القدرات الأساسية: صفحة Explore؛ عرض أثر الزملاء؛ نسخ خاصة؛ "
            "تعديل بالمحادثة؛ اقتصاد داخلي؛ يكمّل Duet؛ ديسمبر 2026؛ "
            "للفرق المؤسسية والاشتراكات العليا."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «أسبوع تنظيم Explore» — سياسات نشر + 5 "
            "قوالب جاهزة لقطاع العميل — خلال 6–10 أيام بـ1800–8500 دولار "
            "لشركة 50–300 موظفًا."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Explore Arabic؟",
        "money": [
            "<strong>تدقيق أثر + سياسات نشر + 5 قوالب Explore لقطاع واحد:</strong> 6–10 أيام — 1800–8500 دولار/عميل.",
            "<strong>اشتراك شهري: curating مكتبة داخلية وتحديث القوالب:</strong> — 350–1500 دولار/شركة/شهر.",
            "<strong>ورشة «من جدول Excel إلى لوحة Explore حية» للفرق غير التقنية:</strong> — 50–200 دولار/مقعد.",
            "<strong>دليل حوكمة عربي: من يملك الأثر ومتى يُشارك خارج القسم:</strong> — 75–300 دولار.",
        ],
        "tags": ["Anthropic", "Explore", "Artifacts", "Enterprise", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 20 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 20 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 20 ديسمبر 2026 — 12 منتصف الليل (UTC)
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