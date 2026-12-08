#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 326-08-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 326
FILE_STEM = f"{EDITION_NUM}-08-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "GitHub Copilot Fusion Arabic · NVIDIA Nemotron-Labs-Sigma Arabic · "
    "Emergent Video Agent Arabic · NOFire Control Room Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من GitHub Copilot Fusion Arabic الذي يختار النموذج والجهد في كل خطوة ويُصدّر أول المتصدرين "
    "بثلث تكلفة الوكلاء الأغلى، إلى NVIDIA Nemotron-Labs-Sigma Arabic الذي يُنتج ستة عشر رمزًا "
    "في الدفعة الواحدة ويُقصّر حلقات الوكيل الطويلة، ومن Emergent Video Agent Arabic الذي يحوّل "
    "فكرة نصية إلى إعلان فيديو ومنشورات اجتماعية للمشاريع الصغيرة، إلى NOFire Control Room Arabic "
    "الذي يُخرج الوكيل من صندوق الرمل إلى الإنتاج بموافقات بشرية وسجلات لا يستطيع الوكيل تزييفها — "
    "أربع قصص صباحية في 8 ديسمبر 2026 لمن يريد دخلًا من البرمجة الذكية والسرعة والتسويق الآمن "
    "وحوكمة الوكلاء!"
)

