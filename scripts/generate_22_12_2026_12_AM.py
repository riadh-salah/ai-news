#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 367-22-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 367
FILE_STEM = f"{EDITION_NUM}-22-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI GPT-5.2-Codex Arabic · Anthropic Skills Open Standard Arabic · "
    "Google Gemini 3 Flash Arabic · Google Disco GenTabs Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI GPT-5.2-Codex Arabic الذي يُضغط سياق الترمينال الطويل ويُعيد "
    "كتابة المستودعات على ويندوز بثقة وكيل برمجة حقيقي، إلى Anthropic Skills "
    "Open Standard Arabic الذي يجعل سير العمل القابل للتكرار يُنقل بين Claude "
    "وأي منصة ذكاء مثل بروتوكول MCP، ومن Google Gemini 3 Flash Arabic الذي "
    "يُجسّد ذكاءً حدوديًا بسرعة تكلفة أقل في التطبيق ووضع البحث ومنصة "
    "Antigravity، إلى Google Disco GenTabs Arabic الذي يحوّل عشرات التبويبات "
    "إلى تطبيق ويب مخصّص يُنجز رحلتك أو مشروعك دفعة واحدة — أربع قصص ليلية "
    "في 22 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع أول ساعة بعد منتصف "
    "الليل!"
)

