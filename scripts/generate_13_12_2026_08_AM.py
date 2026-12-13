#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 341-13-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 341
FILE_STEM = f"{EDITION_NUM}-13-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "LangChain Polly Arabic · AutonomyAI Studio Arabic · "
    "Piebald Arabic · Pillar Security RedGraph Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من LangChain Polly Arabic مهندس الوكيل الذكي داخل LangSmith الذي يحلّل مئات خطوات "
    "التتبّع ويُعيد صياغة المطالبات بلغة طبيعية، إلى AutonomyAI Studio Arabic الذي يفتح "
    "بناء البرمجيات للمنتج والعمليات دون سطر كود ويحوّل النية إلى إنتاج حقيقي، ومن Piebald "
    "Arabic بيئة تطوير وكيلية قابلة للتخصيص الكامل مع ملفات تعريف وتحكم بكل معاملات النموذج، "
    "إلى Pillar Security RedGraph Arabic الذي يرسم سطح هجوم الوكلاء في بيئة التشغيل الفعلية "
    "ويُغذّي حواجز الحماية تلقائيًا — أربع قصص صباحية في 13 ديسمبر 2026 لمن يريد دخلًا "
    "من تصحيح الوكلاء وبناء للغير التقنيين وأدوات المطوّرين وأمن الذكاء الاصطناعي!"
)