HERO_SUB = (
    "صباح الخير للمطورين ورواد الأعمال: GitHub يبيع «ذكاء متكيّف» لا «نموذجًا واحدًا لكل شيء»، "
    "وNVIDIA تُعطي الوكلاء مفتاح السرعة المفتوح على Hugging Face، وEmergent يُكمّل بناء التطبيق "
    "بتسويق فيديو واجتماعي يعرف منتجك مسبقًا، وNOFire يفتح باب عقود الامتثال لمن ينشر وكلاء على "
    "البنية الحية. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — نثر عربي جذاب وأفكار ربح قابلة للتنفيذ فورًا."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "GitHub Copilot Fusion Arabic: نموذج مختلف في كل خطوة — أول المتصدرين بثلث التكلفة!",
        "lead": (
            "«أرسلت كل مهمة إلى أقوى نموذج وفاتورتي انفجرت — أو أرسلتها للرخيص وفشلت الهجرة». في 7 ديسمبر 2026، "
            "أصبح <strong>GitHub Copilot Fusion Arabic</strong> متاحًا عامًا على كل خطط Copilot: تختار مستوى "
            "الجهد (Standard أو High أو Max)، وفي كل دور من دورات الوكيل يقرر Fusion أي نماذج يستخدم وكيف "
            "تتعاون ومدى عمق التفكير — دون أن تدفع ثمنًا كاملاً لخطوة روتينية مثل قراءة ملف أو إصلاح استيراد. "
            "على مؤشر Artificial Analysis Coding Agent، يحتل Copilot Fusion Max المركز الأول بتكلفة نحو ثلث "
            "مهمة Claude Code مع Opus 5.5 بأقصى جهد، وعلى Terminal-Bench 4.1 حقق 71.2% مقابل 5.4 نقاط مئوية "
            "أمام نماذج الحافة الرائدة. للوكالات البرمجية العربية: بِع «تسليم هجرة بجهد Max» بأسعار أقل "
            "للعميل مع هامش ربح أوضح لك."
        ),
        "why": (
            "لماذا يهمّك: التكيّف لكل خطوة يوازن الجودة والسعر؛ Max للمشاريع الطويلة وStandard للإصلاحات السريعة؛ "
            "متاح فورًا دون إعداد معقد؛ يُنافس Cursor وClaude في السوق المؤسسي؛ GitHub يبقى حيث يعيش الكود."
        ),
        "caps": (
            "القدرات الأساسية: Standard/High/Max؛ اختيار نموذج لكل دور؛ HydraFusion سابقًا؛ Terminal-Bench 4.1؛ "
            "توفير تكلفة يصل لـ88%؛ GA على كل خطط Copilot؛ VS Code وJetBrains."
        ),
        "creators": (
            "للمبدعين العرب: باقة «فرق تطوير بـ Fusion» — ضبط مستويات الجهد + سياسة متى يُستخدم Max "
            "بـ720–5760 دولار للعميل + 180–720 دولار/شهر لمراجعة الفواتير يخدم شركات FinTech وتجارة "
            "إلكترونية ومزودي SaaS."
        ),
        "money_title": "💡 كيف تربح من GitHub Copilot Fusion Arabic؟",
        "money": [
            "<strong>ورشة سياسة الجهد + 3 قوالب مهام (إصلاح، ميزة، هجرة):</strong> 3–7 أيام — 720–5760 دولار/عميل.",
            "<strong>مراجعة تكلفة شهرية وتقرير توفير:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>كتالوج 10 مهارات Copilot لقطاعك:</strong> — 55–220 دولار/قطاع.",
            "<strong>دورات «وكيل برمجة بلا إسراف في النموذج»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["GitHub", "Copilot", "Fusion", "Coding", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "NVIDIA Nemotron-Labs-Sigma Arabic: يكتب كتلة نص كاملة — والوكيل ينهي المهمة أسرع!",
        "lead": (
            "«حلقة الوكيل: فكّر، استدعِ أداة، انتظر كلمة كلمة — والعميل ينتظر». في 7 ديسمبر 2026، على هامش "
            "<strong>NeurIPS</strong>، سلطت <strong>NVIDIA</strong> الضوء على "
            "<strong>Nemotron-Labs-Sigma Arabic</strong>: نموذج توليد نص يكتب <strong>كتلة</strong> دفعة واحدة "
            "بدل كلمة تلو الأخرى، ببدء من «ضوضاء» ثم ترسيخها إلى نص — أسلوب يشبه مولّدات الصور. في نطاق "
            "ثمانية مليارات معامل، يُنتج Sigma أكثر من <strong>16 رمزًا</strong> في المرور على التفكير الرياضي "
            "والبرمجة، ما يُقصّر كل خطوة في حلقة الوكيل الطويلة. العائلة متاحة مفتوحة على Hugging Face مع "
            "بيانات وأدوات Nemotron، وقد تخطت التحميلات 40 ألفًا في أسبوعين. للمطورين العرب الذين يستضيفون "
            "وكلاء محليًا أو على GPU سحابية: سرعة أعلى تعني مزيدًا من المستخدمين على نفس العتاد — وخدمة "
            "استضافة وكيل بأسعار أفضل."
        ),
        "why": (
            "لماذا يهمّك: السرعة تحسّن تجربة الوكيل؛ مفتوح المصدر يقلّل الاعتماد على API باهظ؛ مناسب للحلقات "
            "الطويلة (كود، أدوات، تفكير)؛ يكمّل Nemotron-Cascade الفائز بجائزة NeurIPS؛ فرصة نشر أوروبية/خليجية "
            "للوكلاء الخاصة."
        ),
        "caps": (
            "القدرات الأساسية: توليد كتلي؛ ~16 token/مرور؛ 8B؛ Hugging Face؛ تفكير وكود ورياضيات؛ مكمل "
            "لـNemotron-Cascade؛ تسريع agentic loops؛ ترخيص مفتوح."
        ),
        "creators": (
            "للمبدعين العرب: عرض «وكيل سريع على Sigma» — نشر على GPU + ضبط حلقة أدوات + قياس زمن مهمة "
            "بـ640–5120 دولار إعدادًا + 160–640 دولار/شهر للصيانة يخدم شركات دعم تقني وتحليل بيانات."
        ),
        "money_title": "💡 كيف تربح من NVIDIA Nemotron-Labs-Sigma Arabic؟",
        "money": [
            "<strong>نشر Sigma + اختبار حلقة وكيل + تقرير زمن:</strong> 4–9 أيام — 640–5120 دولار/عميل.",
            "<strong>تحديث نموذج ومراقبة أداء شهريًا:</strong> — 160–640 دولار/عميل/شهر.",
            "<strong>حزمة بداية Hugging Face + سكربت قياس:</strong> — 48–192 دولار/حزمة.",
            "<strong>ورش «بناء وكيل بلا انتظار كلمة كلمة»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["NVIDIA", "Nemotron", "Sigma", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Emergent Video Agent Arabic: من فكرة نصية إلى إعلان فيديو — والوكيل يعرف مشروعك!",
        "lead": (
            "«بنيت التطبيق على Emergent — لكن التسويق يحتاج فريقًا آخر». في 8 ديسمبر 2026، أطلقت "
            "<strong>Emergent</strong> <strong>Emergent Video Agent Arabic</strong> و<strong>Social Media Manager "
            "Arabic</strong>: يحوّلان الوصف النصي إلى إعلان فيديو جاهز عبر سيناريو ومرئيات وإنتاج في مسار "
            "موجّه، مع أكثر من <strong>300 قالب</strong> جاهز. مدير التواصل الاجتماعي — متاح من 8 ديسمبر — "
            "يعرف نشاطك من بناء التطبيق على المنصة (ما تبيع، الأسعار، الحجز)، يُكيّف المنشور لإنستغرام "
            "وفيسبوك وLinkedIn وYouTube وX مع معاينة لكل قناة، ولا ينشر شيئًا قبل موافقتك؛ ثم يقارن الأداء "
            "ويقترح المنشور التالي. للمشاريع الصغيرة العربية: منصة واحدة من الفكرة إلى التطبيق إلى الحملة "
            "المرئية دون توظيف مصور ومحرر ومسوّق منفصلين."
        ),
        "why": (
            "لماذا يهمّك: السياق مدمج من بناء المنتج؛ قوالب جاهزة تُسرّع الإطلاق؛ جدولة منشورات أثناء النوم؛ "
            "تحليل أداء يُغلق حلقة التسويق؛ يناسب مطاعم وعيادات ومتاجر محلية بميزانيات محدودة."
        ),
        "caps": (
            "القدرات الأساسية: Video Agent؛ 300+ قالب؛ Social Media Manager؛ معرفة بالمنتج المبني؛ "
            "تكييف متعدد المنصات؛ موافقة قبل النشر؛ جدولة؛ لوحة أداء؛ app.emergent.sh."
        ),
        "creators": (
            "للمبدعين العرب: باقة «إطلاق تطبيق + 3 فيديوهات + 30 يومًا اجتماعي» — إعداد Emergent + حملة "
            "بـ580–4640 دولار للعميل + 145–580 دولار/شهر للمحتوى المستمر يخدم SaaS صغيرة وعلامات محلية."
        ),
        "money_title": "💡 كيف تربح من Emergent Video Agent Arabic؟",
        "money": [
            "<strong>بناء تطبيق + 3 إعلانات فيديو + شهر اجتماعي:</strong> 5–12 يومًا — 580–4640 دولار/عميل.",
            "<strong>إدارة منشورات وتحليل أسبوعي:</strong> — 145–580 دولار/عميل/شهر.",
            "<strong>حزمة 8 قوالب فيديو لقطاع (عقار، تجميل، تعليم):</strong> — 58–232 دولار/حزمة.",
            "<strong>تحدي/ورشة «من فكرة إلى إعلان في يوم»:</strong> — 35–140 دولار/مقعد.",
        ],
        "tags": ["Emergent", "Video", "SMB", "Marketing", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "NOFire Control Room Arabic: وكيل على البنية الحية — بموافقة بشرية وسجل لا يُزوّر!",
        "lead": (
            "«أعطينا الوكيل صلاحية SSH — وأغلق خدمة الإنتاج». في 8 ديسمبر 2026، على <strong>Black Hat Europe</strong> "
            "في لندن، أعلنت <strong>NOFire</strong> عن <strong>NOFire Control Room Arabic</strong> و<strong>Brig "
            "Enterprise Arabic</strong>: منصة تُمكّن نشر الوكلاء على هندسة البرمجيات وعمليات تكنولوجيا المعلومات "
            "والإنتاج مع ضوابط أمنية قابلة للتنفيذ وإشراف بشري ومرئية كاملة. <strong>Brig Enterprise</strong> "
            "يوفّر بيئة تنفيذ معزولة لكل وكيل، والقيود تُفرض من خارج الوكيل نفسه؛ <strong>Control Room</strong> "
            "مركز للصلاحيات والموافقات على العمليات الحساسة والتحقيق في النشاط. عند عطل إنتاجي يمكن للوكيل "
            "التشخيص والاقتراح، لكن تغيير بنية حساس يتوقف حتى الموافقة، ثم تُحفظ شهادة التنفيذ للمراجعة. "
            "المنصة مبنية على <strong>Brig</strong> مفتوح المصدر (Apache 2.0). للشركات العربية الخاضعة لتدقيق "
            "امتثال: فرصة بيع «وكيل آمن» وليس «وكيل ذكي فقط»."
        ),
        "why": (
            "لماذا يهمّك: فجوة الثقة تمنع اعتماد الوكلاء؛ السجل من خارج الوكيل يمنع التلاعب؛ تكامل مع أنظمة "
            "أمن موجودة؛ beta خاص للمؤسسات؛ يخدم بنوك واتصالات وطاقة؛ مفتوح المصدر للاختبار المحلي."
        ),
        "caps": (
            "القدرات الأساسية: Control Room؛ Brig Enterprise؛ sandbox معزول؛ موافقات بشرية؛ سجل تنفيذ خارجي؛ "
            "وكلاء جاهزة أو مخصصة؛ تكامل أمن مؤسسي؛ Black Hat Europe 2026؛ brig.sh مفتوح."
        ),
        "creators": (
            "للمبدعين العرب: استشارة «خارطة وكيل مُحكَم» — تقييم مخاطر + ربط NOFire + سياسات موافقة "
            "بـ920–7360 دولار للمؤسسة + 230–920 دولار/شهر لمراجعة السجلات يخدم قطاعات منظمة وشركات ناشئة "
            "تبيع للمؤسسات."
        ),
        "money_title": "💡 كيف تربح من NOFire Control Room Arabic؟",
        "money": [
            "<strong>تقييم مخاطر + نشر Control Room + 2 وكلاء تشغيل:</strong> 6–14 يومًا — 920–7360 دولار/عميل.",
            "<strong>مراجعة سجلات وتحديث سياسات موافقة:</strong> — 230–920 دولار/عميل/شهر.",
            "<strong>حزمة 6 قواعد موافقة (نشر، بريد، قاعدة بيانات):</strong> — 65–260 دولار/حزمة.",
            "<strong>ورش «وكيل في الإنتاج بلا كابوس امتثال»:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["NOFire", "Security", "Agents", "Enterprise", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — GitHub Copilot Fusion Arabic، "
        "NVIDIA Nemotron-Labs-Sigma Arabic، Emergent Video Agent Arabic، NOFire Control Room Arabic، "
        "وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 8 ديسمبر 2026 | 8 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 8 ديسمبر 2026</span>
        <span>☀️ 8 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 8 ديسمبر 2026 — 8 صباحًا (UTC)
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