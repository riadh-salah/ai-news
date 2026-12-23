#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 372-23-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 372
FILE_STEM = f"{EDITION_NUM}-23-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "DingTalk Agent OS Arabic · Harmix PAM Arabic · "
    "Concentrix Agentic AI Arabic · Laivly Ask Sidd Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من DingTalk Agent OS Arabic الذي يحوّل مكتب التعاون إلى نظام تشغيل "
    "للوكلاء ومحطة DingTalk Real المادية، إلى Harmix PAM Arabic المدير "
    "الذكي الذي يتذكّر قراراتك ولا يُجبرك على إعادة بناء السياق كل صباح، "
    "ومن Concentrix Agentic AI Arabic بحزمة أربعة وكلاء جاهزة لدعم المنتجات "
    "وتتبع الطلبات والمواعيد والتحصيل بصوت علامتك، إلى Laivly Ask Sidd "
    "Arabic المساعد المعرفي داخل سطح مكتب موظف الاتصال — أربع قصص مسائية "
    "في 23 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الأسبوع!"
)

HERO_SUB = (
    "مساء قادة مراكز الاتصال والمؤسسات والمستشارين: الوكيل لم يعد تطبيقًا "
    "منفصلًا — بل نظام تشغيل وذاكرة دائمة وحزم جاهزة للإطلاق ومعرفة تُجيب "
    "من وثائقك المتضاربة دون قفز بين التبويبات. أربع أخبار عالمية بأسلوب "
    "عربي يشدّ من العنوان الأول، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى "
    "عرض تسعير قبل عشاء اليوم."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "DingTalk Agent OS Arabic: نظام تشغيل للوكلاء ومحطة DingTalk Real "
            "— الذكاء يخرج من الشاشة إلى عالم العمل الحقيقي!"
        ),
        "lead": (
            "«كل شركة تبني وكيلًا في أداة مختلفة — ولا أحد يتحدث لغة واحدة». "
            "في 23 ديسمبر 2025، كشفت <strong>Alibaba</strong> عبر تطبيق "
            "<strong>DingTalk</strong> عن <strong>DingTalk Agent OS Arabic</strong>: "
            "نظام تشغيل مخصّص لبناء وتشغيل وكلاء الذكاء الاصطناعي، مع "
            "<strong>DingTalk Real</strong> كمجموعة أجهزة مؤسسية تُشغّل "
            "هذه الوكلاء كمحطة مادية في المكتب. وفق الرئيس التنفيذي "
            "تشن هانغ، سيُبنى ويُشغَّل كل وكيل على DingTalk على هذا "
            "النظام — لربط الذكاء بالعالم المادي مباشرة، لا بواسطة "
            "طبقات برمجية متفرقة. في سباق الوكلاء بين عمالقة التقنية "
            "الصينية، الفكرة تفتح للمستوردين والمستشارين العرب قناة "
            "جديدة: بِع «حزمة مكتب وكيل» تجمع برمجيات التعاون، نظام "
            "التشغيل، والأجهزة في عرض واحد للمؤسسات الإقليمية."
        ),
        "why": (
            "لماذا يهمّك: مؤسسات تريد وكلاء على أرضية موحّدة؛ مصنّعو "
            "أجهزة يبحثون عن سوق مؤسسي؛ فرق تقنية تقلّل تشتت المنصات؛ "
            "اقتصاد الخليج يستورد حلول مكتب ذكية بسرعة."
        ),
        "caps": (
            "القدرات الأساسية: Agent OS؛ DingTalk Real؛ أجهزة مؤسسية؛ "
            "وكلاء متصلة بالعالم الفعلي؛ Alibaba؛ 23 ديسمبر 2025؛ "
            "تعاون مؤسسي؛ مناسب للتكامل والاستشارة."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «خارطة وكيل DingTalk» — تحليل سير عمل + "
            "اختيار وكلاء أولى + خطة أجهزة — خلال 6–12 يومًا بـ1900–8200 "
            "دولار لمؤسسة 80–300 موظفًا."
        ),
        "money_title": "💡 كيف تربح من DingTalk Agent OS Arabic؟",
        "money": [
            "<strong>تصميم حزمة وكلاء + خطة نشر Agent OS وDingTalk Real:</strong> 6–12 يومًا — 1900–8200 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة الوكلاء وتدريب فرق التعاون:</strong> — 320–1380 دولار/مؤسسة/شهر.",
            "<strong>ندوة «من الدردشة إلى وكيل مادي» لقادة التحول الرقمي:</strong> — 55–220 دولار/مقعد.",
            "<strong>دليل عربي لمقارنة DingTalk Agent OS مع منصات غربية:</strong> — 45–175 دولار.",
        ],
        "tags": ["Alibaba", "DingTalk", "Agent OS", "Hardware", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Harmix PAM Arabic: مدير ذكي يتذكّر — اخرج من فخ إعادة كتابة "
            "المطالبة كل مرة مع منطق استباقي يعرف متى يصمت!"
        ),
        "lead": (
            "«كتبتُ لروبوت الدردشة نفس تعليمات النبرة للمرة الخامسة هذا "
            "الأسبوع». في 22 ديسمبر 2025، أطلقت <strong>Harmix</strong> "
            "<strong>Harmix PAM Arabic</strong> (Proactive AI Manager) للجميع: "
            "وكيل مستقل يحتفظ بالسياق عبر الجلسات — يفضّل التفضيلات "
            "والنبرة وتاريخ المشاريع دون أن تعيد رفع «وثيقة الصوت "
            "العلامي» في كل مهمة. يعمل كـ«رئيس أركان» رقمي: يراقب سير "
            "العمل مثل البريد و<strong>Linear</strong>، يُعدّ مسودات "
            "استباقية، لكنه يستخدم بنية «فحص الحالة» لتجنّب التداخل "
            "إذا تحرّك البشر أولًا — فلا فوضى رقمية من تدخّل بلا معنى. "
            "كل تصحيح لمسودة يصبح تدريبًا دائمًا عبر حقن المعرفة "
            "وإجراءات التشغيل المعيارية. للمبيعات وإدارة المجتمعات "
            "والعمليات العربية: بِع «ذاكرة مؤسسة» قبل أن يغرق الفريق "
            "في هندسة المطالبات."
        ),
        "why": (
            "لماذا يهمّك: اعتماد الذكاء الاصطناعي توقّف عند إرهاق السياق؛ "
            "فرق صغيرة تحتاج ردودًا جاهزة دون توظيف مهندسي مطالبات؛ "
            "وكالات تستطيع تغليف PAM كخدمة «مدير افتراضي»."
        ),
        "caps": (
            "القدرات الأساسية: PAM؛ ذاكرة دائمة؛ استباقية؛ State-Check؛ "
            "حقن معرفة؛ Linear وبريد؛ 22 ديسمبر 2025؛ مناسب للمبيعات "
            "والعمليات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع PAM» — خرائط سياق + 8 سيناريوهات "
            "مدربة + سياسة صمت/تدخل — خلال 4–8 أيام بـ1200–5400 دولار "
            "لفريق 5–25 شخصًا."
        ),
        "money_title": "💡 كيف تربح من Harmix PAM Arabic؟",
        "money": [
            "<strong>إعداد PAM مع ذاكرة العلامة وسيناريوهات استباقية:</strong> 4–8 أيام — 1200–5400 دولار/عميل.",
            "<strong>اشتراك شهري: ضبط المسودات وتوسيع المعرفة المحقونة:</strong> — 280–1180 دولار/فريق/شهر.",
            "<strong>ورشة «ذاكرة الوكيل دون هندسة مطالبات» للفرق التجارية:</strong> — 48–195 دولار/مقعد.",
            "<strong>قوالب إجراءات تشغيل عربية لمسارات المبيعات والدعم:</strong> — 40–165 دولار.",
        ],
        "tags": ["Harmix", "PAM", "Memory", "Proactive", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Concentrix Agentic AI Arabic: أربعة وكلاء جاهزون للعلامة "
            "— دعم منتج، تتبع طلب، مواعيد، وتحصيل بصوت يفهم العميل!"
        ),
        "lead": (
            "«نريد الذكاء الاصطناعي لكن لا نملك سنة لبناء وكيل من الصفر». "
            "في 22 ديسمبر 2025، أعلنت <strong>Concentrix</strong> عن مجموعة "
            "<strong>Concentrix Agentic AI Arabic</strong>: وكلاء محادثة "
            "جاهزون، مُصمَّمون ليكونوا واعين عاطفيًا، يُضافون لتجربة "
            "العلامة بسرعة دون تعقيد بناء من الداخل. «مجموعة البداية» "
            "تضم أربعة وكلاء: <strong>دعم المنتج</strong>، "
            "<strong>حالة الطلب</strong>، <strong>جدولة المواعيد</strong>، "
            "و<strong>التحصيل</strong> — لأكثر تحديات العملاء شيوعًا. "
            "يُجيبون ويتتبّعون ويُجدولون ويُعالجون المدفوعات بلغة "
            "العلامة وبفهم وتعاطف قابل للضبط. شريك مثل <strong>Nespresso</strong> "
            "نشر روبوتات B2C وB2B لرفع كفاءة خدمة العملاء — إشارة إلى "
            "نضج الحزمة الجاهزة. لوكالات مراكز الاتصال والتجارة العربية: "
            "بِع «إطلاق وكيل في أسبوع» مع قياس علاقة العميل لا التوفير "
            "فقط."
        ),
        "why": (
            "لماذا يهمّك: علامات تجزئة وبنوك تريد نتائج سريعة؛ BPO عربي "
            "يُعيد تغليف الوكلاء كخدمة مُدارة؛ انتقال من «توفير تكلفة» "
            "إلى «بناء ولاء»."
        ),
        "caps": (
            "القدرات الأساسية: Agentic AI؛ دعم منتج؛ تتبع طلب؛ مواعيد؛ "
            "تحصيل؛ وعي عاطفي؛ 22 ديسمبر 2025؛ Nespresso؛ مناسب للتجزئة "
            "والخدمات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع الوكيل الجاهز» — اختيار وكيل + "
            "ضبط الصوت + اختبار 200 محادثة — خلال 5–10 أيام بـ2100–8800 "
            "دولار لعلامة إقليمية."
        ),
        "money_title": "💡 كيف تربح من Concentrix Agentic AI Arabic؟",
        "money": [
            "<strong>تفعيل وكيل Concentrix واحد أو أكثر مع هوية علامة عربية:</strong> 5–10 أيام — 2100–8800 دولار/عميل.",
            "<strong>اشتراك شهري: تحسين الحوار وقياس الرضا:</strong> — 350–1450 دولار/علامة/شهر.",
            "<strong>ورشة «من رد آلي إلى وكيل علاقة» لمديري التجربة:</strong> — 62–248 دولار/مقعد.",
            "<strong>حزمة اختبارات محادثة عربية (لهجات + امتثال):</strong> — 55–210 دولار.",
        ],
        "tags": ["Concentrix", "Contact Center", "Agents", "CX", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Laivly Ask Sidd Arabic: مساعد معرفة داخل سطح مكتب الوكيل "
            "— إجابات مركّبة من وثائقك المتعارضة دون قفز بين التبويبات!"
        ),
        "lead": (
            "«الوكيل يبحث في خمس قواعد بيانات والعميل ينتظر». في 23 ديسمبر "
            "2025، أطلقت <strong>Laivly</strong> "
            "<strong>Laivly Ask Sidd Arabic</strong>: مساعد معرفة محادثي "
            "يُضمَّن في سطح مكتب موظف مركز الاتصال. يطرح الوكيل البشري "
            "أسئلة بلغة طبيعية ويستلم إرشادًا مختصرًا مبنيًا على معرفتك "
            "التشغيلية الفعلية — سياسات، أدلة، أسئلة شائعة، ملفات PDF، "
            "حتى عندما تكون الوثائق قديمة أو متناقضة. يجمع عدة مصادر "
            "في إجابة واحدة، يُلخّص ما يهمّ أثناء المكالمة لا يغرقك "
            "بالمستند الكامل، ويُنبّه عند تعارض المحتوى لتختار الإصدار "
            "المرجّح عبر <strong>Sidd Studio</strong>. يستمع لسياق المحادثة "
            "الحيّة، ويمشي خطوة بخطوة في الحل، ويتكامل مع أي مكدس تقني "
            "لمراكز الاتصال دون قيود مورّد واحد. للبنوك والاتصالات والتجزئة "
            "العربية: بِع «معرفة واحدة في نافذة واحدة» قبل موسم الذروة."
        ),
        "why": (
            "لماذا يهمّك: تقليل زمن المعالجة وزيادة ثقة الوكيل؛ إدارة "
            "صراعات السياسات الداخلية؛ يعمل مع البنية الحالية دون هجرة "
            "منصة."
        ),
        "caps": (
            "القدرات الأساسية: Ask Sidd؛ معرفة محادثية؛ Sidd Studio؛ "
            "سياق مكالمة؛ تلخيص؛ تعارض وثائق؛ 23 ديسمبر 2025؛ CCaaS "
            "محايد؛ مناسب للبنوك والاتصالات."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «30 يوم Sidd» — ربط مصادر + حل تعارضات "
            "+ تدريب 40 وكيلًا — خلال 10–18 يومًا بـ2400–10200 دولار "
            "لمركز 150 مقعدًا."
        ),
        "money_title": "💡 كيف تربح من Laivly Ask Sidd Arabic؟",
        "money": [
            "<strong>ربط قواعد المعرفة وتشغيل Ask Sidd لمركز اتصال:</strong> 10–18 يومًا — 2400–10200 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث الوثائق وتحليل فجوات المعرفة:</strong> — 380–1580 دولار/مركز/شهر.",
            "<strong>ورشة «حل تعارض السياسات» لفرق الجودة:</strong> — 68–272 دولار/مقعد.",
            "<strong>قوالب استعلامات عربية لقطاعات (بنوك، اتصالات، تأمين):</strong> — 50–205 دولار.",
        ],
        "tags": ["Laivly", "Ask Sidd", "Knowledge", "Contact Center", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 23 ديسمبر 2026 | 4 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 23 ديسمبر 2026</span>
        <span>🌆 4 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 23 ديسمبر 2026 — 4 مساءً (UTC)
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