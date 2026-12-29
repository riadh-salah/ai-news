#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 390-29-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 390
FILE_STEM = f"{EDITION_NUM}-29-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Antigravity Mobile Arabic · Anthropic Claude for Outlook Arabic · "
    "Anthropic Claude Science Arabic · Google Intelligent Eyewear Gemini Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من تطبيق Google Antigravity Mobile Arabic الذي يُدير وكلاءك من iPhone "
    "وAndroid كأنك في غرفة عمليات مصغّرة، إلى Anthropic Claude for Outlook "
    "Arabic حيث يفرز البريد غير المقروء ويكتب ردودًا بصوتك ويتعلّم ملاحظات "
    "الأسلوب، ومن Anthropic Claude Science Arabic الذي يُدمَج في Claude على "
    "الويب وسطح المكتب لتشغيل تجارب ومخططات ومشاركة فرقية، إلى Google "
    "Intelligent Eyewear Gemini Arabic النظارات الذكية المباعة في المتاجر "
    "مع Gemini مدمج — أربع قصص مسائية في 29 ديسمبر 2026 لمن يريد أدوات "
    "عالمية ودخلًا يُضيء ما قبل العشاء!"
)

HERO_SUB = (
    "مساء المديرين والباحثين وروّاد التجزئة: الوكلاء صار بإمكانك متابعتها "
    "من الجيب، والبريد المؤسسي صار يُدار من داخل Outlook بلا تبديل نوافذ، "
    "والعلوم صارت جزءًا من مساحة Claude الواحدة لا تطبيقًا معزولًا، "
    "والذكاء الاصطناعي صار على وجهك حرفيًا عبر نظارات تُباع في الواقع. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل "
    "الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Google Antigravity Mobile Arabic: إدارة الوكلاء من الجيب — "
            "أجهزة مُقترنة أو وكلاء بعيدون في بيئات Google!"
        ),
        "lead": (
            "«الوكيل على الحاسوب ينهي المهمة — وأنت في الاجتماع ولا تعرف ماذا "
            "حدث». في 21 ديسمبر 2026، أطلقت <strong>Google</strong> تطبيقًا "
            "أصليًا لـ<strong>Android</strong> و<strong>iOS</strong> ضمن منظومة "
            "<strong>Google Antigravity Mobile Arabic</strong>: لوحة تحكم جوّالة "
            "للوكلاء على أجهزة مُقترنة أو لوكلاء يعملون في بيئات تُديرها "
            "<strong>Google</strong> عن بُعد. تتابع حالة المهام، توقف التشغيل "
            "عند الخطر، تعيد توجيه الأولويات، وتتلقى تنبيهات عندما يحتاج الوكيل "
            "موافقة بشرية — دون فتح الحاسوب المحمول. للوكالات العربية التي "
            "تبيع «فرق وكيل» للعملاء: أضف طبقة مراقبة جوّالة كاشتراك امتثال "
            "وشفافية للمدير التنفيذي."
        ),
        "why": (
            "لماذا يهمّك: يُغلق فجوة بين «وكيل يعمل» و«مدير يثق»؛ يدعم سيناريوهات "
            "تشغيل عن بُعد؛ يُكمّل Antigravity على سطح المكتب لا يستبدله؛ "
            "يناسب فرق المنتج والعمليات التي تُفوّض مهام طويلة؛ يفتح باقات "
            "مراقبة وكيلية للمؤسسات المتوسطة."
        ),
        "caps": (
            "القدرات الأساسية: Antigravity؛ تطبيق جوّال؛ Android؛ iOS؛ إدارة "
            "وكلاء؛ أجهزة مُقترنة؛ بيئات Google؛ موافقة بشرية؛ تنبيهات؛ "
            "21 ديسمبر 2026؛ مراقبة؛ تشغيل عن بُعد."
        ),
        "creators": (
            "للمبدعين العرب: باقة «غرفة عمليات وكيلية جوّالة» لشركة خدمات — "
            "خلال 4–8 أيام بـ1400–5600 دولار إعدادًا ثم 420–1680 دولار/شهر."
        ),
        "money_title": "💡 كيف تربح من Google Antigravity Mobile Arabic؟",
        "money": [
            "<strong>إعداد تطبيق الجوال + سياسات موافقة على المهام:</strong> 4–8 أيام — 1400–5600 دولار/عميل.",
            "<strong>اشتراك شهري: مراقبة الوكلاء وتقارير تنفيذية للإدارة:</strong> — 420–1680 دولار/شهر.",
            "<strong>دليل 10 سيناريوهات موافقة وكيلية من الجوال بالعربية:</strong> — 45–180 دولار.",
            "<strong>ورشة «ادِر وكلاءك من الاجتماع»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Google", "Antigravity", "Mobile", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Anthropic Claude for Outlook Arabic: صندوق الوارد والتقويم "
            "داخل Outlook — فرز وردود بأسلوبك واجتماعات متكررة!"
        ),
        "lead": (
            "«ثلاثمئة رسالة غير مقروءة — والمدير ينتظر ردًا خلال ساعة». في 16 "
            "ديسمبر 2026، أعلنت <strong>Anthropic</strong> تحديثًا كبيرًا لـ"
            "<strong>Claude for Outlook Arabic</strong> بعد أن أصبح الإضافية "
            "متاحة على جميع الخطط المدفوعة (<strong>Pro</strong> و<strong>Max</strong> "
            "و<strong>Team</strong> و<strong>Enterprise</strong>): Claude يفرز "
            "البريد إلى ما يحتاجك أنت وما يستطيع معالجته وما هو ضجيج، يُلخّص "
            "الخيوط الطويلة بمراجع لكل رسالة، ويكتب مسودات رد في لوحة الكتابة "
            "دون إرسال تلقائي. الجديد: تخبره إن المسودة رسمية جدًا أو طويلة "
            "فيحفظ ملاحظات الأسلوب للمرات القادمة، مع دعم <strong>الاجتماعات "
            "المتكررة</strong> وجدولة الأوقات. يعمل على Outlook للويب وWindows "
            "وMac مع <strong>Exchange Online</strong>. للمستشارين العرب: بِع "
            "حزمة تدريب «بريد ذكي بلا تسريب بيانات» لفرق القانون والاستشارات."
        ),
        "why": (
            "لماذا يهمّك: يُبقي الذكاء الاصطناعي داخل أداة البريد الفعلية؛ "
            "مسودات غير مرسلة تحافظ على السيطرة البشرية؛ تعلّم أسلوب الكتابة "
            "يقلّل التعديل اليدوي؛ يكمّل Word وExcel وPowerPoint في منظومة "
            "واحدة؛ مناسب للبنوك والمحاماة والاستشارات في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: Anthropic؛ Claude؛ Outlook؛ فرز بريد؛ مسودات؛ "
            "ملاحظات أسلوب؛ اجتماعات متكررة؛ Exchange Online؛ Pro وMax وTeam "
            "وEnterprise؛ 16 ديسمبر 2026؛ Word وExcel وPowerPoint؛ مراجع."
        ),
        "creators": (
            "للمبدعين العرب: ورشة تفعيل Claude for Outlook لقسم موارد بشرية "
            "خليجي — يومان بـ900–3600 دولار مع قوالب فرز وردود."
        ),
        "money_title": "💡 كيف تربح من Claude for Outlook Arabic؟",
        "money": [
            "<strong>تفعيل إضافة Outlook + سياسات أسلوب بريد الفريق:</strong> 2–4 أيام — 900–3600 دولار/قسم.",
            "<strong>اشتراك شهري: مراجعة القوالب وضبط ملاحظات الأسلوب:</strong> — 280–1120 دولار/شهر.",
            "<strong>مجموعة 20 قالب فرز ورد بالعربية لقطاعات مختلفة:</strong> — 55–220 دولار.",
            "<strong>ورشة «صندوق الوارد في ساعتين لا في يومين»:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Claude", "Outlook", "Productivity", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Anthropic Claude Science Arabic: العلوم تدخل Claude الرئيسي — "
            "تجارب ومخططات ومشاركة على Team وEnterprise!"
        ),
        "lead": (
            "«تطبيق العلوم منفصل — والباحث ينسى أين حفظ المخطط». في 15 ديسمبر "
            "2026، أعلنت <strong>Anthropic</strong> أن <strong>Claude Science "
            "Arabic</strong> ينتقل من تطبيق مستقل إلى المساحة الرئيسية لـ"
            "<strong>Claude</strong> على الويب وسطح المكتب: نفس واجهة المحادثة "
            "التي يعرفها الفريق، لكن مع أدوات علمية — تخطيط تجارب، تحليل "
            "بيانات، رسوم تفسيرية، ومسارات مراجعة — مع إمكانية <strong>مشاركة "
            "القطع العلمية</strong> على خطط <strong>Team</strong> و"
            "<strong>Enterprise</strong>. الهدف: تقليل احتكاك التبنّي في المختبرات "
            "والجامعات وشركات التقنية الحيوية. للمبدعين العرب: بِع «مختبر "
            "افتراضي Claude» لمراكز أبحاث إقليمية مع حوكمة بيانات واضحة."
        ),
        "why": (
            "لماذا يهمّك: يدمج سير عمل علمي في أداة يومية؛ يُسهّل التعاون "
            "بين الباحثين؛ يقلّل تشتت التطبيقات؛ يفتح تدريبًا للقطاع الأكاديمي "
            "والصناعي؛ يتماشى مع مسار Anthropic نحو منصة عمل موحّدة."
        ),
        "caps": (
            "القدرات الأساسية: Claude Science؛ دمج في Claude؛ ويب؛ سطح مكتب؛ "
            "تجارب؛ مخططات؛ مشاركة Team؛ مشاركة Enterprise؛ 15 ديسمبر 2026؛ "
            "تعاون؛ بحث؛ تقنية حيوية."
        ),
        "creators": (
            "للمبدعين العرب: حزمة تدريب باحثين على Claude Science — "
            "3–5 أيام بـ1200–4800 دولار لكل جهة بحثية."
        ),
        "money_title": "💡 كيف تربح من Claude Science Arabic؟",
        "money": [
            "<strong>إعداد مساحة علمية + حوكمة مشاركة الفريق:</strong> 3–5 أيام — 1200–4800 دولار/مختبر.",
            "<strong>اشتراك شهري: دعم بروتوكولات تجارب وقوالب تحليل:</strong> — 380–1520 دولار/شهر.",
            "<strong>دليل 8 قوالب تجارب بالعربية (كيمياء، بيانات، حيوية):</strong> — 40–160 دولار.",
            "<strong>ورشة «من فكرة إلى بروتوكول في Claude»:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Claude", "Science", "Research", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google Intelligent Eyewear Gemini Arabic: نظارات ذكية تُباع "
            "اليوم — Gemini مدمج في Gentle Monster وWarby Parker!"
        ),
        "lead": (
            "«المساعد في الجيب — لكن يديك مشغولتان». في 10 ديسمبر 2026، بدأت "
            "<strong>Google</strong> بيع <strong>Intelligent Eyewear Gemini Arabic</strong> "
            "عبر الإنترنت وفي متاجر <strong>Gentle Monster</strong> و"
            "<strong>Warby Parker</strong>: إطارات نظارات تحمل <strong>Gemini</strong> "
            "مدمجًا للترجمة الحية، الإجابة عن الأسئلة، التوجيه، والتفاعل الصوتي "
            "دون إخراج الهاتف — مع تركيز على الخصوصية عبر مؤشرات بصرية واضحة "
            "عند التسجيل. هذا ليس إعلانًا مستقبليًا بل منتج تجزئة يصل إلى "
            "المشترين الآن. لتجار التجزئة ووكالات التسويق العربية: فرصة "
            "محتوى «تجربة المشي بالمدينة بالنظارة الذكية» وشراكات تجريب في "
            "المولات والسياحة."
        ),
        "why": (
            "لماذا يهمّك: يُحوّل الذكاء الاصطناعي إلى جهاز ارتداء يومي؛ "
            "قنوات بيع حقيقية لا معاينة فقط؛ مناسب للسياحة والتجزئة والترجمة "
            "الميدانية؛ يفتح محتوى وتسويق تجريبي؛ يُمهّد لتطبيقات خدمة عملاء "
            "ميدانية في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: Google؛ Intelligent Eyewear؛ Gemini؛ Gentle "
            "Monster؛ Warby Parker؛ ترجمة حية؛ صوت؛ بيع تجزئة؛ 10 ديسمبر 2026؛ "
            "خصوصية؛ ارتداء؛ متاجر."
        ),
        "creators": (
            "للمبدعين العرب: حملة تجريبية لوجهة سياحية — تصوير ونشر وتدريب "
            "موظفي استقبال خلال أسبوع بـ1800–7200 دولار."
        ),
        "money_title": "💡 كيف تربح من Intelligent Eyewear Gemini Arabic؟",
        "money": [
            "<strong>تجربة ميدانية + تدريب موظفي استقبال على النظارة:</strong> 5–10 أيام — 1800–7200 دولار/وجهة.",
            "<strong>اشتراك شهري: محتوى وتحديث سيناريوهات ترجمة وسياحة:</strong> — 350–1400 دولار/شهر.",
            "<strong>دليل 15 جولة «مدينة ذكية بالنظارة» بالعربية:</strong> — 60–240 دولار.",
            "<strong>ورشة «تسويق تجزئة عبر ارتداء الذكاء الاصطناعي»:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["Google", "Eyewear", "Gemini", "Retail", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 29 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 29 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 29 ديسمبر 2026 — 04 مساءً (UTC)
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