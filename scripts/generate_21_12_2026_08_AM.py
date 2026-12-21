#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 365-21-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 365
FILE_STEM = f"{EDITION_NUM}-21-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Anthropic Claude Quick Write Arabic · Microsoft Copilot Grok Arabic · "
    "Google Antigravity Workspace Arabic · OpenAI ChatGPT Chat Work Merge Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Anthropic Claude Quick Write Arabic الذي يُملأ أي حقل نصٍّ في Outlook أو "
    "Teams أو نظام إدارة العملاء بصوتك بعد تنقيحه تلقائيًا في 60 لغة، إلى "
    "Microsoft Copilot Grok Arabic الذي يدخل Microsoft 365 تلقائيًا من 21 يناير "
    "مع فوترة حسب الاستخدام خارج حدود الاتحاد الأوروبي، ومن Google Antigravity "
    "Workspace Arabic المفعّل افتراضيًا لحسابات Workspace حيث يكتب الوكلاء الشيفرة "
    "دون مشروع سحابي منفصل، إلى OpenAI ChatGPT Chat Work Merge Arabic الذي "
    "يُوحّد تبويبي الدردشة والعمل مع حد واحد مشترك لـChatGPT وCodex — أربع "
    "قصص صباحية في 21 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يبدأ مع أول قهوة!"
)

