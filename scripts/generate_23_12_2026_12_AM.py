#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 370-23-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 370
FILE_STEM = f"{EDITION_NUM}-23-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI GPT-5.2 ChatGPT Arabic · Anthropic Claude Excel Agent Mode Arabic · "
    "Google Search Live Translation Arabic · Microsoft Foundry Tools Hub Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI GPT-5.2 ChatGPT Arabic الذي يُرفع سقف العمل المعرفي إلى "
    "نحو 70.9٪ على اختبار GDPval بين أوضاع Instant وThinking وPro، إلى "
    "Anthropic Claude Excel Agent Mode Arabic الذي يمنحك خيار «جرّب Claude» "
    "داخل جداول Excel لبناء صيغ وتحليل بيانات بأسلوب مختلف، ومن Google "
    "Search Live Translation Arabic الذي يحفظ نبرة المتحدث أثناء ترجمة حيّة "
    "لأكثر من 70 لغة في التطبيق والبحث، إلى Microsoft Foundry Tools Hub "
    "Arabic الذي يُجمع اكتشاف وربط أدوات MCP عبر أكثر من 1400 نظام أعمال "
    "— أربع قصص ليلية في 23 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ "
    "مع أول ساعة بعد منتصف الليل!"
)

HERO_SUB = (
    "ليلة محللي الأعمال والمستشارين الماليين ومهندسي الوكلاء: اليوم "
    "المؤسسات تدفع ثمن قرارٍ وليس دردشة، وExcel صار ساحة اختيار النماذج "
    "لا ملفًا صامتًا، والترجمة الحيّة أصبحت منتجًا للسياحة والتعليم "
    "والتجارة عبر الحدود، ومختبر الذكاء في Azure يحتاج مركز أدوات واحدًا "
    "قبل أن تتضاعف الوكلاء. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق "
    "ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل أن يستيقظ فريقك."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI GPT-5.2 ChatGPT Arabic: عمل معرفي أقوى "
            "— أوضاع Instant وThinking وPro للعروض والجداول والمشاريع المتعددة الخطوات!"
        ),
        "lead": (
            "«العميل يريد عرضًا جاهزًا صباحًا — والنموذج السابق يتعثّر في "
            "الجداول». في 11 ديسمبر 2025، بدأت <strong>OpenAI</strong> "
            "إتاحة <strong>OpenAI GPT-5.2 ChatGPT Arabic</strong> في "
            "<strong>ChatGPT</strong> للخطط المدفوعة والواجهة البرمجية للمطوّرين: "
            "نموذج مُحسَّن للعمل المعرفي الاحترافي مع تحسينات في الذكاء العام، "
            "فهم السياق الطويل، استدعاء الأدوات الوكيلية، والرؤية. يظهر في "
            "أوضاع <strong>Instant</strong> و<strong>Thinking</strong> و"
            "<strong>Pro</strong>؛ على اختبار <strong>GDPval</strong> للمهام "
            "المكتبية حقّق وضع التفكير نحو 70.9٪ مقابل 38.8٪ لجيل "
            "<strong>GPT-5.1</strong> — فارق يُترجم لمستشارين ومحللين ومديري "
            "مشاريع. للوكالات العربية: بِع «تدريب GPT-5.2 على سير عمل القطاع» "
            "مع قوالب عروض وتقارير عربية قبل موجة الترقية الجماعية."
        ),
        "why": (
            "لماذا يهمّك: مستشارون يُسرّعون المسودات الأولى؛ فرق تسويق تُنتج "
            "عروضًا متسقة؛ مدربون يُقارنون أوضاع التفكير لعملاء المؤسسات."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2؛ Instant؛ Thinking؛ Pro؛ GDPval؛ سياق "
            "طويل؛ أدوات وكيلية؛ رؤية؛ 11 ديسمبر 2025؛ ChatGPT مدفوع وAPI؛ "
            "مناسب للاستشارات والمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: برنامج «أسبوع 5.2 للفرق المعرفية» — ورشة + 12 "
            "قالب عرض وتقرير + سياسة استخدام — خلال 5–8 أيام بـ1600–7200 "
            "دولار لفرق 8–30 شخصًا."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-5.2 ChatGPT Arabic؟",
        "money": [
            "<strong>تدريب ونشر GPT-5.2 على سير عمل العروض والتقارير:</strong> 5–8 أيام — 1600–7200 دولار/عميل.",
            "<strong>اشتراك شهري: مكتبة طلبات جاهزة ومراجعة جودة المخرجات:</strong> — 280–1250 دولار/فريق/شهر.",
            "<strong>ورشة «Thinking مقابل Instant في العمل اليومي»:</strong> — 55–220 دولار/مقعد.",
            "<strong>حزمة قوالب عربية لقطاعات (قانون، تعليم، عقارات):</strong> — 45–175 دولار.",
        ],
        "tags": ["OpenAI", "GPT-5.2", "ChatGPT", "GDPval", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Anthropic Claude Excel Agent Mode Arabic: خيار «جرّب Claude» داخل Excel "
            "— صيغ وتحليل وتكرار بأسلوب نموذج مختلف عن الوضع الافتراضي!"
        ),
        "lead": (
            "«نفس الجدول — وكل نموذج يُجيب بشكل مختلف عن الصيغ». في نوفمبر "
            "2025، أضافت <strong>Microsoft</strong> إلى <strong>وضع الوكيل</strong> "
            "في <strong>Excel</strong> خيارًا لاستخدام نماذج "
            "<strong>Anthropic</strong> عبر "
            "<strong>Anthropic Claude Excel Agent Mode Arabic</strong>: من قائمة "
            "الوضع اختر <strong>Try Claude</strong> لتُولّد الصيغ وتحلّل البيانات "
            "وتكتشف الأخطاء وتُكرّر الحلول داخل المصنف مباشرةً، بما يكمّل "
            "تكاملات <strong>Claude</strong> في <strong>Microsoft Foundry</strong> "
            "ووكيل <strong>Researcher</strong> في <strong>Copilot</strong>. "
            "يتطلّب ذلك موافقة المسؤول على نماذج <strong>Anthropic</strong> في "
            "المؤسسة؛ التجربة مبكرة على <strong>Windows</strong> مع دعم "
            "<strong>Mac</strong> لاحقًا. للمستقلين العرب في التمويل والتحليل: "
            "بِع «مكتب Claude Excel» — تدريب محللي البيانات على اختيار النموذج "
            "المناسب لكل مهمة."
        ),
        "why": (
            "لماذا يهمّك: محللو مالية يُقارنون مسارات الحل؛ مدربون Excel يُقدّمون "
            "تمييزًا حقيقيًا بين النماذج؛ مسؤولو تقنية يضبطون سياسات الوصول."
        ),
        "caps": (
            "القدرات الأساسية: Agent Mode؛ Excel؛ Try Claude؛ صيغ وتحليل؛ "
            "تكرار؛ Foundry؛ Copilot Researcher؛ نوفمبر 2025؛ معاينة Windows؛ "
            "مناسب للتمويل والتحليل."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «Claude مقابل النموذج الافتراضي في Excel» + "
            "5 تمارين قطاعية — خلال 3–5 أيام بـ1100–4800 دولار لقسم تحليل "
            "10–35 محللًا."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Excel Agent Mode Arabic؟",
        "money": [
            "<strong>تدريب وضبط Agent Mode مع Claude لفرق التحليل المالي:</strong> 3–5 أيام — 1100–4800 دولار/عميل.",
            "<strong>اشتراك شهري: بنك أسئلة عربية ومراجعة صيغ حساسة:</strong> — 240–1050 دولار/فريق/شهر.",
            "<strong>جلسة تنفيذية «متى أختار Claude في الجداول»:</strong> — 80–320 دولار/قسم.",
            "<strong>قوالب مصنفات جاهزة للميزانيات والتقارير الدورية:</strong> — 50–195 دولار.",
        ],
        "tags": ["Anthropic", "Claude", "Excel", "Agent Mode", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Search Live Translation Arabic: ترجمة حيّة تحفظ النبرة "
            "— Gemini الصوتي في Search Live وتطبيق Translate لأكثر من 70 لغة!"
        ),
        "lead": (
            "«المترجم الآلي يقتل روح الكلمة — والعميل يشعر بالبرود». في "
            "ديسمبر 2025، وسّعت <strong>Google</strong> "
            "<strong>Google Search Live Translation Arabic</strong> عبر "
            "تحديث <strong>Gemini 2.5 Flash Native Audio</strong> لمحادثات "
            "صوتية طبيعية أدقّ وأسرع استجابةً للتعليمات، متاحًا في "
            "<strong>AI Studio</strong> و<strong>Vertex AI</strong> و"
            "<strong>Gemini Live</strong> وللمرة الأولى في "
            "<strong>Search Live</strong>. نسخة تجريبية للترجمة الفورية في "
            "تطبيق <strong>Google Translate</strong> تدعم أكثر من 70 لغة عبر "
            "سماعات الرأس مع محاولة <strong>الحفاظ على نبرة الإيقاع</strong> "
            "للمتحدث الأصلي — مفيد للسياحة والمؤتمرات والتجارة عبر الحدود. "
            "للمبدعين العرب: بِع «مرافق ترجمة حيّة» للفعاليات والجولات "
            "السياحية مع تدريب سريع على بروتوكولات الخصوصية."
        ),
        "why": (
            "لماذا يهمّك: وكالات سياحة ومؤتمرات تُقدّم تجربة فاخرة؛ مدربو "
            "لغات يُكملون التطبيق لا يُنافسونه؛ تجار إلكتروني يُجرون مكالمات "
            "عالمية بثقة."
        ),
        "caps": (
            "القدرات الأساسية: Native Audio؛ Gemini 2.5 Flash؛ Search Live؛ "
            "Translate؛ 70+ لغة؛ سماعات؛ نبرة؛ ديسمبر 2025؛ Vertex؛ مناسب "
            "للسياحة والفعاليات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «حدث ثنائي اللغة» — إعداد أجهزة + مشرف "
            "ترجمة حية + تقرير ما بعد الفعالية — خلال 2–4 أيام بـ900–4200 "
            "دولار لمؤتمر أو رحلة جماعية."
        ),
        "money_title": "💡 كيف تربح من Google Search Live Translation Arabic؟",
        "money": [
            "<strong>خدمة ترجمة حية للفعاليات والجولات السياحية:</strong> 2–4 أيام — 900–4200 دولار/حدث.",
            "<strong>اشتراك موسمي لشركات السياحة: دعم فني وتدريب موظفين:</strong> — 350–1500 دولار/موسم.",
            "<strong>ورشة «محادثة عالمية دون مترجم بشري دائم» للتجار:</strong> — 50–210 دولار/مقعد.",
            "<strong>دليل عربي لبروتوكول خصوصية الترجمة الصوتية:</strong> — 40–165 دولار.",
        ],
        "tags": ["Google", "Gemini", "Search Live", "Translate", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Microsoft Foundry Tools Hub Arabic: مركز أدوات MCP موحّد "
            "— اكتشاف وربط أكثر من 1400 نظام أعمال لوكلاء المؤسسة!"
        ),
        "lead": (
            "«كل وكيل يحتاج عشرين تكاملًا — والفريق يغرق في المفاتيح». في "
            "إطار <strong>Ignite 2025</strong>، قدّمت <strong>Microsoft</strong> "
            "<strong>Microsoft Foundry Tools Hub Arabic</strong> ضمن "
            "<strong>Microsoft Foundry</strong>: مركزًا لاكتشاف وربط وإدارة "
            "أدوات <strong>MCP</strong> العامة والخاصة بأمان، لتبسيط التكامل "
            "مع أكثر من <strong>1400</strong> نظام أعمال وتمكين الوكلاء من "
            "أتمتة وسير عمل فوري عبر المنصات المؤسسية. يعمل مع ترقية "
            "<strong>Foundry Agent Service</strong> لبناء وكلاء مرتبطين "
            "بالمخزون — جنبًا إلى جنب مع معاينة <strong>Foundry MCP "
            "Server</strong> السحابية على <code>mcp.ai.azure.com</code> التي "
            "تُدير النماذج والتقييمات محادثيًا. للمستشارين العرب: بِع «خريطة "
            "أدوات وكيل 30 يومًا» قبل أن تشتري المؤسسة عشرات الاتصالات "
            "المكررة."
        ),
        "why": (
            "لماذا يهمّك: مهندسو منصات يُسرّعون التكامل؛ مسؤولو أمان يُراجعون "
            "قنوات MCP؛ قادة تحول رقمي يُبررون توسعة الوكلاء."
        ),
        "caps": (
            "القدرات الأساسية: Foundry Tools؛ MCP؛ 1400+ أنظمة؛ Agent "
            "Service؛ OAuth Entra؛ Ignite 2025؛ معاينة؛ مناسب للمؤسسات "
            "والاستشارات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «مركز أدوات Foundry» — جرد أنظمة + ربط "
            "MCP + سياسة وصول — خلال 10–14 يومًا بـ2800–12000 دولار لمؤسسة "
            "متوسطة."
        ),
        "money_title": "💡 كيف تربح من Microsoft Foundry Tools Hub Arabic؟",
        "money": [
            "<strong>تنفيذ مركز أدوات Foundry مع خريطة تكامل وكلاء:</strong> 10–14 يومًا — 2800–12000 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة اتصالات MCP وتنبيهات انتهاء الصلاحية:</strong> — 420–1850 دولار/مؤسسة/شهر.",
            "<strong>ورشة «اقرأ كتالوج Foundry Tools» لمديري التحول:</strong> — 75–300 دولار/مقعد.",
            "<strong>قوالب عربية لتقييم مخاطر ربط كل أداة MCP:</strong> — 55–215 دولار.",
        ],
        "tags": ["Microsoft", "Foundry", "MCP", "Agents", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 23 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 23 ديسمبر 2026</span>
        <span>🌃 12 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 23 ديسمبر 2026 — 12 صباحًا (UTC)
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