HERO_SUB = (
    "صباح المستشارين والمطوّرين: الوكيل الذي يعمل «أحيانًا» لن يُباع بسعر مرتفع — لكن من "
    "يبيع تشخيصًا ذكيًا للتتبّع، أو جسرًا بين فريق المنتج والهندسة، أو استوديو وكيل مخصّص "
    "للعملاء، أو تدقيق أمن وكلاء مع تقارير معتمدة، يملك أربعة منتجات خدمية قبل الظهر. "
    "أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عربي جذّاب، حقائق من السوق، وأرقام يمكن "
    "تضمينها في عرض اليوم."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "LangChain Polly Arabic: مهندس وكيل داخل LangSmith — يفكّ أسرار التتبّع "
            "الطويل ويُحسّن المطالبات بنقرة محادثة!"
        ),
        "lead": (
            "«فتحت التتبّع ورأيت ثلاثمائة خطوة — وما زلت لا أعرف أين انحرف الوكيل عن المسار». "
            "في 10 ديسمبر 2025، أطلقت <strong>LangChain</strong> <strong>LangChain Polly Arabic</strong> "
            "في النسخة التجريبية: مساعد ذكاء اصطناعي مدمج في <strong>LangSmith</strong> لمساعدتك على "
            "تصحيح الأخطاء وتحليل المحادثات وهندسة مطالبات أفضل. الفكرة ليست استبدال المهندس، "
            "بل تسريع ما يُجيده الوكيل فعلًا: قراءة أنماط عبر مئات الخطوات، وتحديد مواضع الفشل "
            "الخفية، واقتراح صياغات دقيقة للتعليمات. في عرض التتبّع، تسأل Polly: «هل أخطأ الوكيل؟» "
            "أو «لماذا اختار هذا المسار؟»؛ في عرض المحادثة الكاملة، يُلخّص ساعات من التفاعل "
            "ويكشف أين فقد السياق؛ وفي هندسة المطالبات، تصف السلوك المطلوب فيُحدّث Polly "
            "المطالبة، المخططات المنظمة، تعريفات الأدوات، وأمثلة few-shot دون تعديل يدوّي لآلاف "
            "الأسطر."
        ),
        "why": (
            "لماذا يهمّك: كل وكالة عرب تبني وكلاء للعملاء تحتاج تشخيصًا أسرع من الفحص اليدوي؛ "
            "يقلّل زمن إصلاح الحوادث بعد الإطلاق؛ فرصة باقة «مراجعة تتبّع أسبوعية»؛ مناسب لفرق "
            "تدريب نماذج داخلية؛ يكمّل LangSmith Agent Builder دون تكرار نفس الخبر السابق."
        ),
        "caps": (
            "القدرات الأساسية: Polly؛ LangSmith؛ تحليل تتبّع؛ تحليل محادثة Thread؛ هندسة مطالبات؛ "
            "مخططات منظمة؛ أدوات؛ few-shot؛ لغة طبيعية؛ بيتا."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «طبيب الوكيل» — تدقيق 5 تتبّعات فاشلة + خطة إصلاح مطالبات "
            "بـ520–4160 دولار + 130–520 دولار/شهر للمراجعة يخدم شركات ناشئة ووكالات في لبنان "
            "والإمارات ومصر."
        ),
        "money_title": "💡 كيف تربح من LangChain Polly Arabic؟",
        "money": [
            "<strong>تدقيق تتبّعات + إصلاح مطالبات + تدريب فريق:</strong> 5–14 يومًا — 520–4160 دولار/عميل.",
            "<strong>مراجعة أسبوعية لمحادثات وكلاء إنتاج:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>قائمة تحقق تشخيص 50 سؤالًا لـ Polly:</strong> — 45–180 دولار/تحميل.",
            "<strong>ورشة «اقرأ التتبّع كخبير»:</strong> — 34–136 دولار/مقعد.",
        ],
        "tags": ["LangChain", "Polly", "LangSmith", "Debugging", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "AutonomyAI Studio Arabic: من نية فريق المنتج إلى برمجيات قابلة للنشر — "
            "الهندسة تركز على القرارات الكبرى لا على الترجمة!"
        ),
        "lead": (
            "«عارفون ماذا نريد بالضبط — لكن قائمة انتظار الهندسة ثلاثة أشهر». في 10 ديسمبر 2025، "
            "أطلقت <strong>AutonomyAI</strong> <strong>AutonomyAI Studio Arabic</strong> على الويب: "
            "خطوة لتوسيع قوة المنصة خارج بيئة المطوّر فقط. الهدف صريح: تمكين المنتج والتصميم "
            "والعمليات من التعبير عن النية، تجربة الأفكار، وضبط الواجهات، بينما الأنظمة الذاتية "
            "في AutonomyAI تحوّل ذلك إلى كود عالي الجودة يفهم السياق ويقرأ المتطلبات ويُصلح "
            "المشكلات. الهندسة لا تختفي — بل تنتقل إلى قرارات القيمة العالية، بينما يُنجَز جسر "
            "«الفكرة إلى التنفيذ» بواسطة ذكاء مستقل. هذا يغيّر نموذج التعاون داخل الشركات التي "
            "كانت تفصل «من يعرف ماذا» عن «من يستطيع بناء ماذا»."
        ),
        "why": (
            "لماذا يهمّك: فرصة استشارة «غرفة نية» للشركات العربية بلا فرق هندسة ضخمة؛ مناسب "
            "لتحديات التحول الرقمي في القطاع العام والتعليم؛ يقلّل دورة POC للمنتجات الداخلية؛ "
            "قابل للتغليف كاشتراك ورش عملية شهرية؛ يخدم وكالات تقنية تخدم عملاء غير تقنيين."
        ),
        "caps": (
            "القدرات الأساسية: AutonomyAI Studio؛ ويب؛ نية المنتج؛ غير تقنيين؛ توليد كود؛ سياق؛ "
            "متطلبات؛ تعاون مع الهندسة؛ إنتاجية."
        ),
        "creators": (
            "للمبدعين العرب: برنامج «أسبوع النية» — ورشة أصحاب منتج + نموذج أولي على Studio "
            "+ تسليم مواصفات للهندسة بـ580–4640 دولار + 145–580 دولار/شهر للتوجيه يخدم شركات "
            "تأمين وتجزئة في السعودية والكويت."
        ),
        "money_title": "💡 كيف تربح من AutonomyAI Studio Arabic؟",
        "money": [
            "<strong>ورشة نية + نموذج Studio + مواصفات هندسة:</strong> 7–17 يومًا — 580–4640 دولار/عميل.",
            "<strong>جلسات توجيه منتج شهريًا:</strong> — 145–580 دولار/عميل/شهر.",
            "<strong>قالب ورشة «من الفكرة إلى نموذج» لقطاع واحد:</strong> — 52–208 دولار/قالب.",
            "<strong>ندوة «بناء بلا كود حقيقي»:</strong> — 36–144 دولار/مقعد.",
        ],
        "tags": ["AutonomyAI", "Studio", "Product", "No-Code", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Piebald Arabic: تحكّم وكيلي للمطوّرين — مطالبة نظام فارغة افتراضيًا، "
            "ملفات تعريف، ومعاملات النموذج بين يديك!"
        ),
        "lead": (
            "«أريد وكيلًا يعمل بقواعدي لا بقواعد المصمّم — لكن كل أداة جاهزة تفرض سلوكًا أنا "
            "لا أريده». في 10 ديسمبر 2025، أعلن فريق <strong>Piebald</strong> الإصدار الأول "
            "<strong>Piebald Arabic</strong> v0.1.0: أداة تطوير وكيلية مفتوحة المجلدات والمحادثة "
            "والبناء. الافتراضي مهم: <strong>مطالبة النظام فارغة</strong> — أنت من يصوغ السلوك "
            "بالكامل من الشريط الجانبي. يمكن ضبط درجة الحرارة وtop P ورموز الإيقاف، وجهد "
            "الاستدلال والتخزين المؤقت للمطالبة، وإنشاء «ملفات تعريف» قابلة لإعادة الاستخدام "
            "كوكلاء أو إعدادات مسبقة. الأدوات المدمجة تشمل قراءة وكتابة الملفات والبحث وتشغيل "
            "الأوامر؛ دعم MCP وويب قادم قريبًا. الهدف: تجربة تحكّم للمطوّرين الذين يبنون "
            "منتجات وكيلية مخصّصة أو يختبرون نماذج محلية."
        ),
        "why": (
            "لماذا يهمّك: مناسب لاستشاريي أدوات يبيعون «ملف تعريف وكيل» لكل عميل؛ يخدم مختبرات "
            "الذكاء الاصطناعي العربية؛ فرصة تدريب على ضبط السلوك بدل الاعتماد على CLI جاهز؛ "
            "قاعدة لتقديم خدمة white-label؛ يجذب مطوّرين يشعرون بقيود Claude Code أو Gemini CLI."
        ),
        "caps": (
            "القدرات الأساسية: Piebald؛ v0.1.0؛ مطالبة فارغة؛ ملفات تعريف؛ hyperparameters؛ "
            "reasoning effort؛ prompt caching؛ ملفات؛ طرفية؛ MCP قريبًا؛ مفتوح المجلد."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل مخصّص بملف تعريف» — تصميم سلوك + أدوات + تسليم Piebald "
            "بـ440–3520 دولار + 110–440 دولار/شهر للتحديث يخدم شركات برمجيات ومستقلين في المغرب "
            "وتونس والأردن."
        ),
        "money_title": "💡 كيف تربح من Piebald Arabic؟",
        "money": [
            "<strong>تصميم ملف تعريف + إعداد أدوات + تسليم:</strong> 4–12 يومًا — 440–3520 دولار/عميل.",
            "<strong>صيانة مطالبة ومعاملات شهريًا:</strong> — 110–440 دولار/عميل/شهر.",
            "<strong>مكتبة 5 ملفات تعريف قطاعية:</strong> — 40–160 دولار/حزمة.",
            "<strong>معسكر «صمّم وكيلك من الصفر»:</strong> — 30–120 دولار/مقعد.",
        ],
        "tags": ["Piebald", "Agents", "Developers", "Profiles", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Pillar Security RedGraph Arabic: خريطة هجوم الوكلاء الحية — اختبار مستمر "
            "من المتصفح وحلقة مغلقة مع حواجز الحماية!"
        ),
        "lead": (
            "«اختبرنا النموذج في العزل — لكن الوكيل في الإنتاج يصل إلى قاعدة بيانات وفواتير "
            "وAPI لم نتوقّعها». في 10 ديسمبر 2025، كشفت <strong>Pillar Security</strong> عن "
            "<strong>Pillar Security RedGraph Arabic</strong>: أول أداة لرسم سطح الهجوم واختبار "
            "الوكلاء بشكل مستمر يتفاعل مع أنظمة الذكاء الاصطناعي عبر المتصفح في بيئتها الفعلية. "
            "تعمل مع أي وكيل ويب، بما في ذلك ما يُبنى على <strong>Microsoft Copilot</strong> "
            "و<strong>Salesforce Agentforce</strong> و<strong>Google Agentspace</strong> و<strong>n8n</strong>. "
            "RedGraph يرسم كل اتصال وصلاحية ومسار محتمل من المطالبة إلى النظام الخلفي، ويُصدّق "
            "الثغرات فعليًا؛ ثم تُغذّى النتائج حواجز Pillar التكيفية لتتحسّن الدفاعات مع كل دورة "
            "اختبار — حلقة مغلقة بين الاختبار الأحمر والحماية."
        ),
        "why": (
            "لماذا يهمّك: طلب متزايد على أمن الوكلاء في البنوك والاتصالات العربية؛ فرصة تقارير "
            "امتثال قبل إطلاق وكيل؛ يكمّل بناء الوكلاء بخدمة «تدقيق RedGraph»؛ مناسب لمزودي "
            "SOC ومراكز عمليات أمنية؛ يُسعّر كقيمة مخاطر لا كساعات فقط."
        ),
        "caps": (
            "القدرات الأساسية: RedGraph؛ Pillar Security؛ سطح هجوم؛ اختبار مستمر؛ متصفح؛ "
            "وكلاء ويب؛ exploit validated؛ guardrails تكيفية؛ Copilot؛ Agentforce؛ n8n."
        ),
        "creators": (
            "للمبدعين العرب: عرض «تدقيق وكيل قبل الإطلاق» — جلسة RedGraph + تقرير مخاطر + خطة "
            "معالجة بـ720–5760 دولار + 180–720 دولار/شهر للاختبار الدوري يخدم بنوك وتقنية "
            "مالية في قطر ومصر والإمارات."
        ),
        "money_title": "💡 كيف تربح من Pillar Security RedGraph Arabic؟",
        "money": [
            "<strong>تدقيق RedGraph + تقرير مخاطر + خطة معالجة:</strong> 9–20 يومًا — 720–5760 دولار/عميل.",
            "<strong>اختبار دوري ومراجعة حواجز شهريًا:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>قائمة ضوابط امتثال وكلاء جاهزة:</strong> — 55–220 دولار/قائمة.",
            "<strong>ندوة «أمن الوكيل لغير خبراء الأمن»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Pillar", "RedGraph", "Security", "Agents", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 13 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 13 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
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
          📰 #{EDITION_NUM} — 13 ديسمبر 2026 — 08 صباحاً (UTC)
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