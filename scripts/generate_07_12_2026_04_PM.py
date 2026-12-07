#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 324-07-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 324
FILE_STEM = f"{EDITION_NUM}-07-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Muse EU Arabic · Fluree Nakaya Arabic · "
    "Qwen4-35B-A3B Arabic · Notion Notetaker Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Muse EU Arabic الذي يفتح وكيل Meta الشخصي اليوم في أوروبا — على التطبيق وواتساب وبموافقتك قبل كل إجراء — "
    "إلى Fluree Nakaya Arabic الذي يربط كل جملة في عقدك أو مكالمتك بسجل حقيقي في بيانات شركتك بلا تخمين، "
    "ومن Qwen4-35B-A3B Arabic أول Qwen4 مفتوح المصدر بترخيص Apache ونافذة سياق مليون رمز لمن يريد استضافة عربية خاصة، "
    "إلى Notion Notetaker Arabic الذي يحوّل اجتماع Zoom وMeet إلى ملخصات ومهام داخل مساحة العمل نفسها — "
    "أربع قصص مسائية في 7 ديسمبر 2026 لمن يريد دخلًا من الوكلاء الشخصية وربط البيانات والنماذج المفتوحة واجتماعات الفرق!"
)

HERO_SUB = (
    "مساء صانعي الخدمات لا منتظري الإعلانات: Meta توسّع Muse Spark في الاتحاد الأوروبي، وFluree يثبت أن «قراءة فقط» "
    "أقوى من خطاب عام، وAlibaba تمنح المطورين العرب وزنًا يمكن تشغيله محليًا، وNotion يلغي اشتراك تفريغ ثانٍ للفرق "
    "التي تعيش أصلًا داخل قاعدتها. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — لغة عربية حيّة وأفكار ربح قابلة للتنفيذ غدًا."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Muse EU Arabic: وكيل Meta في أوروبا — خطط، موافقة، وواتساب في جيبك!",
        "lead": (
            "«أريد مساعدًا يفهم لغتي ولا يرسل إيميلًا بلا إذني». في 7 ديسمبر 2026، أعلنت <strong>Meta</strong> أن "
            "<strong>Muse EU Arabic</strong> متاح لمن هم فوق 18 عامًا في دول الاتحاد الأوروبي: تتحدث معه في تطبيق Muse "
            "أو مباشرة على <strong>WhatsApp</strong>، تختار اسمه ومظهره وشخصيته، وتطلب منه بناء مساحات مخصصة — مخطط عائلي، "
            "متتبع مدخرات، قائمة مهام مشروع. يعمل على <strong>Muse Spark</strong> من Meta Superintelligence Labs: يحوّل طلبك "
            "إلى خطة، ينفّذ عبر التطبيقات والمواقع المتصلة، ويُكمل نحو هدفك. كل بريد أو شراء أو إجراء حساس يتوقف عند "
            "بطاقة موافقة؛ كلمات المرور وبيانات البطاقة لا تصل إليه؛ لديه حاسوب افتراضي سحابي معزول عن خدمات Meta الأخرى. "
            "مجاني لمعظم الاستخدامات مع خطط اشتراك للطلب الأثقل — وقريبًا على نظارات Meta AI. للمبدعين العرب في أوروبا: "
            "قناة خدمة «إعداد Muse بالعربية» قبل أن يشبع السوق الإنجليزي."
        ),
        "why": (
            "لماذا يهمّك: الجالية العربية في ألمانيا وفرنسا وهولندا تحتاج مساعدًا بلغتها؛ واتساب قناة مألوفة؛ "
            "الموافقة المسبقة تبني ثقة العملاء المحافظين؛ الاشتراك الاختياري يفتح دخلًا متكررًا لمن يُدرب الفرق."
        ),
        "caps": (
            "القدرات الأساسية: خطط متعددة الخطوات؛ مساحات مخصصة؛ واتساب والتطبيق؛ موافقة على الإجراءات؛ خصوصية معزولة؛ "
            "مجاني + اشتراك؛ iOS وAndroid وmuse.ai؛ نظارات لاحقًا."
        ),
        "creators": (
            "للمبدعين العرب: باقة «أسبوع Muse لرواد الأعمال» — سياسة موافقة + قوالب مساحات عربية + ربط تقويم وبريد "
            "بـ720–5760 دولار للعميل + 180–720 دولار/شهر للمتابعة يخدم مقاولين ومكاتب هجرة واستشارات صغيرة في الاتحاد الأوروبي."
        ),
        "money_title": "💡 كيف تربح من Muse EU Arabic؟",
        "money": [
            "<strong>إعداد حساب + 3 مساحات عربية + ورشة موافقة:</strong> 4–9 أيام — 720–5760 دولار/عميل.",
            "<strong>مراجعة أسبوعية وتحديث قوالب:</strong> — 180–720 دولار/عميل/شهر.",
            "<strong>حزمة 25 أمرًا جاهزًا لواتساب (مهام، تذكير، ملخص):</strong> — 58–232 دولار/حزمة.",
            "<strong>دورات «وكيل شخصي بلا مفاجآت» للعائلات العربية:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Meta", "Muse", "WhatsApp", "Agent", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Fluree Nakaya Arabic: نموذج تثبيت يربط العقود بالسجلات — بلا كلمات مُختلقة!",
        "lead": (
            "«الذكاء الاصطناعي يخترع اسم عميل في التقرير». في 1 ديسمبر 2026، طرحت <strong>Fluree</strong> في المعاينة "
            "<strong>Fluree Nakaya Arabic</strong> — نموذج تثبيت (grounding) مبني لمهمة واحدة: يقرأ المكالمات والبريد "
            "والعقود والدردشات، ويربط كل إشارة بالسجل الصحيح في كتالوج بياناتك وفق الأنطولوجيا التي تضعها، مع الاحتفاظ "
            "بالنص الحرفي الذي استقى منه كل حقيقة. Nakaya Large سجّل 92.4 في معيارهم من 121 مستندًا، بينما خمسة نماذج "
            "رائدة حصلت بين 82.4 و88.7؛ يقرأ المستند في ثانيتين إلى ست ثوانٍ بتكلفة أقل من سنتين، مقابل 15–27 ثانية "
            "وبـ6 سنتات إلى أكثر من دولار للنماذج العامة. النموذج «يقرأ ولا يكتب» — لا يولّد رموزًا حرة، فكل رابط يشير "
            "إلى سجل موجود. جرّبه مجانًا خلال المعاينة على fluree.ai/nakaya. للشركات العربية في القانون والعقارات "
            "والتأمين: Due diligence آلي بثقة أعلى."
        ),
        "why": (
            "لماذا يهمّك: الهلوسة تُكلف دعاوى وصفقات؛ الربط بالسجلات ضرورة امتثال؛ السرعة والسعر يجعلان قراءة «كل شيء» "
            "ممكنة؛ المعاينة المجانية تسمح بـPoC سريع قبل عقد سنوي."
        ),
        "caps": (
            "القدرات الأساسية: ربط بالأنطولوجيا؛ اقتباس حرفي؛ رسم بياني مترابط؛ Nakaya Large؛ معاينة مجانية بسقف رصيد؛ "
            "مقارنة أداء مع نماذج رائدة في اختبارات Fluree."
        ),
        "creators": (
            "للمبدعين العرب: استوديو «عقدك مربوط» — رفع عينات عقود عربية + خريطة حقول + تقرير أسبوع ربط "
            "بـ1100–8800 دولار للدفعة الأولى + 275–1100 دولار/شهر لصيانة الأنطولوجيا يخدم محامين ووسطاء عقار ومكاتب امتثال."
        ),
        "money_title": "💡 كيف تربح من Fluree Nakaya Arabic؟",
        "money": [
            "<strong>ورشة أنطولوجيا + PoC على 50 مستندًا + دليل تدقيق:</strong> 6–14 يومًا — 1100–8800 دولار/عميل.",
            "<strong>صيانة كتالوج ومراجعة جودة الربط:</strong> — 275–1100 دولار/عميل/شهر.",
            "<strong>حزمة قوالب حقول (عملاء، عقود، مطالبات):</strong> — 95–380 دولار/قطاع.",
            "<strong>تدريب «تثبيت بلا هلوسة» لفِرق البيانات:</strong> — 48–192 دولار/مقعد.",
        ],
        "tags": ["Fluree", "Nakaya", "Grounding", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Qwen4-35B-A3B Arabic: Qwen4 مفتوح — فيديو وصورة ومليون رمز على سيرفرك!",
        "lead": (
            "«نريد نموذجًا عربيًا قويًا بلا سحابة أمريكية إلزامية». بين 3 و7 ديسمبر 2026، نشر فريق <strong>Qwen</strong> "
            "من Alibaba وزن <strong>Qwen4-35B-A3B Arabic</strong> على Hugging Face بترخيص <strong>Apache-2.0</strong>: "
            "مزيج خبراء متعدد الوسائط بحوالي 35 مليار معامل رئيسي و3.8 مليار نشط لكل رمز، مع تضمينات n-gram ضخمة "
            "ونافذة سياق أصلية بلغة <strong>مليون رمز</strong> — نص وصورة وفيديو في دخل واحد. يختلف عن Qwen4-Max المغلق؛ "
            "هذا للمطورين الذين يستضيفون على GPU خاص أو يستخدمون Qwen Cloud API بأسعار منخفضة. للمؤسسات العربية في التعليم "
            "والإعلام والامتثال: تحليل مكتبات فيديو طويلة، فهرسة محتوى، ومساعد داخلي بلا تدريب على بياناتكم الخارجة. "
            "الخطوة التالية: ضبط LoRA عربي واختبار على عتادكم قبل الإنتاج."
        ),
        "why": (
            "لماذا يهمّك: Apache-2.0 يُسهّل المنتجات التجارية؛ السياق الطويل يقلّل التقطيع؛ الوسائط الثلاث تخدم منصات المحتوى؛ "
            "الاستضافة المحلية تُرضي سياسات الخصوصية الخليجية."
        ),
        "caps": (
            "القدرات الأساسية: MoE متعدد الوسائط؛ ~3.8B نشط/رمز؛ 1M سياق؛ Apache-2.0؛ نص/صورة/فيديو؛ API سحابي اختياري؛ "
            "تشغيل ذاتي على GPU."
        ),
        "creators": (
            "للمبدعين العرب: خدمة «نشر Qwen4 داخلي» — تقييم عتاد + نشر Docker + ضبط عربي خفيف + مراقبة تكلفة "
            "بـ1500–12000 دولار إعدادًا + 375–1500 دولار/شهر للتشغيل يخدم جامعات وقنوات إخبارية وشركات SaaS إقليمية."
        ),
        "money_title": "💡 كيف تربح من Qwen4-35B-A3B Arabic؟",
        "money": [
            "<strong>تقييم GPU + نشر + LoRA عربي أولي:</strong> 7–18 يومًا — 1500–12000 دولار/عميل.",
            "<strong>مراقبة أداء وتكلفة وتحديث وزن:</strong> — 375–1500 دولار/عميل/شهر.",
            "<strong>حزمة 10 وصفات استخدام (فيديو، RAG، دعم):</strong> — 88–352 دولار/حزمة.",
            "<strong>معسكر «أول مليون رمز عربي» للمهندسين:</strong> — 55–220 دولار/مقعد.",
        ],
        "tags": ["Qwen", "Alibaba", "Open Weights", "Multimodal", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Notion Notetaker Arabic: اجتماعك يُكتب ويُلخّص داخل Notion — بلا أداة ثانية!",
        "lead": (
            "«فريقنا يعيش في Notion لكن التفريغ في تطبيق آخر». في 7 ديسمبر 2026، أطلقت <strong>Notion</strong> "
            "<strong>Notion Notetaker Arabic</strong> للفرق التي تعتمد مساحة العمل نفسها: ينضم لاجتماعات "
            "<strong>Zoom</strong> و<strong>Google Meet</strong> (وما شابه)، يُنشئ نسخة مكتوبة، ملخصًا تنفيذيًا، "
            "وقائمة مهام قابلة للتعيين — كلها في صفحة Notion مرتبطة بالمشروع. لا حاجة لاشتراك تفريغ منفصل إذا كنتم "
            "أصلًا على خطة الفريق. للوكالات العربية وفرق المنتج عن بُعد: اجتماع عميل بالعربية يتحول فورًا إلى موجز "
            "للمدير التنفيذي ومهام للمصممين، مع أرشيف قابل للبحث. انتبهوا: دقة التعرف على اللهجات تختلف؛ راجعوا "
            "الملخص قبل إرساله للعميل؛ وفعّلوا سياسة حذف للتسجيلات الحساسة."
        ),
        "why": (
            "لماذا يهمّك: تقليل أدوات SaaS يوفر مال الفريق؛ الربط بالمشروع يقلّل فقدان السياق؛ الملخصات تسرّع المتابعة "
            "بعد الاجتماعات الليلية عبر المناطق الزمنية؛ فرصة استشارة سير عمل للشركات المتوسطة."
        ),
        "caps": (
            "القدرات الأساسية: انضمام اجتماع؛ تفريغ؛ ملخص؛ مهام؛ داخل Notion؛ Zoom وMeet؛ يتطلب خطة فريق؛ "
            "مراجعة بشرية موصى بها."
        ),
        "creators": (
            "للمبدعين العرب: عرض «Notion اجتماعات» — قالب صفحة عربية + قواعد تسمية + تدريب ساعة واحدة "
            "بـ480–3840 دولار للفرق 10–50 شخصًا + 120–480 دولار/شهر لضبط القوالب يخدم شركات تقنية ووكالات تسويق عن بُعد."
        ),
        "money_title": "💡 كيف تربح من Notion Notetaker Arabic؟",
        "money": [
            "<strong>إعداد مساحة + قوالب اجتماع عربية + تدريب:</strong> 3–7 أيام — 480–3840 دولار/فريق.",
            "<strong>مراجعة شهرية للقوالب وأتمتة المهام:</strong> — 120–480 دولار/فريق/شهر.",
            "<strong>حزمة 15 قالبًا (مبيعات، منتج، دعم):</strong> — 65–260 دولار/حزمة.",
            "<strong>ورش «اجتماعات بلا فوضى أرشيف»:</strong> — 35–140 دولار/مقعد.",
        ],
        "tags": ["Notion", "Notetaker", "Meetings", "Productivity", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Muse EU Arabic، Fluree Nakaya Arabic، "
        "Qwen4-35B-A3B Arabic، Notion Notetaker Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 7 ديسمبر 2026 | 4 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 7 ديسمبر 2026</span>
        <span>🌇 4 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 7 ديسمبر 2026 — 4 مساءً (UTC)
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