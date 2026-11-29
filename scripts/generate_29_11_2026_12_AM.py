#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 29-11-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "29-11-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Contentful AI 3 Arabic · Iterable AI Journeys 3 Arabic · "
    "Personio AI HR 3 Arabic · Navan AI Travel 3 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Contentful AI 3 Arabic، Iterable AI Journeys 3 Arabic، Personio AI HR 3 Arabic، Navan AI Travel 3 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 29 نوفمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية</span>
      <h1>من Contentful AI 3 Arabic الذي يُحوّل مستودع المحتوى إلى نصوص عربية جاهزة للنشر في كل قناة خلال دقائق، إلى Iterable AI Journeys 3 Arabic الذي يُصمّم رحلة ولاء لكل عميل قبل أن يفتح بريده صباحًا، ومن Personio AI HR 3 Arabic الذي يُجيب موظفك عن الإجازة والراتب والسياسات بلغة واضحة دون انتظار الموارد البشرية، إلى Navan AI Travel 3 Arabic الذي يُرتّب رحلة عمل كاملة بميزانية وامتثال واضحين — أربع قصص ليلية في 29 نوفمبر 2026 لروّاد الأعمال والوكالات الذين يريدون أدوات عالمية ودخلًا يُضيء الساعة الصفراء!</h1>
      <p class="hero-sub">ليلة المحتوى والولاء والموارد البشرية وسفر الأعمال: نصوصك تُنشر بسرعة، رسائلك تُخصّص بدقة، الموظفون يشعرون باهتمام حقيقي، والرحلات تُدار دون فوضى. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — أسلوب يأسرك من أول عنوان.</p>
      <div class="hero-meta">
        <span>📅 29 نوفمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Contentful AI 3 Arabic: المحتوى يتكاثر بذكاء — مقالات، بطاقات منتج، ورسائل موقع من مصدر واحد!</h2>
      <p class="article-lead">«فريقنا يكتب وصف المنتج خمس مرات — للموقع، للتطبيق، للبريد، لصفحة الهبوط، وللواتساب». في 29 نوفمبر 2026، أطلقت <strong>Contentful</strong> <strong>Contentful AI 3 Arabic</strong>: طبقة ذكاء فوق منصة المحتوى الرأسية تُحلّل بنية الحقول والعلامة والجمهور، تُولّد نصوصًا عربية مهنية من brief واحد مع ضبط الطول والنبرة، تُكيّف المقالة الطويلة لفقرة موجزة أو push أو إعلان مدفوع، تُترجم مع الحفاظ على المصطلحات التقنية المعتمدة، تُقترح عناوين ووصف SEO عربي، تتبع التغييرات في جدول نشر، تتكامل Figma وShopify وHubSpot، تُنبّه عند تعارض رسالة العلامة، وتُصدّر تقريرًا ليليًا عن المحتوى الجاهز للنشر — لمتاجر إلكترونية ووسائل إعلام رقمية وقطاع التعليم في MENA.</p>
      <p>المشكلة التي حلّتها: الإصدار 2 كان يُنتج فقرات عامة لا تحترم قوالب الحقول؛ الإصدار 3 يقرأ content model الخاص بك، يدعم RTL في كل نوع حقل، يميّز بين لهجة تسويقية ونبرة دعم، يقترح وسومًا وتصنيفات عربية، يحفظ سجل الموافقات، مسار شركاء Contentful للوكالات، وتدريب على حوكمة المحتوى المولّد بالذكاء الاصطناعي.</p>
      <p>القدرات الأساسية: توليد عربي متعدد القنوات؛ SEO؛ تكيف النبرة؛ نشر وجدولة؛ تكامل تجارة وتسويق.</p>
      <p>للمبدعين العرب: استوديو «محتوى بلا تكرار» — من يُبني نماذج محتوى + قوالب AI لـ3–8 عملاء بـ1120–9400 دولار إعدادًا + 280–1120 دولار/شهر للتحسين يخدم علامات تنفق أسابيع على إعادة الصياغة اليدوية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Contentful AI 3 Arabic؟</h3>
        <ul>
          <li><strong>هيكلة content model + قوالب AI + تدريب الفريق:</strong> 7–16 يومًا — 1120–9400 دولار/عميل.</li>
          <li><strong>مراجعة جودة النصوص وتحديث tone of voice شهريًا:</strong> — 280–1120 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 قالب عربي (منتج، مقال، بريد، إعلان، مساعدة):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «إدارة محتوى ذكية بالعربية مع Contentful»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Contentful</span>
        <span class="tag">CMS</span>
        <span class="tag">Content</span>
        <span class="tag">RTL</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Iterable AI Journeys 3 Arabic: رحلة واحدة لكل عميل — توقيت، قناة، وعرض قبل الفجر!</h2>
      <p class="article-lead">«أرسلنا حملة واحدة لثلاثة ملايين مشترك — وارتفع الإلغاء في الكويت بينما بقي الأداء جيدًا في المغرب». في 29 نوفمبر 2026، أطلقت <strong>Iterable</strong> <strong>Iterable AI Journeys 3 Arabic</strong>: محرك رحلات تسويقية يُحلّل سلوك الشراء والتطبيق والبريد وSMS وpush، يُختار أفضل قناة ووقت لكل مستخدم، يُكتب نصوصًا بالفصحى أو بأسلوب مهني خفيف حسب إعدادات العلامة، يُقترح عروض ترقية واسترداد قبل الإلغاء، يُختبر عناوين ليلية مناسبة للعطل المحلية، يتكامل Shopify وSegment وSnowflake، يُنبّه عند تراجع شريحة محددة، ويُصدّر ملخص رحلات الليل للمسوّق — لتطبيقات الولاء والتجارة الإلكترونية والخدمات المالية في المنطقة.</p>
      <p>المشكلة التي حلّتها: Journeys 2 كان يخلط اللهجات في رسالة واحدة؛ الإصدار 3 يثبت persona لكل cohort، يحترم ساعات هدوء الإرسال، يدعم محتوى RTL في كل قناة، يقترح مسارات جاهزة (تفعيل، سلة مهجورة، VIP، إعادة تفعيل)، مسار شركاء Iterable للوكالات، وتدريب على قراءة الأثر الحقيقي لا مؤشرات سطحية.</p>
      <p>القدرات الأساسية: تخصيص عربي؛ اختيار قناة؛ رحلات ذكية؛ تنبيهات أداء؛ تكامل بيانات.</p>
      <p>للمبدعين العرب: مكتب «lifecycle ذكي» — من يُفعّل Journeys لمتجر أو تطبيق بـ1480–12400 دولار إعدادًا + 370–1480 دولار/شهر للتحسين يخدم علامات تدفع إعلانات دون مسار ولاء منظم.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Iterable AI Journeys 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط بيانات + رحلات + اختبار A/B عربي:</strong> 9–17 يومًا — 1480–12400 دولار/عميل.</li>
          <li><strong>مراجعة أداء وتحديث نصوص القنوات شهريًا:</strong> — 370–1480 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 رحلات جاهزة (تفعيل، شراء، VIP، إعادة تفعيل):</strong> — 84–336 دولار/حزمة.</li>
          <li><strong>ورش «تسويق lifecycle بالعربية مع Iterable»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Iterable</span>
        <span class="tag">Marketing</span>
        <span class="tag">Journeys</span>
        <span class="tag">Personalization</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Personio AI HR 3 Arabic: الموارد البشرية تُجيب فورًا — إجازات، سياسات، وonboarding بلغة الموظف!</h2>
      <p class="article-lead">«موظف جديد سأل عن سياسة العمل عن بُعد الساعة الحادية عشرة ليلًا — ولم يجد إجابة حتى صباح الثلاثاء». في 29 نوفمبر 2026، أطلقت <strong>Personio</strong> <strong>Personio AI HR 3 Arabic</strong>: مساعد ذكي داخل نظام الموارد البشرية يفهم أسئلة الإجازات والرواتب والمزايا والسياسات الداخلية، يُجيب من دليل الموظف وعقود العمل المعتمدة بالفصحى الواضحة، يُوجّه طلبات الإجازة والتصاريح ضمن صلاحيات محددة، يُلخّص onboarding للموظف الجديد بخطوات يومية، يتكامل Slack وMicrosoft Teams والبريد، يحترم خصوصية البيانات وسياسات الاحتفاظ، يُقيس أي سؤال يتكرر وأي إجراء يحتاج توضيحًا، ويُرسل تقريرًا ليليًا لرئيس الموارد البشرية — لشركات 50–2000 موظف في الخليج ومصر والأردن.</p>
      <p>المشكلة التي حلّتها: HR 2 كان يُجيب بشكل عام دون ربط بسجل الموظف؛ الإصدار 3 يربط كل رد برصيد الإجازة والدرجة الوظيفية، يدعم نماذج عمل هجين ومكاتب متعددة، يُنبّه عند سؤال يتطلّب موافقة قانونية، مسار شركاء Personio MENA، وتدريب على حدود المساعد في القطاعات المنظّمة.</p>
      <p>القدرات الأساسية: إجابات عربية؛ طلبات مؤتمتة؛ onboarding ذكي؛ تكامل تواصل؛ تقارير ليلية.</p>
      <p>للمبدعين العرب: باقة «موارد بشرية ذكية» — من يُفعّل Personio AI لـ4–10 شركات بـ920–7200 دولار إعدادًا + 230–920 دولار/شهر لكل عميل يبني دخلًا متكررًا مع فرق تغرق في أسئلة متكررة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Personio AI HR 3 Arabic؟</h3>
        <ul>
          <li><strong>دليل موظف + تدفقات طلبات + تدريب المدراء:</strong> 6–14 يومًا — 920–7200 دولار/عميل.</li>
          <li><strong>مراجعة أسئلة متكررة وتحسين الردود شهريًا:</strong> — 230–920 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 سيناريو حوار (إجازة، راتب، تأمين، عمل عن بُعد):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «تجربة موظف ذكية بالعربية مع Personio»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Personio</span>
        <span class="tag">HR</span>
        <span class="tag">Employees</span>
        <span class="tag">Policies</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Navan AI Travel 3 Arabic: رحلة عمل تُحجز وحدها — تذاكر، فنادق، وميزانية بامتثال واضح!</h2>
      <p class="article-lead">«مدير المبيعات احتاج حجزًا عاجلًا لدبي — وتأخّرت الموافقة لأن السياسة غير واضحة والأسعار تتغيّر كل ساعة». في 29 نوفمبر 2026، أطلقت <strong>Navan</strong> <strong>Navan AI Travel 3 Arabic</strong>: منصة سفر أعمال ذكية تفهم طلب الرحلة بالعربية أو الإنجليزية، تُقترح رحلات جوية وفنادق ضمن سياسة الشركة وميزانية القسم، تُحجز وتُصدر فاتورة موحّدة، تُرسل تنبيهات تأخير وبوابة مغادرة بالفصحى، تتكامل ERP وExpense وSlack، تحترم حدود السفر حسب الدرجة الوظيفية والوجهة، تُقارن أسعارًا لحظيًا وتُنبّه عند تجاوز السقف، وتُصدّر ملخص مصروفات الرحلة ليلًا للمالية — لشركات تقنية واستشارات وتوزيع في MENA.</p>
      <p>المشكلة التي حلّتها: Travel 2 كان يعرض خيارات بلا سياق سياسة؛ الإصدار 3 يقرأ قواعد الامتثال المحلية، يدعم فواتير ضريبية عربية شائعة، يُقترح بدائل أرخص بنفس التوقيت، مسار شركاء Navan للمؤسسات، وتدريب على حوكمة حجوزات الفريق الميداني.</p>
      <p>القدرات الأساسية: حجز ذكي عربي؛ امتثال ميزاني؛ تنبيهات رحلة؛ تكامل مالية؛ تقارير مصروفات.</p>
      <p>للمبدعين العرب: مكتب «سفر مؤسسي ذكي» — من يُفعّل Navan لشركة 80–800 مسافر سنويًا بـ1340–11200 دولار إعدادًا + 335–1340 دولار/شهر للدعم يخدم مؤسسات تخسر ساعات على حجوزات متفرقة وموافقات يدوية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Navan AI Travel 3 Arabic؟</h3>
        <ul>
          <li><strong>سياسات سفر + ربط ERP + تدريب المسافرين:</strong> 8–16 يومًا — 1340–11200 دولار/عميل.</li>
          <li><strong>مراجعة تجاوزات الميزانية وتحسين القواعد شهريًا:</strong> — 335–1340 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قوالب طلب رحلة عربية (مبيعات، تدريب، مؤتمر):</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «إدارة سفر أعمال بالعربية مع Navan»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Navan</span>
        <span class="tag">Travel</span>
        <span class="tag">Expense</span>
        <span class="tag">Compliance</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 29-11-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="29-11-2026 -- 12-AM.html">
          📰 29 نوفمبر 2026 — 12 منتصف الليل (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "29-11-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/29-11-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/29-11-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if new in line:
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
        "dolار",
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
    ]
    for pat in bad_patterns:
        if pat in text:
            raise SystemExit(f"ERROR: mixed-script typo found: {pat}")
    if re.search(r"[yY][\u064B-\u0652\u0670]", text):
        raise SystemExit("ERROR: Latin y with Arabic diacritic found")
    if "\u00fc" in text or "yü" in text:
        raise SystemExit("ERROR: Latin ü found — use Arabic يُ")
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