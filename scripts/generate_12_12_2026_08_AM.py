#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 338-12-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 338
FILE_STEM = f"{EDITION_NUM}-12-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Anaplan CoModeler Arabic · Salesforce Agentforce 360 AWS Arabic · "
    "ThoughtSpot Spotter Agents Arabic · ChatGPT Images GPT Image 1.5 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Anaplan CoModeler Arabic الذي يحوّل جملة عربية إلى نموذج تخطيط حيّ في دقائق "
    "مع وكلاء مالية ومبيعات وسلسلة توريد وقوى عاملة، إلى Salesforce Agentforce 360 "
    "for AWS Arabic الذي يشغّل الوكلاء على بنية AWS وAmazon Bedrock بفوترة موحّدة "
    "من Marketplace، ومن ThoughtSpot Spotter Agents Arabic الذي يُنسّق أربعة وكلاء "
    "تحليلات — نمذجة ولوحات وكود وذكاء مركزي — كفريق واحد، إلى ChatGPT Images "
    "GPT Image 1.5 Arabic الذي يُحوّل هاتفك إلى استوديو تعديل صور دقيق بسرعة أربعة "
    "أضعاف — أربع قصص صباحية في 12 ديسمبر 2026 لمن يريد دخلًا من التخطيط "
    "المؤسسي والوكلاء الموثوقة والتحليلات الذاتية والإبداع البصري!"
)

