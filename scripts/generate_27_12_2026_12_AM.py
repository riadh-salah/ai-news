#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 382-27-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 382
FILE_STEM = f"{EDITION_NUM}-27-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Agentic AI Foundation AAIF Arabic · Amazon Bedrock AgentCore Policy Arabic · "
    "Microsoft Copilot MCP Declarative Arabic · Block goose Open Source Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Agentic AI Foundation AAIF Arabic حيث يجتمع MCP وAGENTS.md وgoose تحت مظلّة "
    "Linux Foundation بجمع من OpenAI وAnthropic وBlock ودعم Google وMicrosoft وAWS، "
    "إلى Amazon Bedrock AgentCore Policy Arabic الذي يحوّل القواعد باللغة الطبيعية "
    "إلى Cedar ويعترض كل استدعاء أداة في البوابة، ومن Microsoft Copilot MCP "
    "Declarative Arabic الذي يجعل وكلاء M365 يتصلون بأي خادم MCP من Agents Toolkit "
    "في دقائق، إلى Block goose Open Source Arabic بإصدار 1.18 ومهارات وACP "
    "لتطبيقاتك — أربع قصص ليلية في 27 ديسمبر 2026 لمن يريد معايير عالمية "
    "ودخلًا يُضيء أول ساعات العام الجديد!"
)

