#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 399-01-01-2027 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 399
FILE_STEM = f"{EDITION_NUM}-01-01-2027 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI Operator Pro Arabic · GitHub Copilot Agent Mode Arabic · "
    "Hugging Face LeRobot Studio Arabic · Datadog LLM Observability 2 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI Operator Pro Arabic الذي يُنفّذ حجوزات وتقارير وعمليات CRM "
    "على المتصفح بسجل تدقيق مؤسسي وموافقات فريق، "
    "إلى GitHub Copilot Agent Mode Arabic الذي يُحوّل مهمة عربية في issue "
    "إلى خطة فرعية وطلبات سحب قبل نهاية الدوام، "
    "ومن Hugging Face LeRobot Studio Arabic الذي يُسجّل حركات الذراع ويُدرّب "
    "سياسة نشر للمستودعات والمستودعات في الخليج، "
    "إلى Datadog LLM Observability 2 Arabic الذي يرصد تكلفة الوكلاء والهلوسة "
    "والتأخير قبل أن يشتكي العميل — "
    "أربع قصص مسائية في أول يناير 2027 لمن يريد أدوات عالمية ودخلًا يُضيء الغروب!"
)

HERO_SUB = (
    "مساء من يريد بيع الوكلاء لا شراءها فقط: Operator Pro للبيع المؤسسي، "
    "Agent Mode لاستوديوهات البرمجيات، LeRobot Studio لفرق الأتمتة الصناعية، "
    "ومراقبة LLM لكل SaaS يُشغّل نماذج في الإنتاج. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر "
    "يُحوّل الخبر إلى خطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI Operator Pro Arabic: أتمتة متصفح للشركات "
            "— سجل تدقيق، موافقات فريق، ومهام CRM قبل إغلاق المكتب!"
        ),
        "lead": (
            "«الوكيل أنجز المهمة — لكن لا أحد يعرف ماذا ضغط». "
            "في 30 ديسمبر 2026، أطلقت <strong>OpenAI</strong> "
            "<strong>Operator Pro</strong> ضمن حزمة "
            "<strong>OpenAI Operator Pro Arabic</strong>: طبقة مؤسسية فوق وكيل "
            "استخدام الحاسوب تُشغّل مسارات متعددة الخطوات على الويب — حجز سفر، "
            "إدخال بيانات، رفع تقارير، تحديث سجلات CRM — مع "
            "<strong>سجل تدقيق كامل</strong>، و<strong>موافقات مدير</strong> على "
            "الإجراءات الحساسة، وتقارير استخدام بالعربية للفرق المالية. "
            "يدعم تكامل Slack وMicrosoft Teams لتنبيهات «ينتظر موافقتك»، "
            "ومواءمة مع ChatGPT Enterprise لسياسات بيانات موحّدة. "
            "للوكالات في دبي وأبوظبي: عرض «أسبوع Operator آمن» لشركات "
            "التأمين والعقارات التي تكرر نفس الإدخالات يوميًا."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل Operator من تجربة فردية إلى منتج قابل للبيع؛ "
            "سجل التدقيق يُرضي الامتثال؛ يفتح عقود صيانة شهرية؛ "
            "يتطلّب تدريب المستخدمين على الحدود؛ لا يُلغي الحاجة لمراجعة "
            "القرارات عالية المخاطر."
        ),
        "caps": (
            "القدرات الأساسية: OpenAI؛ Operator Pro؛ أتمتة متصفح؛ سجل تدقيق؛ "
            "موافقات؛ Enterprise؛ ديسمبر 2026؛ CRM؛ تقارير عربية."
        ),
        "creators": (
            "للمبدعين العرب: حزمة نشر Operator Pro مع سياسات موافقة وثلاث مسارات "
            "اختبار — 8–12 يومًا بـ3200–12800 دولار للمؤسسات المتوسطة."
        ),
        "money_title": "💡 كيف تربح من OpenAI Operator Pro Arabic؟",
        "money": [
            "<strong>نشر Operator Pro مع مسارات وتدقيق وموافقات:</strong> 8–12 يومًا — 3200–12800 دولار/عميل.",
            "<strong>مراقبة شهرية لجلسات الوكيل وضبط الحدود:</strong> — 480–1920 دولار/عميل/شهر.",
            "<strong>ورشة «أتمتة ويب بأمان للفرق العربية»:</strong> — 72–288 دولار/مقعد.",
            "<strong>قوالب عربية لسياسة موافقات Operator:</strong> — 55–220 دولار.",
        ],
        "tags": ["OpenAI", "Operator Pro", "Enterprise", "Browser", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "GitHub Copilot Agent Mode Arabic: وكيل برمجة مستقل "
            "— من issue عربي إلى خطة وطلبات سحب بمراجعة بشرية!"
        ),
        "lead": (
            "«المهمة واضحة في التذكرة — لكن لا وقت لست ساعات refactor». "
            "في ديسمبر 2026، أعلنت <strong>GitHub</strong> عن "
            "<strong>Copilot Agent Mode</strong> ضمن "
            "<strong>GitHub Copilot Agent Mode Arabic</strong>: وضع يُشغّل "
            "وكيلًا يقرأ المستودع والتذاكر والوثائق، يُجزّئ العمل إلى مهام فرعية، "
            "يفتح فروعًا، يُحرر الملفات، يُشغّل الاختبارات، ويفتح "
            "<strong>pull requests</strong> مع ملخص بالعربية للمراجعين. "
            "يدعم <strong>خطوات إيقاف</strong> تتطلب موافقة قبل دمج تغييرات "
            "حساسة، وتكامل GitHub Actions للتحقق الآلي. "
            "الهدف: فرق منتج في الرياض وبيروت تُسلّم ميزات أسرع دون "
            "التخلي عن بوابات الجودة. للمستشارين: بيع «بوابة Agent Mode» "
            "لشركة ناشئة قبل جولة التمويل التالية."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع التسليم مع شفافية في Git؛ يفتح خدمات إعداد "
            "قوالب مهام عربية؛ يقلّل العمل اليدوي على التذاكر المتكررة؛ "
            "يحتاج ضبط صلاحيات المستودع؛ لا يستبدل مراجعة الأمن والهندسة."
        ),
        "caps": (
            "القدرات الأساسية: GitHub؛ Copilot؛ Agent Mode؛ تذاكر؛ فروع؛ "
            "اختبارات؛ pull requests؛ موافقات؛ ديسمبر 2026؛ فرق برمجة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «سير عمل Agent Mode» — قوالب تذاكر + "
            "بوابات مراجعة — 10–15 يومًا بـ4500–18000 دولار."
        ),
        "money_title": "💡 كيف تربح من GitHub Copilot Agent Mode Arabic؟",
        "money": [
            "<strong>إعداد Agent Mode مع بوابات مراجعة وCI:</strong> 10–15 يومًا — 4500–18000 دولار.",
            "<strong>دعم شهري لضبط تذاكر الوكيل والسياسات:</strong> — 520–2080 دولار/شهر.",
            "<strong>دورة «من التذكرة إلى PR بالوكيل» للمطوّرين:</strong> — 85–340 دولار/مقعد.",
            "<strong>مكتبة قوالب issues عربية لـ Agent Mode:</strong> — 60–240 دولار.",
        ],
        "tags": ["GitHub", "Copilot", "Agent Mode", "DevOps", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Hugging Face LeRobot Studio Arabic: استوديو روبوت من المتصفح "
            "— تسجيل، تدريب، ونشر سياسة للمستودعات!"
        ),
        "lead": (
            "«الذراع تعمل في المعمل — لكن البيانات عالقة على قرص محلي». "
            "في 28 ديسمبر 2026، أطلقت <strong>Hugging Face</strong> "
            "<strong>LeRobot Studio</strong> تحت اسم "
            "<strong>Hugging Face LeRobot Studio Arabic</strong>: واجهة "
            "موحّدة لتسجيل حركات الروبوت، معاينة الحلقات، تدريب سياسات "
            "التعلّم، ونشر النماذج إلى Hub مع إصدارات وقيود وصول. "
            "تتكامل مع أذرع شائعة وبيانات <strong>LeRobot</strong> القياسية، "
            "وتدعم تدفّقات <strong>بثّ البيانات</strong> لتقليل زمن الانتظار "
            "بين التجربة والتدريب. واجهة اللغة العربية تُركّز على تسميات "
            "المهام وسجلات السلامة للفرق الصناعية في السعودية والإمارات. "
            "لروّاد Physical AI: حزمة «أسبوع LeRobot» لمستودع لوجستي صغير."
        ),
        "why": (
            "لماذا يهمّك: يُخفّض عتبة دخول أتمتة الروبوت؛ يفتح استشارات "
            "بيانات ونشر؛ مناسب لشركاء تكامل صناعي؛ يتطلّب بيئة أمان "
            "حقيقية؛ لا يُلغي حاجة مهندسي التحكم."
        ),
        "caps": (
            "القدرات الأساسية: Hugging Face؛ LeRobot Studio؛ تسجيل؛ تدريب؛ "
            "Hub؛ بث بيانات؛ ديسمبر 2026؛ روبوتات؛ لوجستيات."
        ),
        "creators": (
            "للمبدعين العرب: نشر LeRobot Studio مع حملة بيانات أسبوعية — "
            "14–21 يومًا بـ7000–28000 دولار لمصنع أو مستودع تجريبي."
        ),
        "money_title": "💡 كيف تربح من Hugging Face LeRobot Studio Arabic؟",
        "money": [
            "<strong>تشغيل LeRobot Studio مع حملة تسجيل ونشر:</strong> 14–21 يومًا — 7000–28000 دولار.",
            "<strong>إدارة بيانات ونماذج Hub شهريًا:</strong> — 640–2560 دولار/عميل/شهر.",
            "<strong>ورشة «من التسجيل إلى السياسة» للفرق الصناعية:</strong> — 90–360 دولار/مقعد.",
            "<strong>دليل عربي لمعايير سلامة تسجيل الروبوت:</strong> — 70–280 دولار.",
        ],
        "tags": ["Hugging Face", "LeRobot", "Robotics", "Studio", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Datadog LLM Observability 2 Arabic: مراقبة الوكلاء في الإنتاج "
            "— تكلفة، تأخير، وهلوسة قبل شكوى العميل!"
        ),
        "lead": (
            "«الوكيل يعمل — حتى فشل فجأة وارتفعت الفاتورة ثلاثة أضعاف». "
            "في 29 ديسمبر 2026، وسّعت <strong>Datadog</strong> "
            "<strong>LLM Observability</strong> إلى إصدار "
            "<strong>Datadog LLM Observability 2 Arabic</strong>: لوحات "
            "تُتبّع كل استدعاء نموذج وكل أداة وكيل، مع تفصيل "
            "<strong>التكلفة لكل مستخدم وكل ميزة</strong>، وتنبيهات على "
            "زمن الاستجابة والأخطاء، ومؤشرات <strong>جودة الاسترجاع</strong> "
            "للكشف المبكر عن هلوسة في RAG. تقارير عربية جاهزة لفرق "
            "المنتج والمالية، وتكامل مع OpenTelemetry لبيئات مختلطة. "
            "مصمّم لشركات SaaS في MENA التي أطلقت وكلاء دعم ومبيعات "
            "وتحتاج إثباتًا للإدارة أن AI قابل للقياس لا «صندوق أسود». "
            "للمستشارين: عرض تدقيق مراقبة أسبوع واحد قبل تجديد عقد LLM."
        ),
        "why": (
            "لماذا يهمّك: يفتح خدمات تدقيق ولوحات عربية؛ يُبرر تسعير SaaS "
            "مبني على AI؛ يقلّل مفاجآت الفواتير؛ يحتاج ربطًا صحيحًا بالتطبيق؛ "
            "لا يُصلح نموذجًا ضعيفًا بمفرده."
        ),
        "caps": (
            "القدرات الأساسية: Datadog؛ LLM Observability؛ تكلفة؛ تأخير؛ "
            "RAG؛ تنبيهات؛ OpenTelemetry؛ ديسمبر 2026؛ SaaS؛ تقارير عربية."
        ),
        "creators": (
            "للمبدعين العرب: تدقيق وتنصيب لوحات LLM Observability — "
            "5–8 أيام بـ2400–9600 دولار لمنتج يعمل في الإنتاج."
        ),
        "money_title": "💡 كيف تربح من Datadog LLM Observability 2 Arabic؟",
        "money": [
            "<strong>تدقيق ونشر لوحات LLM Observability 2:</strong> 5–8 أيام — 2400–9600 دولار/عميل.",
            "<strong>مراجعة شهرية للتكلفة وجودة الاسترجاع:</strong> — 400–1600 دولار/عميل/شهر.",
            "<strong>ورشة «قِس وكيلك قبل توسيع الميزانية»:</strong> — 68–272 دولار/مقعد.",
            "<strong>قوالب تنبيهات عربية لهدر tokens:</strong> — 48–192 دولار.",
        ],
        "tags": ["Datadog", "LLM", "Observability", "SaaS", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 1 يناير 2027 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 1 يناير 2027</span>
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
          📰 #{EDITION_NUM} — 1 يناير 2027 — 04 مساءً (UTC)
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