HERO_SUB = (
    "صباح المستقلين ومديري تقنية المعلومات والوكالات: اليوم الكتابة تُنتج "
    "أينما يقف المؤشر دون نسخ ولصق، واختيار نموذج Copilot يصبح قرارًا ماليًا "
    "قبل منتصف يناير، ومطوّرو الشركات يبدأون وكلاء Antigravity بحسابات العمل "
    "إذا لم تُغلق الباب، وحدود ChatGPT تتحول إلى ميزانية واحدة تجمع المحادثة "
    "والبرمجة. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر "
    "يُحوّل الإعلان التقني إلى عرض خدمة قبل اجتماعات الصباح."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Anthropic Claude Quick Write Arabic: اضغط مفتاحًا وتحدّث في أي تطبيق "
            "— تنقيح تلقائي وإعادة صياغة و60 لغة دون مغادرة المؤشر!"
        ),
        "lead": (
            "«الفكرة في رأسي لكن أصابعي بطيئة — والموعد قبل عشر دقائق». في "
            "17 ديسمبر 2026، وسّعت <strong>Anthropic</strong> "
            "<strong>Anthropic Claude Quick Write Arabic</strong> في تطبيق "
            "<strong>سطح المكتب</strong> لـ<strong>Mac</strong> و"
            "<strong>Windows</strong> و<strong>Linux</strong>: اضغط اختصارًا "
            "وتتحدث في أي <strong>حقل نص</strong> — <strong>Outlook</strong> "
            "و<strong>Teams</strong> ونظام إدارة علاقات العملاء — فيُنقّي "
            "<strong>Claude</strong> الصوت ويكتب عند المؤشر، واختصار ثانٍ "
            "ل<strong>إعادة الصياغة</strong>. التفريغ يغطي الآن "
            "<strong>60 لغة</strong> (كانت 23) و<strong>وضع الصوت</strong> "
            "<strong>50 لغة</strong> (كانت 15)، مع مهام صوتية تُبني شرائح "
            "ومستندات أثناء الحديث. متاح على <strong>Free</strong> و"
            "<strong>Pro</strong> و<strong>Max</strong> و<strong>Ultra</strong> "
            "— <strong>ليس</strong> بعد على <strong>Team</strong> أو "
            "<strong>Enterprise</strong>. الصوت <strong>لا يُحفظ</strong>؛ "
            "النص يُحفظ حتى تحذفه. للمستشارين العرب: بِع «إعداد اختصارات صوت "
            "للفريق» كتدريب سريع قبل نهاية السنة."
        ),
        "why": (
            "لماذا يهمّك: مبيعات تُنهي عروضًا في الاجتماع؛ دعم عملاء يُلخّص "
            "شكاوى بصوته؛ مدونون يكتبون مسودات طويلة دون لوحة مفاتيح."
        ),
        "caps": (
            "القدرات الأساسية: Quick Write؛ أي حقل نص؛ 60 لغة تفريغ؛ 50 لغة "
            "صوت؛ إعادة صياغة؛ مهام صوتية؛ 17 ديسمبر 2026؛ Free إلى Ultra؛ "
            "مناسب للكتابة السريعة والمبيعات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع صوت» — اختصارات مخصصة + قاموس مصطلحات "
            "علامة + جلسة تدريب — خلال 3–5 أيام بـ420–2100 دولار لفرق 5–25 شخصًا."
        ),
        "money_title": "💡 كيف تربح من Anthropic Claude Quick Write Arabic؟",
        "money": [
            "<strong>إعداد اختصارات Quick Write لثلاثة تطبيقات عمل:</strong> 3–5 أيام — 420–2100 دولار/فريق.",
            "<strong>اشتراك شهري: مراجعة نصوص صوتية وتحديث قوالب إعادة صياغة:</strong> — 180–850 دولار/عميل/شهر.",
            "<strong>ورشة «اكتب بصوتك في CRM وOutlook» للمبيعات:</strong> — 45–190 دولار/مقعد.",
            "<strong>دليل عربي لسياسة عدم حفظ الصوت مع الاحتفاظ بالنص:</strong> — 55–220 دولار.",
        ],
        "tags": ["Anthropic", "Quick Write", "Voice", "Desktop", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Microsoft Copilot Grok Arabic: Grok في Microsoft 365 افتراضيًا "
            "من 21 يناير — فوترة استخدام واستثناء مستأجري الاتحاد الأوروبي!"
        ),
        "lead": (
            "«الإدارة لم تختر نموذجًا — والمنصة ستختار عنكم». من 15 ديسمبر "
            "2026، يظهر في مركز إدارة <strong>Microsoft 365</strong> إعداد "
            "<strong>AI providers operating as Microsoft subprocessors</strong>. "
            "في <strong>21 يناير 2027</strong> يختار <strong>Microsoft</strong> "
            "خيار <strong>All users</strong> تلقائيًا للمؤسسات التي لم تُعدّ "
            "الإعداد — فيُفعَّل <strong>Microsoft Copilot Grok Arabic</strong> "
            "من نماذج <strong>Grok</strong> بعد تفعيل <strong>الفوترة حسب "
            "الاستخدام</strong>؛ الاستهلاك <strong>غير مشمول</strong> في "
            "الترخيص. مستأجرو <strong>الاتحاد الأوروبي</strong> و"
            "<strong>EFTA</strong> يبقى الإعداد <strong>مغلقًا</strong> حتى "
            "التزامات <strong>EU Data Boundary</strong>. بالتوازي، "
            "<strong>Mistral Large</strong> خيار في <strong>Copilot Cowork</strong> "
            "لبرنامج <strong>Frontier</strong> كمعالج مستقل. لشركات الشرق "
            "الأوسط خارج الاتحاد الأوروبي: قرّر <strong>قبل 21 يناير</strong> "
            "من يستخدم Grok ومن يبقى على النماذج الافتراضية."
        ),
        "why": (
            "لماذا يهمّك: تكاليف غير متوقعة على الفواتير؛ فرق قانونية تحتاج "
            "سياسة نماذج فرعية؛ مطوّرون يختبرون Grok داخل Copilot دون shadow IT."
        ),
        "caps": (
            "القدرات الأساسية: Grok في Copilot؛ 21 يناير 2027 افتراضي؛ فوترة "
            "استخدام؛ استثناء الاتحاد الأوروبي؛ Mistral Cowork؛ 15–16 ديسمبر "
            "2026؛ إعداد المسؤول؛ مناسب لحوكمة تقنية المعلومات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «حوكمة Copilot أسبوع» — تدقيق إعدادات + "
            "سياسة نماذج + تنبيهات ميزانية — خلال 5–9 أيام بـ1600–7800 دولار "
            "لمؤسسة 200+ مقعد."
        ),
        "money_title": "💡 كيف تربح من Microsoft Copilot Grok Arabic؟",
        "money": [
            "<strong>تدقيق إعدادات Copilot + سياسة Grok قبل 21 يناير:</strong> 5–9 أيام — 1600–7800 دولار/عميل.",
            "<strong>اشتراك ربع سنوي: مراقبة فواتير الاستخدام وتحديث السياسة:</strong> — 450–2100 دولار/مؤسسة.",
            "<strong>ورشة «نماذج فرعية دون مفاجآت مالية» لمديري تقنية المعلومات:</strong> — 60–240 دولار/مقعد.",
            "<strong>قوالب عربية لإشعار الموظفين باختيار النموذج:</strong> — 40–160 دولار.",
        ],
        "tags": ["Microsoft", "Copilot", "Grok", "Governance", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Antigravity Workspace Arabic: وكلاء البرمجة بحساب Workspace "
            "— مفعّل افتراضيًا وائتمانات مدفوعة ومركز اكتشاف الذكاء الاصطناعي!"
        ),
        "lead": (
            "«المطوّر فتح حسابًا سحابيًا شخصيًا — والشيفرة خارج السياسة». في 15 "
            "ديسمبر 2026، جعلت <strong>Google</strong> منصة "
            "<strong>Google Antigravity Workspace Arabic</strong> متاحة "
            "لعملاء <strong>Google Workspace</strong> بنفس حساب العمل "
            "<strong>دون</strong> مشروع <strong>Google Cloud</strong> منفصل. "
            "الوصول <strong>مفعّل افتراضيًا</strong> للمؤسسات المؤهلة؛ "
            "الاستخدام المدفوع <strong>مغلق افتراضيًا</strong>. يمكن للمسؤول "
            "شراء خطة <strong>Team</strong> حتى <strong>200 مقعد</strong> أو "
            "إعداد <strong>ائتمانات مسبقة الدفع</strong>. النماذج الخارجية "
            "مغلقة وتعمل على الائتمانات فقط. أُطلق أيضًا "
            "<strong>مركز اكتشاف الذكاء الاصطناعي</strong> لعرض التطبيقات "
            "والميزات المفعّلة على مستوى المؤسسة. ينطبق على "
            "<strong>Business</strong> و<strong>Enterprise</strong> الذين "
            "يدفعون مباشرة عبر الإنترنت؛ عملاء الموزّعين لا يحصلون على "
            "Antigravity عند الإطلاق. للوكالات: بِع «بوابة Antigravity آمنة» "
            "قبل أن يبدأ المطوّرون دون موافقة."
        ),
        "why": (
            "لماذا يهمّك: تسريب شيفرة إلى حسابات شخصية؛ فرق منتج تسرّع النماذج "
            "الأولية؛ مسؤولو Workspace يحتاجون رؤية مركزية للميزات."
        ),
        "caps": (
            "القدرات الأساسية: Antigravity؛ Workspace؛ وكلاء كود؛ افتراضي "
            "مفعّل؛ ائتمانات؛ مركز اكتشاف؛ 15 ديسمبر 2026؛ بدون موزّع؛ مناسب "
            "للتطوير والحوكمة."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «Antigravity في أسبوع» — تقييم وحدات تنظيمية "
            "+ سياسة شيفرة + ورشة أمان — خلال 6–10 أيام بـ2200–11000 دولار "
            "لشركة تقنية متوسطة."
        ),
        "money_title": "💡 كيف تربح من Google Antigravity Workspace Arabic؟",
        "money": [
            "<strong>تقييم Workspace + تشغيل Antigravity بائتمانات محكومة:</strong> 6–10 أيام — 2200–11000 دولار/عميل.",
            "<strong>اشتراك شهري: مراجعة مركز الاكتشاف وتحديث الوحدات المسموحة:</strong> — 350–1650 دولار/مؤسسة/شهر.",
            "<strong>ورشة «وكلاء كود دون shadow IT» لقادة الهندسة:</strong> — 70–280 دولار/مقعد.",
            "<strong>قائمة تحقق عربية لشروط Antigravity والخصوصية:</strong> — 50–200 دولار.",
        ],
        "tags": ["Google", "Antigravity", "Workspace", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "OpenAI ChatGPT Chat Work Merge Arabic: تبويب واحد للدردشة والعمل "
            "— حد مشترك لـChatGPT وCodex وتبديل تلقائي للتفكير العميق!"
        ),
        "lead": (
            "«سؤال بسيط استنزف حد الأسبوع — لأنه تحوّل وحده إلى تفكير عميق». "
            "في 14 ديسمبر 2026، أزالت <strong>OpenAI</strong> التبويبين المنفصلين "
            "ل<strong>Chat</strong> و<strong>Work</strong> داخل "
            "<strong>OpenAI ChatGPT Chat Work Merge Arabic</strong>: في أي "
            "محادثة يمكن لـ<strong>ChatGPT</strong> التحوّل تلقائيًا إلى "
            "<strong>تفكير أعلى</strong> ثم إنشاء شرائح أو موقع أو تحرير ملفات "
            "أو استخدام متصفح مدمج. على <strong>Plus</strong> و<strong>Pro</strong> "
            "و<strong>Business</strong>، <strong>ChatGPT</strong> و"
            "<strong>Codex</strong> يتشاركان <strong>حدًا واحدًا</strong> "
            "بالرموز؛ محادثات <strong>Instant</strong> النصية تبقى "
            "<strong>غير محدودة</strong> ولا تُحتسب. مقعد "
            "<strong>Business Standard</strong> له حد خمس ساعات وحد أسبوعي؛ "
            "<strong>Premium</strong> حد أسبوعي فقط. لإيقاف التحويل التلقائي "
            "أوقف <strong>Higher Intelligence</strong> من الإعدادات. للمستقلين "
            "العرب: راقب الحد المشترك قبل مشاريع Codex الطويلة."
        ),
        "why": (
            "لماذا يهمّك: مفاجآت نفاد الحد؛ فرق تخلط دعمًا سريعًا بمهام عمل "
            "ثقيلة؛ مطوّرون يستهلكون Codex دون معرفة تأثيره على ChatGPT."
        ),
        "caps": (
            "القدرات الأساسية: دمج Chat وWork؛ حد مشترك؛ Instant غير محدود؛ "
            "تفكير تلقائي؛ شرائح ومواقع؛ Codex؛ 14 ديسمبر 2026؛ Business "
            "حدود؛ مناسب للفرق الصغيرة والمستقلين."
        ),
        "creators": (
            "للمبدعين العرب: ورشة «ميزانية رموز أسبوعية» — لوحة متابعة + قواعد "
            "متى نستخدم Work — خلال يومين بـ380–1500 دولار لشركة ناشئة 10 أشخاص."
        ),
        "money_title": "💡 كيف تربح من OpenAI ChatGPT Chat Work Merge Arabic؟",
        "money": [
            "<strong>تصميم سياسة حدود ChatGPT وCodex للفريق:</strong> 2–4 أيام — 380–1500 دولار/عميل.",
            "<strong>اشتراك شهري: تقرير استهلاك أسبوعي وتوصيات إعدادات:</strong> — 120–580 دولار/فريق/شهر.",
            "<strong>دورة «دردشة دون استنزاف الحد» للموظفين:</strong> — 35–140 دولار/مقعد.",
            "<strong>قوالب عربية لسير عمل Work آمن داخل الشركة:</strong> — 45–175 دولار.",
        ],
        "tags": ["OpenAI", "ChatGPT", "Work", "Codex", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 21 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 21 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 21 ديسمبر 2026 — 08 صباحاً (UTC)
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