HERO_SUB = (
    "ليلة المطوّرين والوكالات والمستقلين الطموحين: اليوم البرمجة بالوكلاء "
    "تتطلب ضغط سياق وعمليات أمان لا تُهمَل، والمهارات تصبح أصلاً رقميًا "
    "قابلاً للبيع لا مجرّد إعدادات مخفية، ونماذج Flash تُغيّر حساب تكلفة "
    "الاستدلال في كل منتج، والمتصفّح نفسه يتحول إلى مصنع واجهات. أربع أخبار "
    "عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني "
    "إلى عرض خدمة قبل أن يستيقظ فريقك."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI GPT-5.2-Codex Arabic: ضغط سياق طويل وترحيلات ضخمة "
            "— وكيل برمجة أقوى على ويندوز مع مسار أمن سيبراني مدعوم!"
        ),
        "lead": (
            "«المستودع كبير والجلسة تموت قبل أن ينتهي الـrefactor». في "
            "18 ديسمبر 2025، أعلنت <strong>OpenAI</strong> عن "
            "<strong>OpenAI GPT-5.2-Codex Arabic</strong>: إصدار من "
            "<strong>GPT-5.2</strong> مُحسَّن لعمل <strong>Codex</strong> "
            "الوكيلي، مع <strong>ضغط سياق</strong> يُبقي المهام طويلة المدى "
            "حية، وأداء أوضح على <strong>تغييرات شيفرة ضخمة</strong> مثل "
            "الترحيلات وإعادة الهيكلة، وتحسينات ملحوظة في بيئات "
            "<strong>Windows</strong> حيث كانت نقاط ألم حقيقية للفرق المختلطة. "
            "النموذج متاح عبر أسطح <strong>Codex</strong> لمشتركي "
            "<strong>ChatGPT</strong> المدفوعين، مع خطة إضافته للواجهة البرمجية "
            "بعد مزيد من تحسينات الأمان. <strong>OpenAI</strong> تُجري أيضًا "
            "برنامجًا تجريبيًا مدعوًا فقط يمنح محترفي الأمن السيبراني نماذج "
            "أكثر تساهلاً لأعمال دفاعية — درس مهم للوكالات العربية: بِع "
            "«حوكمة وكيل Codex» قبل أن يطلب العميل تشغيل refactor ليلي دون "
            "مراجعة بشرية."
        ),
        "why": (
            "لماذا يهمّك: فرق هندسة تُنجز ترحيلات أسرع؛ مستشارون يُقيمون "
            "مخاطر الوكلاء على كود إنتاج؛ شركات أمن تتابع برنامج الدفاع "
            "التجريبي."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2-Codex؛ ضغط سياق؛ ترحيلات؛ Windows؛ "
            "Codex؛ أمن سيبراني تجريبي؛ ديسمبر 2025؛ مدفوع ChatGPT؛ مناسب "
            "للوكالات والمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «أسبوع Codex 5.2» — تدقيق مستودع + خطة "
            "refactor وكيلي + سياسة مراجعة — خلال 6–10 أيام بـ2200–9800 "
            "دولار لشركة 25–60 مطوّرًا."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-5.2-Codex Arabic؟",
        "money": [
            "<strong>تشغيل Codex 5.2 على مشروع ترحيل أو refactor مع حوكمة:</strong> 6–10 أيام — 2200–9800 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة جلسات الوكيل وسجلات الضغط:</strong> — 380–1650 دولار/فريق/شهر.",
            "<strong>ورشة «وكيل برمجة دون كسر الإنتاج» للمهندسين:</strong> — 65–260 دولار/مقعد.",
            "<strong>قوالب عربية لسياسة موافقة بشرية على تغييرات الوكيل:</strong> — 55–210 دولار.",
        ],
        "tags": ["OpenAI", "GPT-5.2-Codex", "Codex", "برمجة", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Anthropic Skills Open Standard Arabic: مهارات قابلة للنقل "
            "— دليل Notion وCanva وFigma وإدارة مركزية للمؤسسات!"
        ),
        "lead": (
            "«كل مرة نُعيد تعليم النموذج نفس الخطوات من الصفر». في "
            "18 ديسمبر 2025، جعلت <strong>Anthropic</strong> "
            "<strong>Skills</strong> — طريقة لتعليم <strong>Claude</strong> "
            "سير عمل متكرر — معيارًا مفتوحًا عبر "
            "<strong>Anthropic Skills Open Standard Arabic</strong>، على غرار "
            "فكرة قابلية النقل في <strong>MCP</strong>: المهارة نفسها يفترض "
            "أن تعمل في <strong>Claude</strong> ومنصات ذكاء أخرى. أُطلق "
            "دليل مهارات جاهزة من شركاء مثل <strong>Notion</strong> و"
            "<strong>Canva</strong> و<strong>Figma</strong> و"
            "<strong>Atlassian</strong>، مع إمكانية توزيع المهارات من لوحة "
            "الإدارة وطرق أسهل لإنشاء المهارات وتعديلها حسب الخطة. للوكالات "
            "العربية: هذا ليس خبرًا تقنيًا فقط بل <strong>منتج قابل "
            "للبيع</strong> — حِزم مهارات لقطاعات (قانون، عقارات، تجارة "
            "إلكترونية) تُباع شهريًا مع صيانة."
        ),
        "why": (
            "لماذا يهمّك: مديرو تقنية يُوحّدون سير العمل عبر الفرق؛ مستشارون "
            "يُحوّلون إجراءات الشركة إلى مهارات؛ منصات محلية تستعد لدعم "
            "المعيار."
        ),
        "caps": (
            "القدرات الأساسية: Skills؛ معيار مفتوح؛ MCP-like؛ دليل شركاء؛ "
            "إدارة مؤسسات؛ Notion؛ Canva؛ Figma؛ 18 ديسمبر 2025؛ مناسب "
            "للوكالات والمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «حزمة مهارات قطاعية» — 8–15 مهارة "
            "موثّقة + تدريب + تحديث ربع سنوي — خلال 12–18 يومًا بـ3500–14000 "
            "دولار لمؤسسة متوسطة."
        ),
        "money_title": "💡 كيف تربح من Anthropic Skills Open Standard Arabic؟",
        "money": [
            "<strong>بناء حزمة مهارات مؤسسية مفتوحة المعيار مع تدريب:</strong> 12–18 يومًا — 3500–14000 دولار/عميل.",
            "<strong>اشتراك ربع سنوي: تحديث مهارات ومراجعة توافق المنصات:</strong> — 600–2700 دولار/مؤسسة.",
            "<strong>ورشة «من إجراء PDF إلى مهارة قابلة للبيع» للعمليات:</strong> — 70–280 دولار/مقعد.",
            "<strong>سوق صغير لمهارات عربية جاهزة (قانون، عقارات، تجارة):</strong> — 45–180 دولار/حزمة.",
        ],
        "tags": ["Anthropic", "Skills", "Claude", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Gemini 3 Flash Arabic: ذكاء حدودي بسرعة وتكلفة أقل "
            "— افتراضي في التطبيق والبحث وAntigravity وتحليل فيديو عميق!"
        ),
        "lead": (
            "«نحتاج Pro لكل مهمة — والميزانية لا تتحمّل». في "
            "17 ديسمبر 2025، أطلقت <strong>Google</strong> "
            "<strong>Google Gemini 3 Flash Arabic</strong> كنموذج حدودي "
            "مُصمَّم للسرعة وتكلفة الرموز الأقلّ مع استدلال محسَّن؛ يتفوّق في "
            "البرمجة على معايير مثل <strong>SWE-bench Verified</strong> مقارنة "
            "بجيل <strong>Gemini 2.5</strong> وليس أبطأ من <strong>Gemini 3 "
            "Pro</strong> في سيناريوهات التطوير المتكرر. أصبح الافتراضي في "
            "تطبيق <strong>Gemini</strong> و<strong>AI Mode</strong> في البحث "
            "وللمطوّرين عبر الواجهة البرمجية و<strong>Antigravity</strong> "
            "و<strong>Vertex AI</strong>. يتفوّق في تحليل فيديو معقد واستخراج "
            "بيانات وأسئلة بصرية — مثالي لمساعدين داخل الألعاب وتجارب "
            "<strong>A/B</strong> السريعة. للمستقلين العرب: بِع «ترحيل تدفقات "
            "من Pro إلى Flash» مع تقرير توفير شهري يُبرهن الجودة."
        ),
        "why": (
            "لماذا يهمّك: مطوّرو منتجات يخفضون الفاتورة دون إبطاء التكرار؛ "
            "فرق فيديو وتحليلات تبني مساعدين بصريين؛ مديرو ميزانية يحصلون "
            "على خيار افتراضي أرخص."
        ),
        "caps": (
            "القدرات الأساسية: Gemini 3 Flash؛ سرعة؛ تكلفة أقل؛ SWE-bench؛ "
            "فيديو؛ API؛ Antigravity؛ Vertex؛ 17 ديسمبر 2025؛ مناسب للتطوير "
            "والمنتجات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «Flash أسبوعان» — خريطة تدفقات + "
            "معايرة + لوحة توفير — خلال 8–12 يومًا بـ1800–8200 دولار لشركة "
            "ناشئة تقنية."
        ),
        "money_title": "💡 كيف تربح من Google Gemini 3 Flash Arabic؟",
        "money": [
            "<strong>ترحيل تطبيقات من Pro إلى Flash مع تقرير جودة وتكلفة:</strong> 8–12 يومًا — 1800–8200 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة استخدام API وضبط النموذج الافتراضي:</strong> — 320–1450 دولار/فريق/شهر.",
            "<strong>ورشة «مساعد فيديو سريع دون ميزانية Pro» للمنتجات:</strong> — 60–240 دولار/مقعد.",
            "<strong>دليل عربي لمقارنة Flash وPro في Antigravity:</strong> — 48–185 دولار.",
        ],
        "tags": ["Google", "Gemini", "Flash", "Antigravity", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google Disco GenTabs Arabic: من فوضى التبويبات إلى تطبيق مخصّص "
            "— تجربة Google Labs تُولّد واجهات تفاعلية من محادثتك وتاريخك!"
        ),
        "lead": (
            "«عشرون تبويبًا لرحلة واحدة — ولا أحد يتذكّر أين حجزنا الفندق». "
            "في ديسمبر 2025، عرضت <strong>Google Labs</strong> تجربة "
            "<strong>Google Disco GenTabs Arabic</strong> ضمن متصفّح "
            "<strong>Disco</strong>: ميزة <strong>GenTabs</strong> تُركّب "
            "التبويبات المفتوحة وتاريخ الدردشة لتبني <strong>تطبيق ويب "
            "تفاعلي مخصّص</strong> — من تخطيط رحلة إلى بحث أكاديمي — بدل "
            "التنقل العشوائي بين الصفحات. يتماشى مع مشروع <strong>A2UI</strong> "
            "المفتوح المصدر حيث يُكوّن النموذج واجهات من كتالوج عناصر حسب "
            "مهمة المحادثة (مثلاً نموذج حجز مطعم بحقول العدد والتاريخ والحساسية "
            "الغذائية). للمبدعين العرب: فرصة «استوديو تخطيط رحلات/مشاريع» — "
            "تُدرب العملاء على سير Disco ثم تُبيع قوالب GenTabs لقطاع السياحة "
            "والتعليم."
        ),
        "why": (
            "لماذا يهمّك: وكالات سفر وتعليم تقدّم تجربة تبويب ذكية؛ منشئو "
            "محتوى يُبسّطون أبحاثهم؛ مستشارون إنتاجية يبيعون ورش «تصفير "
            "التبويبات»."
        ),
        "caps": (
            "القدرات الأساسية: Disco؛ GenTabs؛ A2UI؛ Google Labs؛ واجهات "
            "مولّدة؛ تخطيط رحلات؛ ديسمبر 2025؛ تجريبي؛ مناسب للسياحة "
            "والتعليم والإنتاجية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «رحلة أو مشروع في GenTab واحد» — ورشة "
            "يومان + قوالب قطاعية — خلال 5–8 أيام بـ1200–5400 دولار لوكالة "
            "سياحة أو تدريب."
        ),
        "money_title": "💡 كيف تربح من Google Disco GenTabs Arabic؟",
        "money": [
            "<strong>ورشة وتطبيق GenTabs لقطاع السياحة أو التعليم:</strong> 5–8 أيام — 1200–5400 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث قوالب تبويب ومرافقة تجربة Labs:</strong> — 250–1100 دولار/مؤسسة/شهر.",
            "<strong>جلسة «تنظيف تبويبات الفريق» للشركات الصغيرة:</strong> — 90–350 دولار/جلسة.",
            "<strong>دليل عربي لربط GenTabs مع A2UI في عروض العملاء:</strong> — 42–165 دولار.",
        ],
        "tags": ["Google", "Disco", "GenTabs", "A2UI", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 22 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 22 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 22 ديسمبر 2026 — 12 صباحًا (UTC)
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