HERO_SUB = (
    "ليلة مهندسي المنصّات وفرق الامتثال والمطوّرين: الوكلاء لم تعد شجرة منصات "
    "متنافرة — أصبحت ثلاثة معايير تحت حوكمة محايدة، والإنتاج يحتاج سياسات "
    "تُفرض على الأدوات لا على الأمل، وCopilot أصبح جسر MCP للمؤسسة، وgoose "
    "واجهتك المحلية لبناء وكلاء تجاريين. أربع أخبار عالمية بأسلوب عربي جذّاب، "
    "مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Agentic AI Foundation AAIF Arabic: Linux Foundation تحتضن MCP "
            "وAGENTS.md وgoose — حوكمة محايدة لعصر الوكلاء!"
        ),
        "lead": (
            "«كل شركة تبني بروتوكولًا خاصًا — والعميل عالق بين ثلاث منصات لا "
            "تتكلّم». في 9 ديسمبر 2025، أعلنت <strong>Linux Foundation</strong> عن "
            "تأسيس <strong>Agentic AI Foundation (AAIF)</strong> مع مساهمات مؤسّسة "
            "من <strong>Anthropic</strong> ببروتوكول <strong>Model Context Protocol "
            "(MCP)</strong>، ومن <strong>OpenAI</strong> بمعيار "
            "<strong>AGENTS.md</strong>، ومن <strong>Block</strong> بإطار "
            "<strong>goose</strong>، بمشاركة مؤسِّسة من الثلاثة مع دعم "
            "<strong>Google</strong> و<strong>Microsoft</strong> و<strong>AWS</strong> "
            "و<strong>Cloudflare</strong> و<strong>Bloomberg</strong>. أكثر من "
            "10,000 خادم MCP منشور، و<strong>AGENTS.md</strong> تبنّته عشرات "
            "الآلاف من المشاريع مفتوحة المصدر، و<strong>goose</strong> أصبح مرجعًا "
            "عمليًا للتكامل عبر MCP. للفرق العربية التي تبيع حلول وكلاء: المعيار "
            "لم يعد «اختيارنا» — أصبح سوقًا واحدًا يُبنى عليه الاستشارات والتكامل."
        ),
        "why": (
            "لماذا يهمّك: يقلّل خطر الانحباس لمنصة واحدة؛ يوحّد مسار MCP "
            "وAGENTS.md في مشاريع العملاء؛ يفتح تدريبًا وحوكمة AAIF كخدمة؛ "
            "يُسهّل مقارنة عروض المناقصات الحكومية؛ يُكمّل مهارات Anthropic دون "
            "استبدالها."
        ),
        "caps": (
            "القدرات الأساسية: AAIF؛ Linux Foundation؛ MCP مفتوح؛ AGENTS.md؛ "
            "goose؛ حوكمة محايدة؛ 9 ديسمبر 2025؛ 10,000+ خادم MCP؛ شركاء عالميون؛ "
            "معايير وكلاء؛ للمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «خارطة AAIF لشركتك» — تقييم نضج MCP وAGENTS.md "
            "وفجوات الحوكمة — خلال 5–8 أيام بـ1100–4400 دولار لمجموعة أو بنك "
            "تقني."
        ),
        "money_title": "💡 كيف تربح من Agentic AI Foundation AAIF Arabic؟",
        "money": [
            "<strong>تدقيق جاهزية AAIF (MCP + AGENTS.md):</strong> 5–8 أيام — 1100–4400 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة تغيّرات المعايير:</strong> — 220–880 دولار/شهر.",
            "<strong>قوالب AGENTS.md لقطاعات (تجزئة، بنك، حكومة):</strong> — 50–200 دولار.",
            "<strong>تدريب CTO على حوكمة الوكلاء المفتوحة:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["AAIF", "MCP", "AGENTS.md", "Linux Foundation", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Amazon Bedrock AgentCore Policy Arabic: قواعد باللغة الطبيعية "
            "تتحوّل إلى Cedar — اعتراض كل أداة في البوابة قبل الضرر!"
        ),
        "lead": (
            "«الوكيل حذف سجلاً في قاعدة الإنتاج — ولا أحد يعرف أي أداة سمح له». "
            "في 2 ديسمبر 2025، في <strong>AWS re:Invent</strong>، أعلنت "
            "<strong>Amazon</strong> عن <strong>Policy in Amazon Bedrock AgentCore</strong> "
            "(معاينة) و<strong>AgentCore Evaluations</strong> (معاينة): السياسات "
            "تُكتب بلغة طبيعية ثم تُترجم إلى لغة <strong>Cedar</strong> المفتوحة، "
            "وتُطبَّق عبر <strong>AgentCore Gateway</strong> على كل استدعاء أداة — "
            "API أو Lambda أو خادم MCP أو Salesforce وSlack — بملّي ثوانٍ دون "
            "إبطاء المسار. <strong>Evaluations</strong> يوفّر 13 مقيّمًا مدمجًا "
            "(دقّة، أمان، اختيار أدوات…) مع لوحة <strong>CloudWatch</strong> "
            "وتنبيهات عند انخفاض الجودة. ذاكرة <strong>Episodic</strong> أصبحت "
            "متاحة، و<strong>Runtime</strong> يدعم بثًا ثنائي الاتجاه للصوت. "
            "للبنوك والاتصالات العربية على AWS: هذه طبقة الامتثال التي كانت تنقص "
            "الوكلاء في الإنتاج."
        ),
        "why": (
            "لماذا يهمّك: يفصل السياسة عن منطق الوكيل؛ يُتيح وضع «سجل فقط» قبل "
            "الحظر؛ يُسرّع نشر الوكلاء المالية؛ يُكامل MCP ضمن الحدود؛ فرصة "
            "استشارات سياسات Cedar للقطاع المنظّم."
        ),
        "caps": (
            "القدرات الأساسية: AgentCore Policy؛ Cedar؛ Gateway؛ Evaluations؛ "
            "13 مقيّمًا؛ CloudWatch؛ Episodic Memory؛ بث صوتي؛ 2 ديسمبر 2025؛ "
            "re:Invent؛ تسعير حسب الاستهلاك؛ AWS."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «بوابة وكيل آمنة» — سياسات + 5 سيناريوهات "
            "اختبار + لوحة تنبيهات — خلال 10–15 يومًا بـ1800–7200 دولار لشركة "
            "خدمات أو تمويل على AWS."
        ),
        "money_title": "💡 كيف تربح من Amazon Bedrock AgentCore Policy Arabic؟",
        "money": [
            "<strong>تهيئة Policy + Gateway لوكيل إنتاج:</strong> 10–15 يومًا — 1800–7200 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة سياسات وتقارير Evaluations:</strong> — 400–1600 دولار/شهر.",
            "<strong>مكتبة 20 قاعدة Cedar لقطاعات محلية:</strong> — 65–260 دولار.",
            "<strong>ورشة «وكيل مُلتزم في 90 دقيقة»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["AWS", "AgentCore", "Policy", "Cedar", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Microsoft Copilot MCP Declarative Arabic: دعم MCP رسمي لوكلاء "
            "M365 — Agents Toolkit يولّد المانيفست من رابط الخادم!"
        ),
        "lead": (
            "«نريد Copilot يقرأ ERP دون إعادة بناء 40 أداة REST». في 15 ديسمبر "
            "2025، أعلنت <strong>Microsoft</strong> توفرًا عامًا (<strong>GA</strong>) "
            "لدعم <strong>Model Context Protocol (MCP)</strong> في "
            "<strong>Declarative Agents</strong> لـ <strong>Microsoft 365 Copilot</strong>. "
            "المطوّر يفتح <strong>Microsoft 365 Agents Toolkit</strong> في "
            "<strong>VS Code</strong>، ينشئ وكيلًا تصريحيًا، يضيف إجراء «Start with "
            "an MCP server»، يُدخل عنوان الخادم، يختار الأدوات، يضبط "
            "<strong>SSO</strong> أو <strong>OAuth 2.0</strong>، فيُحدَّث "
            "<strong>declarativeAgent.json</strong> و<strong>ai-plugin.json</strong> "
            "تلقائيًا. الشركاء مثل <strong>monday.com</strong> و<strong>Canva</strong> "
            "و<strong>Sitecore</strong> من أوائل الوكلاء المعتمدين. للنشر: متجر "
            "Copilot عبر <strong>Partner Center</strong> أو نشر مؤسسي من مسؤول IT. "
            "لوكالات التكامل العربية: بِع وكيل MCP جاهز لقطاع (عقارات، قطاع صحي، "
            "لوجستيات) خلال أسبوعين بدل أشهر."
        ),
        "why": (
            "لماذا يهمّك: يختصر مسار الربط مع Copilot؛ يُبقي الحوكمة داخل M365؛ "
            "يتوافق مع AAIF وMCP؛ يفتح قناة متجر وكلاء مدفوعة؛ يكمّل Sales Agent "
            "بأدوات مخصّصة للعميل."
        ),
        "caps": (
            "القدرات الأساسية: Declarative Agents؛ MCP GA؛ Agents Toolkit؛ VS Code؛ "
            "OAuth/SSO؛ Adaptive Cards؛ Partner Center؛ 15 ديسمبر 2025؛ M365؛ "
            "مانيفست تلقائي؛ نشر مؤسسي."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل Copilot + MCP» — خادم أدوات + مانيفست + "
            "اختبار side-load — خلال 8–14 يومًا بـ1600–6400 دولار لشركة 200–2000 "
            "موظفًا."
        ),
        "money_title": "💡 كيف تربح من Microsoft Copilot MCP Declarative Arabic؟",
        "money": [
            "<strong>بناء وكيل تصريحي MCP لنظام العميل:</strong> 8–14 يومًا — 1600–6400 دولار/عميل.",
            "<strong>اشتراك شهري: صيانة أدوات ومصادقة:</strong> — 300–1200 دولار/شهر.",
            "<strong>قوالب وكيل لـ 6 قطاعات عربية:</strong> — 55–220 دولار.",
            "<strong>تدريب مسؤولي IT على نشر الوكلاء:</strong> — 45–180 دولار/مقعد.",
        ],
        "tags": ["Microsoft", "Copilot", "MCP", "Declarative", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Block goose Open Source Arabic: وكيل محليّ أولًا تحت AAIF — "
            "إصدار 1.18 وACP ومهارات لسطح مكتبك وتطبيقك!"
        ),
        "lead": (
            "«نريد وكيلًا يعمل على الحاسوب دون إرسال كل ملف إلى سحابة أجنبية». "
            "مع تأسيس <strong>AAIF</strong> في ديسمبر 2025 انتقل <strong>goose</strong> "
            "من <strong>Block</strong> إلى حوكمة مجتمعية تحت <strong>Linux "
            "Foundation</strong>، مع أكثر من 58,000 نجمة على "
            "<strong>GitHub</strong> وترخيص <strong>Apache 2.0</strong>. "
            "<strong>Block goose Open Source Arabic</strong> يجمع نماذج لغة وأدوات "
            "و<strong>MCP</strong> في وكيل عام: تطبيق سطح مكتب لـ macOS وLinux "
            "وWindows، أو <strong>CLI</strong>، أو بناء تطبيقك عبر "
            "<strong>Agent Client Protocol (ACP)</strong> بأمر <code>goose acp</code>. "
            "في 19 ديسمبر 2025، إصدار <strong>v1.18.0</strong> أضاف أوامر شرطة "
            "(<code>/compact</code>، <code>/clear</code>)، واكتشاف مهارات في "
            "<code>.agents/skills</code>، ودعم بث <strong>OpenRouter</strong>. "
            "للمطورين العرب: بِع «وكيل محلي للقطاع» — بيانات داخل الدولة وأدوات "
            "MCP للجهات الحكومية والبنوك."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل مخاوف الخصوصية؛ يدعم نماذج محلية دون Ollama؛ "
            "يتوافق مع AAIF؛ يفتح منتجات ACP مخصّصة؛ يكمّل Cursor وVS Code بوكيل "
            "قابل للتضمين."
        ),
        "caps": (
            "القدرات الأساسية: goose؛ AAIF؛ local-first؛ MCP؛ ACP؛ Desktop؛ CLI؛ "
            "v1.18.0؛ 19 ديسمبر 2025؛ Skills discovery؛ OpenRouter؛ 85+ مزوّد؛ "
            "Apache 2.0."
        ),
        "creators": (
            "للمبدعين العرب: منتج «تطبيق وكيل goose ACP» لواجهة عميل خاصة — "
            "تكامل MCP + هوية مؤسسة — خلال 12–18 يومًا بـ2200–8800 دولار لشركة "
            "برمجيات أو جهة حكومية."
        ),
        "money_title": "💡 كيف تربح من Block goose Open Source Arabic؟",
        "money": [
            "<strong>تطبيق ACP مبني على goose لعميل مؤسسي:</strong> 12–18 يومًا — 2200–8800 دولار/عميل.",
            "<strong>اشتراك شهري: تحديث مهارات ونماذج محلية:</strong> — 350–1400 دولار/شهر.",
            "<strong>حزمة تثبيت سطح مكتب + 10 مهارات قطاعية:</strong> — 60–240 دولار.",
            "<strong>تدريب فرق التطوير على goose وMCP:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Block", "goose", "AAIF", "ACP", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 27 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 27 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 27 ديسمبر 2026 — 12 منتصف الليل (UTC)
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