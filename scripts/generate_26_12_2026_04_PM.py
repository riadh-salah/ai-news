#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 381-26-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 381
FILE_STEM = f"{EDITION_NUM}-26-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI Voice Agents Audio Mini Arabic · Anthropic Agent Skills Enterprise Arabic · "
    "Enterpret MCP Server Arabic · Daloopa MCP ChatGPT Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من OpenAI Voice Agents Audio Mini Arabic حيث تتحدّث الوكلاء بالصوت مع أدوات "
    "أدقّ في الضوضاء وأقل هلوسة في الصمت، إلى Anthropic Agent Skills Enterprise "
    "Arabic الذي يحوّل Atlassian وFigma وStripe إلى حِزم مهارات يُديرها المدير "
    "مركزيًا، ومن Enterpret MCP Server Arabic الذي يُجيب عن صوت العملاء من داخل "
    "Claude وCursor دون تصدير CSV أبدًا، إلى Daloopa MCP ChatGPT Arabic الذي يُدخّل "
    "بيانات مالية موثّقة بالمصادر إلى محادثة ChatGPT — أربع قصص مسائية في 26 "
    "ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء غروب آخر ليلة عطلة!"
)

HERO_SUB = (
    "مساء روّاد الوكالات الصوتية وفرق المنتج والمالية: الصوت أصبح وكيلًا يُنفّذ "
    "أدوات، والمهارات أصبحت معيارًا مؤسسيًا قابلاً للبيع، وملاحظات العملاء أصبحت "
    "استعلام MCP، والأرقام أصبحت حوارًا لا جدولًا منسوخًا. أربع أخبار عالمية "
    "بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "OpenAI Voice Agents Audio Mini Arabic: وكيل يتحدّث ويُنفّذ — "
            "لقطات صوت جديدة بأدوات أدقّ وصوت مخصّص للإنتاج!"
        ),
        "lead": (
            "«العميل يتصل والوكيل يفهم نصف الجملة ثم يختلق رقمًا لم يُذكر». في "
            "22 ديسمبر 2025، نشرت <strong>OpenAI</strong> تحديثات لمسار "
            "<strong>OpenAI Voice Agents Audio Mini Arabic</strong> عبر أربع لقطات "
            "صوت جديدة بتاريخ 15 ديسمبر: <strong>gpt-4o-mini-transcribe</strong> "
            "للنسخ، و<strong>gpt-4o-mini-tts</strong> للقراءة، و"
            "<strong>gpt-realtime-mini</strong> للمحادثة الصوتية الفورية عبر "
            "<strong>Realtime API</strong>، و<strong>gpt-audio-mini</strong> للتفاعل "
            "الصوتي عبر <strong>Chat Completions</strong>. التحسينات تشمل انخفاضًا "
            "في أخطاء الكلمات في الصوت الواقعي والمشوّش، وتقليلًا يُقدّر بنحو 90٪ "
            "في الهلوسة أثناء الصمت أو الضوضاء الخلفية، وقفزة في دقة اتباع "
            "التعليمات واستدعاء الأدوات على نموذج realtime-mini — مع بقاء الأسعار "
            "كما هي. وتوسّعت أيضًا إمكانات <strong>Custom Voices</strong> لعلامات "
            "تجارية أكثر طبيعية. للفرق العربية: ابدأ بمركز اتصال مختبر ثم انشر "
            "وكيل دعم صوتي ثنائي اللغة خلال أسبوعين."
        ),
        "why": (
            "لماذا يهمّك: يُحسّن موثوقية وكلاء الصوت في الإنتاج؛ يقلّل تكلفة "
            "المهام التي لا تحتاج أقوى نموذج؛ يدعم GPT-Live وRealtime والمسارات "
            "المُسلسلة؛ يفتح خدمات صوت بعلامة تجارية للتجزئة والسياحة والتمويل؛ "
            "فرصة واضحة للوكالات المحلية."
        ),
        "caps": (
            "القدرات الأساسية: لقطات 2025-12-15؛ Transcription؛ TTS؛ Realtime؛ "
            "Audio mini؛ Custom Voices؛ أدوات أثناء الحديث؛ ضوضاء واقعية؛ 22 "
            "ديسمبر 2025؛ نفس التسعير؛ وكلاء صوت؛ للإنتاج."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «وكيل صوتي MVP» — تصميم محادثة + أدوات داخلية "
            "+ اختبار ضوضاء مطار/مول — خلال 8–12 يومًا بـ1200–4800 دولار لشركة "
            "خدمات أو متجر إلكتروني."
        ),
        "money_title": "💡 كيف تربح من OpenAI Voice Agents Audio Mini Arabic؟",
        "money": [
            "<strong>بناء وكيل دعم صوتي ثنائي اللغة:</strong> 8–12 يومًا — 1200–4800 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة الهلوسة وتحديث الأصوات:</strong> — 250–1000 دولار/شهر.",
            "<strong>قوالب 6 سيناريوهات (حجز، استرداد، تتبّع):</strong> — 45–180 دولار.",
            "<strong>ورشة «صوت العلامة في 90 دقيقة»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["OpenAI", "Voice", "Realtime", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Anthropic Agent Skills Enterprise Arabic: معيار مفتوح مع دليل شركاء — "
            "Atlassian وFigma وStripe داخل مكتبة مهارات شركتك!"
        ),
        "lead": (
            "«كل موظّف يكتب برومبت مختلفًا لنفس التقرير — والجودة تتذبذب». في 18 "
            "ديسمبر 2025، أعلنت <strong>Anthropic</strong> عن توسيع "
            "<strong>Anthropic Agent Skills Enterprise Arabic</strong>: إطلاق "
            "<strong>Agent Skills</strong> كمعيار مفتوح مستقل على "
            "<strong>agentskills.io</strong> مع مواصفات و<strong>SDK</strong> مرجعي، "
            "وأدوات إدارة على مستوى المؤسسة لخطط <strong>Team</strong> و"
            "<strong>Enterprise</strong>، ودليل مهارات من شركاء من بينها "
            "<strong>Atlassian</strong> و<strong>Figma</strong> و<strong>Canva</strong> "
            "و<strong>Stripe</strong> و<strong>Notion</strong> و<strong>Zapier</strong>. "
            "المهارة مجلد تعليمات ونصوص وموارد تُحمّل تدريجيًا («progressive "
            "disclosure») حتى لا تُغرق نافذة السياق. <strong>Microsoft</strong> تبنّت "
            "المهارات في <strong>VS Code</strong> و<strong>GitHub</strong>، و"
            "<strong>Cursor</strong> وغيرها متوافقة. للمستشارين العرب: بِع «مكتبة "
            "مهارات قطاعية» تُدار مركزيًا وتُنسخ على Claude وVS Code معًا."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد جودة المخرجات عبر الفريق؛ يُقلّل الاعتماد على "
            "برومبتات شخصية؛ يفتح سوق قوالب مهارات مدفوعة؛ يكمّل MCP بإجراءات لا "
            "ببيانات فقط؛ حوكمة للمديرين في البنوك والحكومة."
        ),
        "caps": (
            "القدرات الأساسية: Agent Skills؛ معيار مفتوح؛ agentskills.io؛ إدارة "
            "مؤسسية؛ دليل شركاء؛ progressive disclosure؛ VS Code؛ GitHub؛ 18 ديسمبر "
            "2025؛ Team/Enterprise؛ قوالب مهام."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «10 مهارات لشركتك» — تصميم SKILL.md + اختبار "
            "جودة — خلال 6–10 أيام بـ900–3600 دولار لشركة 50–300 موظفًا في خدمات "
            "أو تقنية."
        ),
        "money_title": "💡 كيف تربح من Anthropic Agent Skills Enterprise Arabic؟",
        "money": [
            "<strong>تصميم مكتبة مهارات مؤسسية (10–20 مهارة):</strong> 6–10 أيام — 900–3600 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة وتحديث المهارات:</strong> — 200–800 دولار/فريق/شهر.",
            "<strong>حزمة مهارات قطاعية (قانون، تسويق، مبيعات):</strong> — 55–220 دولار.",
            "<strong>تدريب المديرين على حوكمة المهارات:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Skills", "Enterprise", "Open Standard", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Enterpret MCP Server Arabic: اسأل بيانات ملاحظات العملاء — "
            "Customer Context Graph داخل Claude وCursor بلا تصدير يدوي!"
        ),
        "lead": (
            "«ملف CSV لملاحظات العملاء عمره أسبوع والمنتج تغيّر مرتين». في 5 "
            "ديسمبر 2025، أطلقت <strong>Enterpret</strong> "
            "<strong>Enterpret MCP Server Arabic</strong>: خادم <strong>MCP</strong> "
            "يربط وكلاء مثل <strong>Claude</strong> و<strong>Cursor</strong> بمنصة "
            "<strong>Enterpret</strong> و<strong>Customer Context Graph</strong> — "
            "طبقة ذكاء تربط التذاكر والاستطلاعات والمكالمات والمراجعات في سياق "
            "موحّد يمكن للذكاء الاصطناعي الاستعلام عنه باللغة الطبيعية. بدل نسخ "
            "ملخصات إلى شات، تسأل: «لماذا تراجع رضا المستخدمين في الإمارات هذا "
            "الربع؟» ويستدعي الوكيل الأدوات المناسبة ويُرجع إجابة مبنية على "
            "البيانات الحية داخل صلاحياتك. لفرق المنتج العربية: اختصر اجتماع "
            "الاثنين من ثلاث ساعات إلى استعلام واحد مع حوكمة وصول."
        ),
        "why": (
            "لماذا يهمّك: يدمج Voice of Customer في سير الوكلاء؛ يقلّل تأخير "
            "التقارير؛ يتوافق مع اتجاه MCP المؤسسي؛ فرصة تكامل لوكالات تجربة "
            "المستخدم والاستشارات؛ يكمّل أدوات دعم مثل Zendesk دون استبدالها."
        ),
        "caps": (
            "القدرات الأساسية: Enterpret MCP؛ Customer Context Graph؛ Claude؛ "
            "Cursor؛ استعلام طبيعي؛ تذاكر واستطلاعات؛ 5 ديسمبر 2025؛ صلاحيات؛ "
            "تحليل رضا؛ للمنتج والدعم."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أسبوع VoC ذكي» — ربط MCP + 12 استعلام جاهز "
            "بالعربية — خلال 7–11 يومًا بـ1400–5600 دولار لشركة SaaS أو تطبيق "
            "استهلاكي."
        ),
        "money_title": "💡 كيف تربح من Enterpret MCP Server Arabic؟",
        "money": [
            "<strong>ربط Enterpret MCP ووكيل تحليل منتج:</strong> 7–11 يومًا — 1400–5600 دولار/عميل.",
            "<strong>اشتراك شهري: تقارير أسبوعية آلية:</strong> — 350–1400 دولار/شهر.",
            "<strong>مكتبة 20 استعلام MCP لقطاعات محلية:</strong> — 60–240 دولار.",
            "<strong>تدريب فريق المنتج على وكلاء VoC:</strong> — 45–180 دولار/مقعد.",
        ],
        "tags": ["Enterpret", "MCP", "VoC", "Product", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Daloopa MCP ChatGPT Arabic: أرقام السوق بمصادرها داخل ChatGPT — "
            "موصل مالي للمحللين بعد شراكة Anthropic!"
        ),
        "lead": (
            "«النموذج أعطاني نسبة هامش ربح — ولا أعرف من أين جاءت». في 9 ديسمبر "
            "2025، أعلنت <strong>Daloopa</strong> عن "
            "<strong>Daloopa MCP ChatGPT Arabic</strong>: موصل <strong>MCP</strong> "
            "يجلب بيانات <strong>Daloopa</strong> المالية المرتبطة بالمصادر مباشرة "
            "إلى <strong>ChatGPT</strong>، في امتداد لشراكتها السابقة مع "
            "<strong>Anthropic Claude for Financial Services</strong>. المحلل يسأل "
            "بالعربية أو الإنجليزية عن إيرادات قطاع أو تغيّر توقعات شركة، ويتلقى "
            "أرقامًا قابلة للتتبّع إلى الوثيقة الأصلية — لا تخمينًا من ذاكرة "
            "النموذج. للبنوك الاستثمارية وصناديق الخليج والوكالات البحثية: اختصر "
            "مسار «سؤال → جدول → مرجع» إلى محادثة واحدة مع حوكمة اشتراك "
            "المؤسسة. من يبني قوالب استفسار عربية جاهزة يبيع وقت المحلل كمنتج."
        ),
        "why": (
            "لماذا يهمّك: يُعالج خطر الأرقام المختلقة في التمويل؛ يُسرّع "
            "البحث القطاعي؛ يتوافق مع توسّع ChatGPT للخدمات المالية؛ فرصة "
            "تدريب وقوالب للمحللين العرب؛ يكمّل FactSet MCP بمزوّد بيانات آخر."
        ),
        "caps": (
            "القدرات الأساسية: Daloopa؛ MCP؛ ChatGPT؛ بيانات موثّقة بالمصدر؛ "
            "خدمات مالية؛ 9 ديسمبر 2025؛ محللون؛ قطاعات؛ تكامل OpenAI؛ للمؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «محلل وكيل Daloopa» — 15 استعلام قطاعي + "
            "تقرير عربي أسبوعي — خلال 10–14 يومًا بـ2000–8000 دولار لصندوق أو "
            "بنك استثماري."
        ),
        "money_title": "💡 كيف تربح من Daloopa MCP ChatGPT Arabic؟",
        "money": [
            "<strong>تهيئة Daloopa MCP ووكيل تقارير قطاعية:</strong> 10–14 يومًا — 2000–8000 دولار/عميل.",
            "<strong>اشتراك شهري: قوالب استفسار ومراجع:</strong> — 500–2000 دولار/فريق/شهر.",
            "<strong>تدريب محللين ماليين على وكلاء ChatGPT:</strong> — 75–300 دولار/مقعد.",
            "<strong>12 استعلام MCP جاهز لأسواق الخليج:</strong> — 70–280 دولار.",
        ],
        "tags": ["Daloopa", "MCP", "ChatGPT", "Finance", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 26 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 26 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 26 ديسمبر 2026 — 04 مساءً (UTC)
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