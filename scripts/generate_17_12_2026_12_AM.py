#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 352-17-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 352
FILE_STEM = f"{EDITION_NUM}-17-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Decagon MCP Arabic · LangSmith Managed Agents Arabic · "
    "Google Gemini Partner Plugins Arabic · Vapi MCP Server Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Decagon MCP Arabic الذي يجعل Codex وClaude Code يبنيان وكيل خدمة عملاء "
    "مؤسسيًا من الصفر إلى الاختبار دون مغادرة المحرر، إلى LangSmith Managed Agents "
    "Arabic للوكلاء الدائمين بذاكرة وجداول وصناديق رملية وحوكمة جاهزة للإنتاج، "
    "ومن Google Gemini Partner Plugins Arabic التي تربط أكثر من ثلاثمائة موصل MCP "
    "ومهارات جاهزة من شركاء معتمدين، إلى Vapi MCP Server Arabic الذي يُحوّل جملة "
    "عربية إلى مساعد صوتي يتصل بك للتجربة خلال دقائق — أربع قصص ليلية في 17 "
    "ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف الليل!"
)

HERO_SUB = (
    "ليلة المطورين ووكلاء المبيعات: اليوم الذكاء لا يعيش في تبويب منفصل — بل "
    "داخل Cursor وLangSmith وGemini وVapi. أربع أخبار عالمية بأسلوب عربي جذّاب، "
    "مع صندوق ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Decagon MCP Arabic: ابنِ وكيل الدعم داخل Claude Code — مهارات "
            "خبراء واختبار محاكاة وتاريخ Git كامل!"
        ),
        "lead": (
            "«الوكيل جاهز في لوحة Decagon — لكن كل تعديل يمرّ بسلسلة رسائل مع "
            "مطور آخر». في 16 ديسمبر 2026، أعلنت <strong>Decagon</strong> عن "
            "<strong>Decagon MCP Arabic</strong>: خادم <strong>Model Context "
            "Protocol (MCP)</strong> يتيح لفرقك البناء والاختبار والتكرار على "
            "وكلاء Decagon مباشرة داخل <strong>Codex</strong> أو "
            "<strong>Claude Code</strong> أو أداة البرمجة المفضلة. الوكيل "
            "البرمجي يصل إلى أدوات Decagon لتعديل <strong>AOPs</strong> "
            "والأدوات والحواجز، ثم تشغيل محاكاة للتحقق من النتيجة في الجلسة "
            "نفسها. التغييرات تُلتزم في مستودع إصدار الوكيل مع سجل Git كامل "
            "ومراجعة كما في بقية الكود. مهارات مُجرّبة من خبراء Decagon "
            "تُعلّم الوكيل أفضل الممارسات — وأولها skill «agent-build» يُؤتمت "
            "البناء من الصفر: تُرفع وثائق API وSOPs وأمثلة محادثات، وتُحدّد "
            "الحالة النهائية، فيتولى الوكيل الباقي. الوصول عبر "
            "<strong>RBAC</strong> وصلاحية MCP منفصلة عن لوحة التحكم."
        ),
        "why": (
            "لماذا يهمّك: طلب خليجي على دعم عملاء مؤسسي بسرعة إطلاق؛ يناسب "
            "استشاريي CX وفرق DevRel؛ يختصر دورة «وصف ثم انتظار» إلى commit "
            "واختبار؛ فرصة white-label لصيانة وكلاء Decagon شهريًا؛ يجذب "
            "شركات تقنية تريد دمج الدعم في سير CI/CD."
        ),
        "caps": (
            "القدرات الأساسية: MCP لـCodex وClaude Code؛ تعديل AOPs وأدوات "
            "وguardrails؛ محاكاة؛ Git ومراجعة؛ مهارات خبراء؛ agent-build من "
            "صفر؛ RBAC؛ 16 ديسمبر 2026؛ مئات نشرات مؤسسية خلف المنتج."
        ),
        "creators": (
            "للمبدعين العرب: أسبوع «وكيل Decagon في المحرر» — إعداد MCP + "
            "مهارة agent-build + 3 سيناريوهات محاكاة خلال 7–11 يومًا "
            "بـ720–5760 دولار لشركة SaaS أو بنك رقمي."
        ),
        "money_title": "💡 كيف تربح من Decagon MCP Arabic؟",
        "money": [
            "<strong>إعداد Decagon MCP ومهارات البناء لفرق الدعم التقنية:</strong> 7–11 يومًا — 720–5760 دولار/عميل.",
            "<strong>صيانة شهرية: مراجعات Git + محاكاة حملات موسمية:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>ورشة «الوكيل داخل المحرر — ليس في تذكرة Jira»:</strong> — 42–168 دولار/مقعد.",
            "<strong>حزمة SOPs ومحادثات نموذجية لقطاعين (اتصالات، تجارة إلكترونية):</strong> — 55–220 دولار.",
        ],
        "tags": ["Decagon", "MCP", "Claude Code", "CX", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "LangSmith Managed Agents Arabic: وكلاء دائمون بذاكرة وجداول — "
            "Slack وGmail بضغطة واحدة وحوكمة مؤسسية!"
        ),
        "lead": (
            "«الوكيل ينسى كل شيء عند إغلاق التبويب — والعمل الحقيقي لا ينتهي "
            "بهذه السرعة». في 9 ديسمبر 2026، أطلقت <strong>LangChain</strong> "
            "<strong>LangSmith Managed Agents Arabic</strong>: مسار لبناء ونشر "
            "وكلاء <strong>دائمين</strong> يجمع <strong>Deep Agents</strong> "
            "مع <strong>LangSmith Agent Server</strong> — ذاكرة، جداول، مصادقة، "
            "وقنوات جاهزة. الوكلاء يطاردون أهدافًا في صناديق رمل معزولة، "
            "وكلاء فرعيون غير متزامنين، وخيوط متينة مع إيقاف بشري؛ تنفيذ "
            "دائم مع استعادة من الأعطال وتوجيه أثناء التشغيل؛ ذاكرة على مستوى "
            "المستخدم والوكيل مع «أحلام» للتعلّم من العمل السابق؛ تكامل "
            "<strong>Slack</strong> و<strong>Gmail</strong>؛ بوابات نماذج "
            "وأدوات، ضوابط خروج، مفاتيح إيقاف، وسجلات تدقيق وسجل وكلاء. "
            "النمذجة في <strong>LangSmith Studio</strong> بلغة طبيعية ثم "
            "التوسيع بـPython أو TypeScript؛ تشغيل على LangSmith Cloud أو "
            "سحابة خاصة أو استضافة ذاتية. عرض <strong>LangSmith Plus</strong> "
            "مجاني للمشتركين الجدد حتى نهاية العام."
        ),
        "why": (
            "لماذا يهمّك: موجة وكلاء خلفية في 2026؛ فرصة استشارات للبنوك "
            "والاتصالات التي تحتاج حدودًا صلبة؛ مناسب لمن يبيع أتمتة عمليات "
            "طويلة؛ يكمّل Agent Builder بلمسة إنتاج دائم؛ عقود مرافقة "
            "للحوكمة والتقييم."
        ),
        "caps": (
            "القدرات الأساسية: Deep Agents؛ ذاكرة وجداول؛ Slack/Gmail؛ "
            "صناديق رمل؛ subagents؛ human-in-the-loop؛ BYOC؛ سجل وكلاء؛ "
            "9 ديسمبر 2026؛ Studio + كود كامل؛ Plus مجاني للجدد."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل دائم للعمليات» — هدف واحد، قناتان، "
            "وتقرير تدقيق أسبوعي — خلال 14–20 يومًا بـ840–6720 دولار "
            "لمؤسسة خدمات أو لوجستية."
        ),
        "money_title": "💡 كيف تربح من LangSmith Managed Agents Arabic؟",
        "money": [
            "<strong>تصميم وكيل دائم + قنوات + حوكمة:</strong> 14–20 يومًا — 840–6720 دولار/عميل.",
            "<strong>مراقبة شهرية: ذاكرة، جداول، وتقارير تدقيق:</strong> — 210–840 دولار/عميل/شهر.",
            "<strong>ورشة «من محادثة إلى وكيل دائم» للقادة التقنيين:</strong> — 46–184 دولار/مقعد.",
            "<strong>قوالب أهداف جاهزة لـ3 فرق (مبيعات، موارد بشرية، عمليات):</strong> — 58–232 دولار.",
        ],
        "tags": ["LangSmith", "Managed Agents", "Deep Agents", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Gemini Partner Plugins Arabic: أكثر من 20 إضافة بطل "
            "و300+ موصل MCP — مهارات الشريك جاهزة من اليوم الأول!"
        ),
        "lead": (
            "«الموصل يفتح البيانات — لكن الوكيل لا يعرف أفضل سير العمل». في 9 "
            "ديسمبر 2026، أعلنت <strong>Google Cloud</strong> عن "
            "<strong>Google Gemini Partner Plugins Arabic</strong> لوكيل "
            "<strong>Gemini</strong>: لأول مرة إضافات شريك معتمدة — مجموعة "
            "أولية تضم أكثر من <strong>20</strong> «بطلًا» مع دعم يوم "
            "الإطلاق لأكثر من <strong>300</strong> موصل "
            "<strong>MCP</strong> على خطط Team وEnterprise. الفرق بين "
            "الموصل والإضافة: الموصل يربط التطبيق لقراءة البيانات وتنفيذ "
            "إجراءات، بينما الإضافة تربط MCP بمهارات مكتوبة من مزود "
            "البرنامج نفسه — تعلّم الوكيل أفضل الممارسات وسير العمل متعدد "
            "الخطوات دون prompts معقدة. حدود مؤسسية: هوية، تدقيق، وحوكمة "
            "مدمجة من اليوم الأول. استكشاف النظام البيئي عبر "
            "<strong>AI Solution Finder</strong> — فرصة لشركاء عرب يبيعون "
            "تفعيلًا سريعًا لفرق العمل التي تستخدم Workspace بالفعل."
        ),
        "why": (
            "لماذا يهمّك: انتشار Gemini في مؤسسات المنطقة؛ فرصة تدريب "
            "وتكامل لشركاء Google؛ يختصر أسابيع كتابة prompts؛ مناسب لوكالات "
            "تبيع «إضافة جاهزة + تخصيص»؛ يفتح عقود صيانة ربط MCP "
            "لأنظمة داخلية."
        ),
        "caps": (
            "القدرات الأساسية: 20+ hero plugins؛ 300+ MCP؛ مهارات شريك؛ "
            "Team/Enterprise؛ حوكمة وهوية؛ AI Solution Finder؛ 9 ديسمبر "
            "2026؛ Gemini agent؛ workflows متعددة الخطوات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع الإضافات» — تدقيق 5 إضافات، خريطة "
            "صلاحيات، وتدريب فريق — خلال 6–9 أيام بـ560–4480 دولار لشركة "
            "تعتمد Google Cloud."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Partner Plugins Arabic؟",
        "money": [
            "<strong>تفعيل إضافات البطل + 3 موصلات MCP داخلية:</strong> 6–9 أيام — 560–4480 دولار/عميل.",
            "<strong>مراجعة شهرية للصلاحيات وسير العمل:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>ورشة «الإضافة ليست موصلًا — للمسؤولين التقنيين»:</strong> — 40–160 دولار/مقعد.",
            "<strong>دليل تفعيل قطاعي (تمويل، صحة، تجزئة):</strong> — 48–192 دولار.",
        ],
        "tags": ["Google Cloud", "Gemini", "MCP", "Plugins", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Vapi MCP Server Arabic: مساعد صوتي من جملة واحدة — محاكاة "
            "واتصال حقيقي دون مغادرة Claude أو ChatGPT!"
        ),
        "lead": (
            "«بناء وكيل صوتي يعني القفز بين الوثائق واللوحة والاختبار اليدوي». "
            "في 2 ديسمبر 2026، أتاحت <strong>Vapi</strong> "
            "<strong>Vapi MCP Server Arabic</strong> في دلائل موصلات "
            "<strong>Claude</strong> و<strong>ChatGPT</strong> و"
            "<strong>Codex</strong>: إضافة بنقرتين، تسجيل دخول بحساب Vapi، "
            "ووصف المساعد الصوتي بلغة طبيعية — الأداة تُنشئ المساعد والأدوات، "
            "تُحدّثها، وتستدعي الوثائق والمهارات العامة لـVapi دون مغادرة "
            "الجلسة. محاكاة شخصيات المتصلين وسيناريوهات الاختبار قبل أي "
            "مكالمة حقيقية؛ عند الجاهزية يمكن جدولة اتصال إلى هاتفك مع "
            "موافقة قبل كل مكالمة وإعلان صوتي أن المكالمة من مساعد ذكاء "
            "اصطناعي؛ ثم مراجعة الحالة والمدة والتكلفة للتحسين المستمر — مسار "
            "من prompt إلى مكالمة في دقائق لفرق المبيعات والدعم العربية."
        ),
        "why": (
            "لماذا يهمّك: اتصالات صوتية عربية ناقصة في السوق؛ مناسب لوكالات "
            "تؤتمت تأهيل العملاء؛ MCP يقلّل تكلفة التطوير؛ عقود «مساعد صوتي "
            "شهري» بهامش واضح؛ يتكامل مع stack الوكيل الحالي للعميل."
        ),
        "caps": (
            "القدرات الأساسية: MCP في Claude/ChatGPT/Codex/Cursor؛ OAuth "
            "حساب Vapi؛ إنشاء وتحديث assistants؛ محاكاة؛ مكالمات مجدولة؛ "
            "موافقة قبل الاتصال؛ تكلفة ومدة؛ 2 ديسمبر 2026؛ docs وskills "
            "مدمجة."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «مساعد تأهيل بالعربية» — سيناريو MCP + "
            "10 محاكاة + مكالمة اختبار — خلال 5–8 أيام بـ500–4000 دولار "
            "لشركة عقارية أو تعليمية."
        ),
        "money_title": "💡 كيف تربح من Vapi MCP Server Arabic؟",
        "money": [
            "<strong>بناء مساعد Vapi عبر MCP + محاكاة وإطلاق:</strong> 5–8 أيام — 500–4000 دولار/عميل.",
            "<strong>تحسين شهري للسيناريوهات والصوت والتكلفة:</strong> — 130–520 دولار/عميل/شهر.",
            "<strong>ورشة «من النص إلى المكالمة — للمبيعات العربية»:</strong> — 35–140 دولار/مقعد.",
            "<strong>مكتبة شخصيات متصلين لـ4 قطاعات:</strong> — 44–176 دولار.",
        ],
        "tags": ["Vapi", "Voice AI", "MCP", "Sales", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 17 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 17 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 17 ديسمبر 2026 — 12 منتصف الليل (UTC)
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