#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 323-07-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 323
FILE_STEM = f"{EDITION_NUM}-07-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Pillowfort Arabic · Claude Apple Watch Arabic · "
    "Claude Personal Finance Arabic · Yolias Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Pillowfort Arabic الذي يحوّل فكرة لعبة عربية إلى مشروع ثنائي وثلاثي الأبعاد قابل للمشاركة خلال دقائق، "
    "إلى Claude Apple Watch Arabic الذي يُجيبك من معصمك ويوافق على إجراءاتك بنقرة واحدة، ومن Claude Personal Finance Arabic "
    "الذي يقرأ حساباتك بإذنك ويُوضّح أين ذهب راتب الشهر بلا جداول مرهقة، إلى Yolias Arabic وكيل التسويق الذي يكتب "
    "وينشر ويُدير إعلانات بالعربية والإنجليزية بعد موافقتك على كل خطوة — أربع قصص صباحية في 7 ديسمبر 2026 "
    "لمن يريد دخلًا من الألعاب والخدمات الصوتية والاستشارات المالية ووكلاء التسويق للشركات الصغيرة!"
)

HERO_SUB = (
    "صباح المبدعين الذين لا ينتظرون الفرص: Google Labs تفتح مسار ألعاب بلا برمجة تقليدية، Anthropic تضع Claude "
    "على الساعة وفي محفظتك الرقمية، وYolias يُثبت أن العربية لغة أولى في وكيل أعمال حقيقي. أربع أخبار عالمية مع "
    "صندوق ذهبي لكل خبر — عناوين تُشدّ الانتباه وفقرات تُبقيك حتى آخر سطر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Pillowfort Arabic: لوحة Gemini 4 لصناعة الألعاب — ارسم، علّق، وشارك رابطًا يلعب العالم مباشرة!",
        "lead": (
            "«عندي فكرة لعبة تعليمية بالعربية — لكن لا أملك فريق برمجة». في 3 ديسمبر 2026، أطلقت "
            "<strong>Google Labs</strong> <strong>Pillowfort Arabic</strong>: منصة تجريبية على الويب مبنية على عائلة "
            "<strong>Gemini 4</strong> تبدأ من فكرتك أو رسوماتك أو بإعادة مزج لعبة جاهزة، ثم تُولّد الكود والأصول تلقائيًا. "
            "توقف اللعبة أثناء التشغيل، ارسم دائرة أو علّق على الشاشة لتقول ما يجب تغييره، شارك رابطًا يستطيع الآخرون "
            "اللعب أو إعادة المزج منه، أو صدّر المشروع كاملاً كملف مضغوط. Google تؤكد أن ملفاتك لا تُستخدم لتدريب نماذجها؛ "
            "والتجربة متاحة أولًا في الولايات المتحدة والهند واليابان والمكسيك ونيجيريا وباكستان والفلبين — مع قائمة انتظار "
            "للبقية، ما يفتح بابًا لمبدعي المحتوى العربي في باكستان والمهجر لصناعة ألعاب ثقافية قابلة للربح."
        ),
        "why": (
            "لماذا يهمّك: قطاع التعليم والترفيه الرقمي في المنطقة ينمو؛ الألعاب القصيرة تُسوّق عبر تيك توك؛ إعادة المزج "
            "تُسرّع الإنتاج؛ التصدير يمنحك ملكية الكود لاستضافة ذاتية أو متجر تطبيقات لاحقًا."
        ),
        "caps": (
            "القدرات الأساسية: إنشاء ثنائي وثلاثي الأبعاد؛ تعليقات بصرية على اللعب الحي؛ مشاركة وإعادة مزج؛ تصدير ZIP؛ "
            "خصوصية الملفات؛ نشر Playground قادم خلال أشهر."
        ),
        "creators": (
            "للمبدعين العرب: استوديو «لعبة تعليمية في أسبوع» — من يُسلّم ثلاث ألعاب Pillowfort مخصصة لعلامة أو مدرسة "
            "بـ1400–11200 دولار إعدادًا + 350–1400 دولار/شهر لتحديث المحتوى يخدم جهات تعليمية ومنصات أطفال وشركات تريد "
            "تجربة تفاعلية بدل إعلان ثابت."
        ),
        "money_title": "💡 كيف تربح من Pillowfort Arabic؟",
        "money": [
            "<strong>ورشة فكرة + 3 نسخ لعبة + رابط استضافة:</strong> 5–12 يومًا — 1400–11200 دولار/عميل.",
            "<strong>صيانة محتوى وإعادة مزج شهريًا:</strong> — 350–1400 دولار/عميل/شهر.",
            "<strong>حزمة 5 قوالب ألعاب عربية (أرقام، قواعد، تاريخ):</strong> — 72–288 دولار/حزمة.",
            "<strong>دورات «أول لعبة تعليمية بلا كود»:</strong> — 45–180 دولار/مقعد.",
        ],
        "tags": ["Google", "Pillowfort", "Gemini 4", "Games", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Claude Apple Watch Arabic: محادثة صوتية من معصمك — موافقة على الإرسال قبل أن تُغلق الباب!",
        "lead": (
            "«أنا بين اجتماعين ولا أستطيع فتح الهاتف». في 1 ديسمبر 2026، طرحت <strong>Anthropic</strong> "
            "<strong>Claude Apple Watch Arabic</strong>: تطبيق ساعة يبدأ محادثة صوتية جديدة أو يكمل آخر حديث، يغيّر "
            "الصوت والسرعة والنموذج واللغة، ويعرض بطاقات موافقة عند تنفيذ أداة (إرسال رسالة، جدولة، إلخ): السماح مرة، "
            "السماح دائمًا، أو رفض. يعمل على <strong>watchOS 26</strong> أو أحدث مع iPhone مُحدّث، ويشتغل بلا هاتف قريب "
            "عند توفر Wi-Fi أو الخلوي. متاح على الخطة المجانية وPro وMax وUltra وTeam؛ المؤسسات تُفعّله من لوحة المالك. "
            "للمستقلين العرب: مساعد صوتي أثناء التنقل يُسجّل مهامًا ويُرسل متابعات بعد موافقتك."
        ),
        "why": (
            "لماذا يهمّك: اليدان مشغولتان في المعرض والمستودع والعيادة؛ الموافقة الصريحة تُقلّل مخاطر إرسال خاطئ؛ "
            "الدعم متعدد اللغات يشمل العربية في إعدادات الصوت؛ فرصة لتقديم تدريب للفرق الميدانية."
        ),
        "caps": (
            "القدرات الأساسية: صوت من الساعة؛ موافقة على الأدوات؛ عمل دون iPhone قريب؛ جميع الخطوط تقريبًا؛ "
            "استثناءات امتثال HIPAA وFERPA للمؤسسات الحساسة."
        ),
        "creators": (
            "للمبدعين العرب: باقة «ساعة ذكية للفريق الميداني» — من يُعدّ قوالب أوامر صوتية عربية + سياسة موافقة "
            "+ تدريب ساعة واحدة بـ680–5440 دولار للشركات الصغيرة والوكالات التي تعتمد على الاتصال أثناء التنقل."
        ),
        "money_title": "💡 كيف تربح من Claude Apple Watch Arabic؟",
        "money": [
            "<strong>إعداد ساعات الفريق + قوالب أوامر + ورشة موافقة:</strong> 3–8 أيام — 680–5440 دولار/عميل.",
            "<strong>تحديث قوالب ومراجعة استخدام شهريًا:</strong> — 170–680 دولار/عميل/شهر.",
            "<strong>حزمة 20 أمرًا صوتيًا جاهزًا (مهام، تذكير، ملخص):</strong> — 55–220 دولار/حزمة.",
            "<strong>جلسات «Claude على المعصم للمستقلين»:</strong> — 38–152 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Claude", "Apple Watch", "Voice", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Claude Personal Finance Arabic: اسأل عن أموالك بإذنك — قراءة فقط بلا تحويلات مخفية!",
        "lead": (
            "«نهاية الشهر ولا أعرف أين ذهبت المدفوعات المتكررة». في 3 ديسمبر 2026، أكملت <strong>Anthropic</strong> "
            "إطلاق <strong>Claude Personal Finance Arabic</strong> بالكامل لخطط Pro وMax وUltra في الولايات المتحدة: "
            "تربط حسابات البنك والبطاقة عبر <strong>Plaid</strong> (أنت تُسجّل الدخول مباشرة — Claude لا يرى كلمة المرور)، "
            "وتسأل بالعربية أو الإنجليزية عن مصروفات الشهر ومواعيد الاستحقاق قبل الراتب أو تكرار خصم. الوصول للقراءة فقط: "
            "لا تحويل ولا استثمار؛ المحادثات داخل مركز المالية الشخصية لا تُستخدم للتدريب؛ يمكن فصل الحساب في أي وقت. "
            "للمستشارين العرب في المهجر: أداة توضيح للعملاء قبل الجلسة؛ وللمؤسسات التعليمية: ورش ثقافة مالية."
        ),
        "why": (
            "لماذا يهمّك: الشفافية تبني ثقة؛ Plaid معيار صناعي؛ القراءة فقط تُقلّل المخاطر القانونية؛ الجالية العربية "
            "في أمريكا بحاجة لمحتوى عربي حول الميزانية؛ تذكير بمراجعة الأرقام مع البنك يبقى إلزاميًا."
        ),
        "caps": (
            "القدرات الأساسية: ربط حسابات آمن؛ أسئلة طبيعية؛ رصيد وحدود ائتمان؛ معاملات حتى سنتين؛ خصوصية المركز؛ "
            "غير متاح على الخطة المجانية حاليًا؛ الولايات المتحدة فقط في الإطلاق."
        ),
        "creators": (
            "للمبدعين العرب: عيادة «ميزانية أسبوعية بالعربية» — من يُدرّب العملاء على ربط الحسابات + قائمة أسئلة Claude "
            "جاهزة + تقرير PDF شهري بـ420–3360 دولار/عميل + 105–420 دولار/شهر للمتابعة يخدم المهاجرين ورواد الأعمال الصغار."
        ),
        "money_title": "💡 كيف تربح من Claude Personal Finance Arabic؟",
        "money": [
            "<strong>جلسة إعداد + 30 سؤالًا ماليًا جاهزًا + تقرير أول:</strong> 2–5 أيام — 420–3360 دولار/عميل.",
            "<strong>مراجعة شهرية وتحديث أسئلة:</strong> — 105–420 دولار/عميل/شهر.",
            "<strong>حزمة ورش جماعية «فهم راتبك قبل الإنفاق»:</strong> — 35–140 دولار/مقعد.",
            "<strong>دليل امتثال للمستشارين (قراءة فقط، لا نصيحة استثمار):</strong> — 90–360 دولار/نسخة.",
        ],
        "tags": ["Anthropic", "Claude", "Finance", "Plaid", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Yolias Arabic: وكيل تسويق يقرأ موقعك — منشورات وإعلانات ورسائل بموافقتك كل مرة!",
        "lead": (
            "«أملك متجرًا صغيرًا — لكن التسويق يأكل يومي بالكامل». في 30 نوفمبر 2026، أطلقت "
            "<strong>Yolias</strong> <strong>Yolias Arabic</strong> كوكيل أعمال للشركات الصغيرة يعمل بالإنجليزية "
            "والعربية: يقرأ موقعك ليبني ملفًا تجاريًا، يخطط ويكتب ويشغّل التسويق على حساباتك: منشورات اجتماعية، "
            "حملات إعلانية بسقف شهري، إصلاحات SEO على الموقع، منشورات Google Business وردود على التقييمات، "
            "ورسائل فردية من Gmail أو Outlook. كل إرسال أو دفع أو نشر يطلب موافقتك؛ كل مهمة تعرض أقصى تكلفة "
            "متوقعة قبل التنفيذ. البحث عن عملاء محتملين يشمل مصر والخليج. الخطة المجانية برمز دعوة؛ Growth "
            "نحو 100 دولار شهريًا — فرصة ذهبية لوكالات عربية تُدير عشر علامات بنفس القالب."
        ),
        "why": (
            "لماذا يهمّك: العربية لغة أولى لا ترجمة لاحقة؛ الموافقة المسبقة تُرضي أصحاب المتاجر الحذرين؛ السقف "
            "الشهري للإعلانات يمنع مفاجآت الفواتير؛ التكامل مع أدواتك الحالية يقلّل تغيير السلوك."
        ),
        "caps": (
            "القدرات الأساسية: ملف من الموقع؛ منشورات وحملات؛ SEO محلي؛ بريد فردي؛ موافقة على كل إجراء؛ "
            "تسعير شفاف؛ تركيز مصر والخليج للعملاء المحتملين."
        ),
        "creators": (
            "للمبدعين العرب: وكالة «Yolias بالعربية» — من يُ onboard عشرة متاجر بسياسة موافقة + قوالب محتوى "
            "خليجية ومصرية + مراجعة أسبوعية بـ900–7200 دولار للدفعة الأولى + 225–900 دولار/شهر لكل عميل "
            "يُبني دخلًا متكررًا من تجارة إلكترونية ناشئة."
        ),
        "money_title": "💡 كيف تربح من Yolias Arabic؟",
        "money": [
            "<strong>إعداد حساب + ملف علامة + أول أسبوع محتوى:</strong> 4–10 أيام — 900–7200 دولار/دفعة متاجر.",
            "<strong>إدارة أسبوعية وموافقة على الحملات:</strong> — 225–900 دولار/عميل/شهر.",
            "<strong>حزمة 30 منشورًا عربيًا جاهزًا حسب القطاع:</strong> — 80–320 دولار/حزمة.",
            "<strong>ورش «وكيل تسويق بموافقتك — بلا صدمات فواتير»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Yolias", "Marketing", "Agent", "SME", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Pillowfort Arabic، Claude Apple Watch Arabic، "
        "Claude Personal Finance Arabic، Yolias Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 7 ديسمبر 2026 | 8 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 7 ديسمبر 2026</span>
        <span>🌅 8 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 7 ديسمبر 2026 — 8 صباحًا (UTC)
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