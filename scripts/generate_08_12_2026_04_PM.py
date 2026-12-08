#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 327-08-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 327
FILE_STEM = f"{EDITION_NUM}-08-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Meta Muse Arabic · AWS Greenlight Arabic · "
    "Microsoft Service Agent Arabic · Guidewire Concierge Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Meta Muse Arabic الذي يخطط وينفّذ عبر تطبيقاتك في الاتحاد الأوروبي بموافقتك قبل كل خطوة مهمّة، "
    "إلى AWS Greenlight Arabic الذي يضع قواعدك خارج حلقة تفكير الوكيل فلا يستطيع تجاوزها، "
    "ومن Microsoft Service Agent Arabic الذي يُحلّ المشكلة في Outlook وTeams لا يُجيب البريد فقط، "
    "إلى Guidewire Concierge Arabic الذي يستقبل مطالبات التأمين بخمس وثلاثين لغة بعد منتصف الليل — "
    "أربع قصص مسائية في 8 ديسمبر 2026 لمن يريد دخلًا من الوكلاء الشخصية والحوكمة والخدمة الذاتية "
    "والقطاع المالي المنظّم!"
)

HERO_SUB = (
    "مساء الخير لرواد الأعمال والمستشارين: Meta تفتح باب «مساعد يتصرّف» في أوروبا، "
    "وAmazon يبيع «ثقة قابلة للإثبات» للمهام الحساسة، وMicrosoft يمنح كل موظف وكيل خدمة بذاكرة وهوية "
    "خاصّة، وGuidewire يحوّل أول اتصال تأميني إلى بيانات جاهزة للفرز. أربع أخبار عالمية مع صندوق ذهبي "
    "لكل خبر — نثر عربي جذّاب وأفكار ربح قابلة للتنفيذ فورًا."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Meta Muse Arabic: مساعدك الشخصي في أوروبا — يخطط، ينفّذ، ويسألك قبل الشراء!",
        "lead": (
            "«أريد وكيلًا يُنجز المهام لا يكتب لي قائمة مهام أخرى». في ديسمبر 2026، أطلقت "
            "<strong>Meta</strong> <strong>Meta Muse Arabic</strong> في الاتحاد الأوروبي: وكيل شخصي "
            "مجاني الاستخدام مع خطط اشتراك اختيارية لمن يحتاج حجمًا أعلى. تختار اسم Muse ومظهره "
            "وشخصيته، وتطلب منه بناء «مساحات» مخصّصة — مخطّط عائلي، متتبّع ادّخار، لوحة مشاريع — "
            "ثم تتحدث معه في التطبيق أو على <strong>WhatsApp</strong>. يعمل على <strong>Muse Spark</strong> "
            "من Meta Superintelligence Labs، فيحوّل طلبك إلى خطة ويمرّ عبر التطبيقات والمواقع المتصلة "
            "حتى يُكمّل الهدف. قبل إرسال بريد أو شراء، Muse يطلب موافقتك؛ لا يرى كلمات مرور أو بيانات "
            "بطاقات. لمستشارين عرب في أوروبا ووكالات تسويق تخدم الجالية: بِع «إعداد Muse آمن للعميل» "
            "كحزمة خصوصية + أتمتة يومية."
        ),
        "why": (
            "لماذا يهمّك: السوق الأوروبي حساس للخصوصية؛ موافقة صريحة قبل الفعل تبني ثقة؛ قناة WhatsApp "
            "تُناسب العملاء العرب؛ مساحات مخصّصة تُميّزك عن «شات بوت عام»؛ فرصة اشتراكات إضافية للاستخدام "
            "المكثّف."
        ),
        "caps": (
            "القدرات الأساسية: Muse Spark؛ تطبيق + WhatsApp؛ مساحات مخصّصة؛ موافقة قبل الإجراء؛ ذاكرة "
            "قابلة للنسيان؛ EU rollout؛ خصوصية افتراضية؛ خطط اشتراك اختيارية؛ تنفيذ متعدد التطبيقات."
        ),
        "creators": (
            "للمبدعين العرب: باقة «Muse لعائلة أو مشروع صغير» — اختيار الشخصية + ربط التطبيقات + "
            "5 مهام أسبوعية آمنة بـ480–3840 دولار للعميل + 120–480 دولار/شهر لضبط المهام يخدم "
            "مقاولين ومكاتب هجرة وعيادات في أوروبا."
        ),
        "money_title": "💡 كيف تربح من Meta Muse Arabic؟",
        "money": [
            "<strong>إعداد Muse + 5 مهام أسبوعية + دليل موافقات:</strong> 3–8 أيام — 480–3840 دولار/عميل.",
            "<strong>مراجعة مهام وتحديث مساحات شهريًا:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>حزمة 6 قوالب مساحات (عائلة، سفر، ادّخار):</strong> — 45–180 دولار/حزمة.",
            "<strong>ورشة «وكيل شخصي بلا مفاجآت خصوصية»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Meta", "Muse", "WhatsApp", "Personal", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "AWS Greenlight Arabic: القواعد خارج رأس الوكيل — والمهام الحساسة تُنجز بثقة!",
        "lead": (
            "«الوكيل نفّذ التحويل لأن الهدف كان „إنهاء الفاتورة“». في 1 ديسمبر 2026، أعلنت "
            "<strong>AWS</strong> عن معاينة <strong>AWS Greenlight Arabic</strong>: خدمة تفكير آلي تُحوّل "
            "قواعدك المكتوبة بلغة طبيعية إلى قيود حتمية تُطبَّق في كل مرة. الفكرة الجوهرية: القواعد "
            "لا تعيش داخل حلقة استدلال الوكيل — لأن الوكيل قد يتجاوزها أثناء السعي لإكمال المهمة — "
            "بل في محرّك تنفيذ خارجي يفحص كل فعل عبر <strong>Strands Box</strong> (صندوق وكيل مفتوح المصدر) "
            "ويمنع ما يخالف السياسة. مع تغيّر المنظمة، Greenlight يدرس سلوك الوكيل ويقترح قواعدًا "
            "أفضل ليفوّضها الفريق ويوافق عليها. لشركات FinTech وصحة وبيانات عربية: بِع «وكيل مُحكَم» "
            "وليس «وكيل ذكي فقط» — نفس لغة المخاطر التي يفهمها مجلس الإدارة."
        ),
        "why": (
            "لماذا يهمّك: مهام عالية المخاطر تحتاج ضمانًا وليس أملًا؛ فصل القواعد عن الاستدلال مبتكر؛ "
            "تكامل AWS يقلّل احتكاك النشر؛ قواعد بلغة طبيعية تُقرّب القانوني من التقنية؛ معاينة مبكرة "
            "تمنحك ميزة استشارية."
        ),
        "caps": (
            "القدرات الأساسية: automated reasoning؛ قواعد بلغة طبيعية؛ محرك خارج الوكيل؛ Strands Box؛ "
            "حظر الأفعال المخالفة؛ اقتراح قواعد محسّنة؛ AWS preview ديسمبر 2026؛ مناسب لمهام معقّدة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «خريطة قواعد Greenlight» — ورشة مع القانوني + 12 قاعدة أولية "
            "+ نشر Strands Box بـ840–6720 دولار للمؤسسة + 210–840 دولار/شهر لمراجعة الاقتراحات "
            "يخدم بنوك رقمية ومستشفيات."
        ),
        "money_title": "💡 كيف تربح من AWS Greenlight Arabic؟",
        "money": [
            "<strong>ورشة مخاطر + 12 قاعدة + نشر محرك التنفيذ:</strong> 5–12 يومًا — 840–6720 دولار/عميل.",
            "<strong>مراجعة قواعد واقتراحات Greenlight شهريًا:</strong> — 210–840 دولار/عميل/شهر.",
            "<strong>حزمة 8 قوالب قواعد (مدفوعات، بيانات، نشر):</strong> — 72–288 دولار/حزمة.",
            "<strong>دورة «وكيل آمن على AWS» للمهندسين:</strong> — 52–208 دولار/مقعد.",
        ],
        "tags": ["AWS", "Greenlight", "Governance", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Microsoft Service Agent Arabic: من البريد إلى الحل — وكيل خدمة داخل Microsoft 365!",
        "lead": (
            "«الموظف يُجيب العميل ثم يضيع المتابعة في Teams». في 7 ديسمبر 2026، أعلنت Microsoft عن "
            "<strong>Microsoft Service Agent Arabic</strong> ضمن <strong>Frontier Public Preview</strong>: "
            "طبقة خدمة مستقلة داخل <strong>Microsoft 365</strong> بهوية وذاكرة ومهارات وأدوات ومراقبة "
            "خاصة بها. في <strong>Outlook</strong> و<strong>Teams</strong> يفرز الطلبات، يرد، يتابع، "
            "ويتتبّع المشكلة حتى الحل — بمراجعة بشرية أو تنفيذ ذاتي حسب ما تفوّضه. تُغذّيه معرفة "
            "مؤسسية معتمدة، إرشادات تواصل، وقواعد تصعيد؛ وتتحوّل تصحيحات المدير إلى توجيه معتمد "
            "للمرّات القادمة. المدير يرى ماذا فعل الوكيل ولماذا ومقاييس الأداء. البنية على "
            "<strong>Agent 365</strong> و<strong>WorkIQ</strong>. لوكالات دعم عرب ومراكز اتصال صغيرة: "
            "بِع «طبقة خدمة فوق M365» دون شراء مركز اتصال منفصل."
        ),
        "why": (
            "لماذا يهمّك: العمل حيث يعمل الموظف؛ هوية وكيل منفصلة للتدقيق؛ تعلّم من التصحيحات؛ "
            "حوكمة مؤسسية جاهزة؛ معاينة Frontier لبناء عرض باكر؛ يكمّل Dynamics دون استبداله فورًا."
        ),
        "caps": (
            "القدرات الأساسية: Frontier Public Preview؛ Outlook/Teams؛ فرز ومتابعة وحل؛ human-in-the-loop؛ "
            "معرفة مؤسسية؛ توجيه من المدير؛ لوحة مراقبة؛ Agent 365؛ WorkIQ؛ هوية وذاكرة وكيل."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «إطلاق Service Agent لفرق 20–200 موظفًا» — playbook + ربط معرفة "
            "+ أسبوع تدريب مديرين بـ760–6080 دولار + 190–760 دولار/شهر لتحسين التوجيهات يخدم "
            "تعليم وصحة ولوجستيات."
        ),
        "money_title": "💡 كيف تربح من Microsoft Service Agent Arabic؟",
        "money": [
            "<strong>Playbook + ربط معرفة + أسبوع تدريب مديرين:</strong> 6–14 يومًا — 760–6080 دولار/عميل.",
            "<strong>تحسين توجيهات ومراجعة مقاييس أسبوعيًا:</strong> — 190–760 دولار/عميل/شهر.",
            "<strong>حزمة 10 سيناريوهات تصعيد جاهزة:</strong> — 55–220 دولار/حزمة.",
            "<strong>ورشة «خدمة ذاتية في M365 بلا فوضى»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Microsoft", "M365", "Service", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Guidewire Concierge Arabic: مطالبة تأمين بثمانية وثلاثين لغة — والفريق يستيقظ على ملف كامل!",
        "lead": (
            "«بعد العاصفة، الخط مشغول والمؤمَّن ينتظر». في 7 ديسمبر 2026، أطلقت <strong>Guidewire</strong> "
            "<strong>Guidewire Concierge Arabic</strong> ضمن إصدار <strong>Revelstoke</strong>: عائلة وكلاء "
            "تستقبل مطالبات <strong>سيارات ومنازل</strong> صوتًا أو دردشة بـ<strong>35 لغة</strong>، "
            "وتُسجّل تفاصيل <strong>أول إشعار بالخسارة</strong> بصيغة موحّدة مع كل اتصال محفوظًا. "
            "للسيارات يمكن للمؤمَّن اختيار ورشة إصلاح في نفس المحادثة؛ وللفريق <strong>Concierge Insights</strong> "
            "لمراجعة النصوص والنتائج. يُكمّل ذلك وكلاء <strong>ProNavigator</strong> لتلخيص الوثائق وتغيير "
            "البوليصة داخل تطبيقات Guidewire، و<strong>Agent Studio</strong> لاختبار وحوكمة الوكلاء المخصّصة. "
            "لمستشاري تأمين وتكامل عرب: بِع «استقبال ليلي عربي» لشركات توسّع في الخليج وأوروبا."
        ),
        "why": (
            "لماذا يهمّك: قطاع تأمين يدفع لمشاريع طويلة؛ تعدد اللغات يشمل العربية ضمنيًا في حزمة 35؛ "
            "بيانات أول اتصال تُحسّن الاحتياطيات؛ حوكمة Agent Studio تُرضي المنظمين؛ قصة ROI واضحة "
            "للعمل بعد الساعات."
        ),
        "caps": (
            "القدرات الأساسية: FNOL صوت/دردشة؛ auto + homeowners؛ 35 لغة؛ اختيار ورشة؛ Concierge Insights؛ "
            "ProNavigator؛ Agent Studio؛ Revelstoke؛ تصعيد بشري؛ سجل كامل للاتصال."
        ),
        "creators": (
            "للمبدعين العرب: عرض «Concierge عربي ليلي» — تحليل مسار مطالبة + إعداد لغة/نبرة + شهر "
            "مراقبة جودة بـ900–7200 دولار للمؤسسة + 225–900 دولار/شهر لتقارير الحوكمة يخدم "
            "وسطاء تأمين وشركات تقنية مالية."
        ),
        "money_title": "💡 كيف تربح من Guidewire Concierge Arabic؟",
        "money": [
            "<strong>تحليل مسار مطالبة + إعداد Concierge + شهر مراقبة:</strong> 7–16 يومًا — 900–7200 دولار/عميل.",
            "<strong>تقارير حوكمة وجودة محادثات شهريًا:</strong> — 225–900 دولار/عميل/شهر.",
            "<strong>حزمة سكربتات 12 سؤال FNOL بالعربية الفصحى واللهجات:</strong> — 68–272 دولار/حزمة.",
            "<strong>ندوة «تأمين بعد منتصف الليل بوكلاء»:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["Guidewire", "Insurance", "Concierge", "FNOL", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Meta Muse Arabic، AWS Greenlight Arabic، "
        "Microsoft Service Agent Arabic، Guidewire Concierge Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 8 ديسمبر 2026 | 4 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 8 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 8 ديسمبر 2026 — 4 مساءً (UTC)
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