HERO_SUB = (
    "صباح صنّاع القرار والمستشارين: النماذج المالية لم تعد أسابيع انتظار، والوكلاء "
    "أصبحت مشتريات سحابية قابلة للتدقيق، والتحليلات تخرج من لوحات ثابتة إلى فرق "
    "ذكاء مستقلة، والصور أصبحت منتجًا تبيعه للعلامات والمتاجر. أربع أخبار عالمية "
    "مع صندوق ذهبي لكل خبر — لغة عربية تُشعل الفضول من العنوان، وخطط ربح يمكن "
    "عرضها على عميلك قبل ظهر اليوم."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Anaplan CoModeler Arabic: وكلاء تخطيط بالأدوار — جملة طبيعية "
            "تصبح نموذجًا وحسابات وحوكمة شفافة في دقائق!"
        ),
        "lead": (
            "«نموذج الميزانية يحتاج أسبوعين والسوق تغيّر قبل أن نُنهي الخلية الأخيرة». "
            "في 9 ديسمبر 2025، أعلنت <strong>Anaplan</strong> عن حزمة جديدة من "
            "<strong>Anaplan CoModeler Arabic</strong> ووكلاء ذكاء اصطناعي مبنية على "
            "الأدوار لتضمين الذكاء في التخطيط والسيناريوهات عبر المنظمة. "
            "<strong>CoModeler</strong> وكيل يبني النماذج ويوسّعها ويُحسّنها من "
            "طلبات اللغة الطبيعية: منطق وحسابات وهياكل في دقائق بدل أيام، مع "
            "أفضل ممارسات مدمجة وتكيّف حسب القطاع والوظيفة. أربعة وكلاء إضافيون "
            "متاحون للعملاء: <strong>Finance Analyst</strong> لمراقبة الأداء "
            "وأتمتة إقفال الشهر، <strong>Supply Chain Analyst</strong> للمخاطر "
            "والسيناريوهات، <strong>Sales Analyst</strong> لإدارة الإيرادات، و"
            "<strong>Workforce Analyst</strong> لتخطيط القوى العاملة — يُحلّلون "
            "البيانات، يولّدون تقارير وسردًا، يوصون بإجراءات، وينفّذون تغييرات "
            "معتمدة مثل إعادة تخصيص الموارد مع توثيق كل خطوة للحوكمة."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع التخطيط لمجموعات عربية في تجزئة وطاقة واتصالات؛ "
            "يقلّل اعتماد الشركات على استشاريين خارجيين لكل تعديل نموذج؛ فرصة "
            "شركاء Anaplan لبيع حزم قطاعية؛ يدعم قرارات لحظية عند تقلّبات العملة "
            "والأسعار؛ مناسب لمكاتب CFO التي تريد سيناريوهات «ماذا لو» بلا جحيم "
            "جداول Excel."
        ),
        "caps": (
            "القدرات الأساسية: CoModeler؛ وكلاء بالأدوار؛ لغة طبيعية؛ سيناريوهات "
            "فورية؛ Finance/Supply/Sales/Workforce Analyst؛ تقارير تلقائية؛ تنفيذ "
            "معتمد؛ توثيق الحوكمة؛ GA تدريجي Q1 2026."
        ),
        "creators": (
            "للمبدعين العرب: باقة «ثلاثة سيناريوهات مالية» — نموذج أساس + CoModeler "
            "+ تدريب CFO بـ820–6560 دولار + 205–820 دولار/شهر لمراجعة السيناريوهات "
            "يخدم شركات قائمة في الخليج ومصر وشمال أفريقيا."
        ),
        "money_title": "💡 كيف تربح من Anaplan CoModeler Arabic؟",
        "money": [
            "<strong>ورشة نمذجة + 5 سيناريوهات جاهزة + تدريب:</strong> 12–22 يومًا — 820–6560 دولار/عميل.",
            "<strong>مراجعة نماذج وتحديث افتراضات شهريًا:</strong> — 205–820 دولار/عميل/شهر.",
            "<strong>قالب تخطيط مالي قطاعي (تجزئة، اتصالات، طاقة):</strong> — 60–240 دولار/قالب.",
            "<strong>ندوة «من Excel إلى وكلاء التخطيط»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Anaplan", "CoModeler", "Planning Agents", "Scenario", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Salesforce Agentforce 360 for AWS Arabic: وكلاء المؤسسة على AWS "
            "— Bedrock وAtlas Reasoning وسجل تدقيق لكل قرار!"
        ),
        "lead": (
            "«الوكيل يعمل لكن المشتريات والأمن والنماذج في ثلاث دوائر منفصلة». "
            "في 3 ديسمبر 2025، أعلنت <strong>Salesforce</strong> بالتعاون مع "
            "<strong>AWS</strong> عن <strong>Salesforce Agentforce 360 for AWS "
            "Arabic</strong>: عرض مشترك يعمل بالكامل على بنية AWS ويمنح "
            "الوصول إلى نماذج أساسية عبر <strong>Amazon Bedrock</strong>. "
            "متاح حصريًا في <strong>AWS Marketplace</strong> في أوائل 2026 "
            "لتبسيط الشراء والفوترة وتوفير التكاليف. محرك "
            "<strong>Atlas Reasoning</strong> يوفّر شفافية في كيفية تفكير الوكيل "
            "وتخطيطه وتنفيذه — مع إمكانية تشغيله على نماذج مثل Claude على "
            "Bedrock، ما يولّد أثرًا تدقيقيًا غير قابل للتغيير لكل إجراء، "
            "أمرًا حاسمًا للبنوك والاتصالات والجهات المنظّمة في المنطقة العربية "
            "التي تريد وكلاء مبيعات وخدمة دون نقل البيانات الحساسة عشوائيًا."
        ),
        "why": (
            "لماذا يهمّك: يختصر مسار الثقة للوكلاء في قطاعات منظّمة؛ يدمج "
            "مشتريات الذكاء الاصطناعي مع فوترة السحابة المألوفة؛ فرصة شركاء "
            "Salesforce وAWS لبيع نشر موحّد؛ يقلّل زمن القيمة لمشاريع خدمة "
            "العملاء؛ يكمّل استثمارات الشركات القائمة في CRM على AWS."
        ),
        "caps": (
            "القدرات الأساسية: Agentforce 360؛ AWS؛ Amazon Bedrock؛ Marketplace؛ "
            "Atlas Reasoning؛ Claude على Bedrock؛ تدقيق؛ حوكمة؛ Prompt Builder؛ "
            "فوترة موحّدة؛ قطاعات منظّمة."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «وكيل خدمة عملاء على Bedrock» — تصميم + "
            "اختبار قبول + تدريب 780–6240 دولار + 195–780 دولار/شهر للمراقبة "
            "يخدم بنوك وفينتك في الإمارات والسعودية."
        ),
        "money_title": "💡 كيف تربح من Salesforce Agentforce 360 for AWS Arabic؟",
        "money": [
            "<strong>نشر Agentforce + Bedrock + مسار تدقيق:</strong> 14–26 يومًا — 780–6240 دولار/عميل.",
            "<strong>مراجعة سجلات reasoning وتحديث السياسات شهريًا:</strong> — 195–780 دولار/عميل/شهر.",
            "<strong>حزمة 6 وكلاء جاهزة (مبيعات، دعم، موارد بشرية):</strong> — 58–232 دولار/حزمة.",
            "<strong>ورشة «شراء الوكلاء من Marketplace»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Salesforce", "Agentforce", "AWS", "Bedrock", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "ThoughtSpot Spotter Agents Arabic: فريق أربعة وكلاء تحليلات — "
            "نماذج ولوحات وكود وذكاء مركزي يعمل كأنه قسم بيانات كامل!"
        ),
        "lead": (
            "«سؤال واحد يمرّ بمهندس بيانات ومحلل ومبرمج قبل أن يصل للمدير». "
            "في 10 ديسمبر 2025، أعلنت <strong>ThoughtSpot</strong> عن مجموعة "
            "<strong>ThoughtSpot Spotter Agents Arabic</strong> كمنصة تحليلات "
            "وكيلية موحّدة: <strong>SpotterViz</strong> لإنشاء اللوحات الحية "
            "باللغة الطبيعية، <strong>SpotterModel</strong> لبناء النماذج "
            "الدلالية على Snowflake وDatabricks وdbt، <strong>SpotterCode</strong> "
            "لتسريع التضمين في Cursor وVS Code وCopilot، و<strong>Spotter 3</strong> "
            "المحرك المركزي الذي يدمج بيانات منظّمة وغير منظّمة من Slack و"
            "Salesforce ويُقيّم إجاباته ذاتيًا قبل التوصية. الهدف: تقليل الاعتماد "
            "على فرق البيانات للأسئلة المعقّدة وتسريع عائد استثمار الذكاء "
            "الاصطناعي في المؤسسة العربية التي تملك مستودعات بيانات لكن لا "
            "تملك وقتًا لبناء لوحة لكل سؤال تنفيذي."
        ),
        "why": (
            "لماذا يهمّك: يربط التحليلات من النمذجة إلى العرض دون أدوات متفرقة؛ "
            "يمكّن التضمين السريع للتحليلات في منتجات عربية؛ يقلّل فجوة بين "
            "«ذكاء اصطناعي» و«أرقام موثوقة» عبر التحقق الذاتي؛ فرصة شركاء "
            "بيانات لبيع فرق وكلاء جاهزة؛ مناسب لشركات تجارة إلكترونية ولوجستيات "
            "تعتمد KPIs لحظية."
        ),
        "caps": (
            "القدرات الأساسية: SpotterViz؛ SpotterModel؛ SpotterCode؛ Spotter 3؛ "
            "Liveboards؛ dbt/Snowflake/Databricks؛ تضمين SDK؛ بيانات غير منظّمة؛ "
            "تحقق ذاتي؛ Python؛ تنبؤ؛ Agentic Analytics."
        ),
        "creators": (
            "للمبدعين العرب: عرض «أسبوع Spotter» — نموذج دلالي + لوحة تنفيذية + "
            "تضمين في التطبيق بـ760–6080 دولار + 190–760 دولار/شهر لصيانة "
            "النماذج يخدم شركات SaaS ومتاجر في المنطقة."
        ),
        "money_title": "💡 كيف تربح من ThoughtSpot Spotter Agents Arabic؟",
        "money": [
            "<strong>نشر SpotterModel + SpotterViz + لوحات تنفيذية:</strong> 10–20 يومًا — 760–6080 دولار/عميل.",
            "<strong>صيانة النماذج الدلالية ومطالبات Spotter شهريًا:</strong> — 190–760 دولار/عميل/شهر.",
            "<strong>قوالب تضمين SpotterCode لفرق المنتج:</strong> — 52–208 دولار/قالب.",
            "<strong>دورة «تحليلات وكيلية للمديرين»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["ThoughtSpot", "Spotter", "BI Agents", "Analytics", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "ChatGPT Images GPT Image 1.5 Arabic: استوديو صور في جيبك — "
            "تعديلات دقيقة تحافظ على الوجه والإضاءة وأسرع بأربعة أضعاف!"
        ),
        "lead": (
            "«العميل يريد تغيير لون المنتج في الصورة دون أن يبدو وجه العارض "
            "مختلفًا». في 16 ديسمبر 2025، أطلقت <strong>OpenAI</strong> نسخة "
            "جديدة من <strong>ChatGPT Images GPT Image 1.5 Arabic</strong> "
            "بنموذج توليد صور رائد: تعديلات أدق تحافظ على الإضاءة والتكوين "
            "ومظهر الأشخاص عبر الجلسات، وتوليد أسرع حتى أربعة أضعاف، مع "
            "تجربة <strong>Images</strong> مخصصة في الشريط الجانبي للتطبيق "
            "والويب لتجربة أفكار بصريّة بسرعة. للمطوّرين، "
            "<strong>GPT Image 1.5</strong> في API بنفس القدرات مع تخفيض "
            "أسعار المدخلات والمخرجات بنحو 20٪ مقارنة بالجيل السابق — فرصة "
            "للوكالات العربية ومتاجر التجارة الإلكترونية لبيع حزم «تجربة "
            "افتراضية» و«كتالوجات مُعاد لمسها» دون استوديو تصوير في كل موسم."
        ),
        "why": (
            "لماذا يهمّك: يفتح دخلًا سريعًا من الخدمات البصرية دون معدات؛ مناسب "
            "لتجار أزياء وعطور ومستحضرات في السوق العربي؛ يقلّل تكلفة الإعلانات "
            "المحلية عبر تكرار سريع؛ يمكن دمجه في تطبيقات عبر API؛ يخدم صناع "
            "محتوى على إنستغرام وتيك توك."
        ),
        "caps": (
            "القدرات الأساسية: ChatGPT Images؛ GPT Image 1.5؛ تعديل دقيق؛ حفظ "
            "التفاصيل؛ سرعة 4x؛ واجهة Images؛ API أرخص 20٪؛ فلاتر وتجربة ملابس؛ "
            "متعدد اللغات؛ Creative studio."
        ),
        "creators": (
            "للمبدعين العرب: اشتراك «استوديو صور ذكي» — 50 قالب تعديل + سير عمل "
            "للعملاء + تدريب فرقة تسويق بـ540–4320 دولار + 135–540 دولار/شهر "
            "لتحديث القوالب يخدم علامات تجزئة في دبي والقاهرة والرياض."
        ),
        "money_title": "💡 كيف تربح من ChatGPT Images GPT Image 1.5 Arabic؟",
        "money": [
            "<strong>باقة 40 قالب تعديل منتج + دليل استخدام:</strong> 5–12 يومًا — 540–4320 دولار/عميل.",
            "<strong>تحديث قوالب موسمية و A/B للإعلانات شهريًا:</strong> — 135–540 دولار/عميل/شهر.",
            "<strong>ورشة «تصوير إعلاني بلا استوديو»:</strong> — 35–140 دولار/مقعد.",
            "<strong>تكامل API صور في متجر إلكتروني (MVP):</strong> — 48–192 دولار/مشروع صغير.",
        ],
        "tags": ["OpenAI", "ChatGPT Images", "GPT Image 1.5", "Creative", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Anaplan CoModeler Arabic، "
        "Salesforce Agentforce 360 for AWS Arabic، ThoughtSpot Spotter Agents Arabic، "
        "ChatGPT Images GPT Image 1.5 Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 12 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 12 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 12 ديسمبر 2026 — 8 صباحًا (UTC)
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