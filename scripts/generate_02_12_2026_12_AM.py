#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 02-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "02-12-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Workspace Studio Arabic · Claude Managed Agents Bedrock Arabic · "
    "AWS Context Arabic · AWS Continuum for Agents Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Google Workspace Studio Arabic، Claude Managed Agents Bedrock Arabic، AWS Context Arabic، AWS Continuum for Agents Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 2 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية</span>
      <h1>من Google Workspace Studio Arabic الذي يُحوّل موظفك إلى صانع وكلاء دون سطر كود، إلى Claude Managed Agents Bedrock Arabic الذي يُشغّل مهامًا طويلة داخل حساب AWS الذي تثق به، ومن AWS Context Arabic الذي يُعلّم كل وكيل معنى أرقامك وقوانين شركتك، إلى AWS Continuum for Agents Arabic الذي يكشف الوكلاء المخفية عبر السحابات الثلاث قبل أن تصبح ثغرة — أربع قصص ليلية في 2 ديسمبر 2026 لمن يريد دخلًا مبنيًا على مكاتب ذكية وسياق موثوق ورؤية أمنية!</h1>
      <p class="hero-sub">ليلة البناء والسياق والحوكمة: أتمتة يومية في Gmail وDrive، مهام مستقلة محمية بـ IAM، إجابات مرتبطة بمصدرها، وجرد للوكلاء بلا تسجيل يدوي. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 2 ديسمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Google Workspace Studio Arabic: وكلاؤك في الدقيقة نفسها — Gmail وDrive وChat يفهمون سياسة شركتك!</h2>
      <p class="article-lead">«كل فريق يريد أتمتة مختلفة ولا يوجد مهندس لكتابة السكربتات». في أواخر 2025 وإطلاقًا عالميًا مستمرًا في 2026، أتاحت <strong>Google</strong> <strong>Google Workspace Studio Arabic</strong> لبناء وإدارة ومشاركة وكلاء الذكاء الاصطناعي داخل Workspace: إنشاء وكيل في دقائق بلا برمجة، استغلال قدرات Gemini للتفكير والتكيّف مع معلومات جديدة، ربط Gmail وDrive وChat لفهم سياق العمل الكامل، توليد محتوى بأسلوب شركتك وسياساتها، متابعة نشاط الوكيل من اللوحات الجانبية، وربط خطوات جاهزة مع Asana وJira وMailchimp وSalesforce، مع خطوات مخصصة عبر Apps Script وربط وكلاء ADK ونماذج Vertex الداخلية — لفِرق التسويق والموارد البشرية والمبيعات في العالم العربي التي تريد أتمتة يومية دون مغادرة أدواتها.</p>
      <p>المشكلة التي حلّتها: الأتمتة التقليدية rigid؛ وكلاء Studio يُنجزون تحليل مشاعر وتوليد محتوى وأولويات ذكية وإشعارات مخصصة؛ الإتاحة العامة تُسرّع التبني المؤسسي؛ ومسار شركاء Google لتدريب العربية على تصميم وكلاء آمنة لا تتجاوز صلاحيات المستخدم.</p>
      <p>القدرات الأساسية: بناء بلا كود؛ تكامل Workspace؛ امتدادات مؤسسية؛ Apps Script؛ Gemini متعدد الوسائط.</p>
      <p>للمبدعين العرب: استوديو «وكلاء مكتبية» — من يُصمّم 5–12 وكيلًا لشركة 50–500 موظفًا بـ1200–9800 دولار إعدادًا + 280–1120 دولار/شهر للصيانة يخدم مؤسسات تغرق في بريد وتقارير يدوية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google Workspace Studio Arabic؟</h3>
        <ul>
          <li><strong>اكتشاف مهام + بناء وكلاء + تدريب فرق:</strong> 8–20 يومًا — 1200–9800 دولار/عميل.</li>
          <li><strong>مراجعة نشاط الوكلاء وتحسين المسارات شهريًا:</strong> — 280–1120 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 وكلاء جاهزة (تقارير، onboarding، متابعة leads):</strong> — 75–300 دولار/حزمة.</li>
          <li><strong>ورش «وكلاء Workspace بالعربية»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Workspace</span>
        <span class="tag">Gemini</span>
        <span class="tag">No-Code</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Claude Managed Agents Bedrock Arabic: مهام ليلية طويلة — والبيانات لا تغادر AWS!</h2>
      <p class="article-lead">«نريد Claude يخطط ويكتب كودًا ويستدعي أدواتنا — لكن إدارة البنية تقتل الفكرة». في 1 ديسمبر 2026، أطلقت <strong>AWS</strong> مع <strong>Anthropic</strong> المعاينة العامة لـ <strong>Claude Managed Agents Bedrock Arabic</strong>: خدمة مُدارة بالكامل تشغّل وكلاء Claude داخل بيئة AWS التي تثق بها، مع ضبط مخصص لاستدعاءات الأدوات والسياق وإعادة المحاولة، وكلاء مستقلون طويلو الأمد يخططون ويكتبون كودًا وينفذونه ويتعاملون مع مهام متعددة الخطوات، مع بقاء مدخلات ومخرجات الوكيل داخل AWS وحوكمة عبر IAM المألوف، وتشفير للبيانات الساكنة وأدوات تعمل في حسابك، وتتبع عبر CloudTrail وCloudWatch — لتحديث أنظمة قديمة، إدارة حوادث أمنية، تجارب بحثية، وجمع أدلة تدقيق في 14 منطقة AWS حول العالم.</p>
      <p>المشكلة التي حلّتها: تشغيل وكلاء Claude ذاتيًا معقد؛ الخدمة المُدارة تزيل العبء التشغيلي؛ لا رسوم إضافية على الخدمة نفسها — تدفع للنماذج وموارد AWS فقط؛ مناسب للبنوك والحكومات العربية التي تطلب بقاء البيانات داخل السحابة المعتمدة.</p>
      <p>القدرات الأساسية: Claude مُدار؛ مهام طويلة؛ IAM وCloudTrail؛ 14 منطقة؛ بدون رسوم خدمة إضافية.</p>
      <p>للمبدعين العرب: مكتب «وكلاء Claude مؤسسية» — من يُعرّف 2–5 وكلاء إنتاج لعميل منظم بـ2100–17500 دولار إعدادًا + 525–2100 دولار/شهر للمراجعة يبيع أتمتة عميقة بضمانات امتثال.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Claude Managed Agents Bedrock Arabic؟</h3>
        <ul>
          <li><strong>تصميم وكلاء + IAM + مراقبة + تدريب:</strong> 12–26 يومًا — 2100–17500 دولار/عميل.</li>
          <li><strong>مراجعة جلسات الوكيل وضبط الأدوات شهريًا:</strong> — 525–2100 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب (تدقيق، حوادث، ترحيل كود):</strong> — 88–352 دولار/حزمة.</li>
          <li><strong>ورش «Claude المُدار على Bedrock بالعربية»:</strong> — 62–248 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Claude</span>
        <span class="tag">Bedrock</span>
        <span class="tag">IAM</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>AWS Context Arabic: كل وكيل يفهم أرقامك — وكل إجابة تُظهر مصدرها!</h2>
      <p class="article-lead">«الوكيل أجاب رقمًا خاطئًا لأنه لا يعرف كيف نُحسب الإيراد المعترف به». في 1 ديسمبر 2026، أعلنت <strong>Amazon Web Services</strong> الإتاحة العامة لـ <strong>AWS Context Arabic</strong>: خدمة تمنح وكلاءك فهمًا مشتركًا لكيفية عمل أعمالك عبر ربط Glue وS3 وRedshift وAurora وRDS وDynamoDB وSharePoint وGoogle Drive وConfluence وSalesforce وغيرها، وبناء رسم بياني للسياق يعرّف المصطلحات وطريقة حساب الأرقام والقواعد المطبقة، مع اتصال أي وكيل عبر أدوات MCP للبحث والاسترجاع والاستعلام المباشر — متوافق مع Bedrock AgentCore وQuick وStrands وClaude Code وKiro، مع سياسات مراجعة بشرية لتحسين الجودة، وصلاحيات وفق ما يُسمح للمستخدم برؤيته، وإظهار المصادر في كل إجابة لفرق التدقيق — في مناطق Virginia وOregon وIreland.</p>
      <p>المشكلة التي حلّتها: كل وكيل يُعيد بناء معنى البيانات؛ Context يُوحّد القاموس والأمثلة وتعليمات الاسترجاع؛ تحسين مستمر بتغذية راجعة من الوكلاء؛ معاينات للأنطولوجيا وDatabricks وSnowflake لفرق البيانات العربية الكبيرة.</p>
      <p>القدرات الأساسية: رسم سياق؛ MCP؛ مراجعة بشرية؛ تتبع مصادر؛ تكامل تحليلات.</p>
      <p>للمبدعين العرب: استشارة «ذاكرة مؤسسية للوكلاء» — من يُبني رسم سياق لعميل 3–8 مصادر بيانات بـ1850–15200 دولار إعدادًا + 460–1840 دولار/شهر للتنقيح يخدم شركات تبيع تقاريرًا تنفيذية بالعربية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS Context Arabic؟</h3>
        <ul>
          <li><strong>ربط مصادر + قاموس + اختبارات جودة + MCP:</strong> 10–24 يومًا — 1850–15200 دولار/عميل.</li>
          <li><strong>تنقيح السياق ومراجعة الإجابات شهريًا:</strong> — 460–1840 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 مصطلح ومثال استعلام جاهز:</strong> — 82–328 دولار/حزمة.</li>
          <li><strong>ورش «سياق AWS للوكلاء بالعربية»:</strong> — 54–216 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Context</span>
        <span class="tag">MCP</span>
        <span class="tag">Governance</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>AWS Continuum for Agents Arabic: اكتشف الوكلاء المخفية — AWS وAzure وGoogle معًا!</h2>
      <p class="article-lead">«لا أحد يعرف كم وكيلًا يعمل في السحابة — وبعضها يصل لبيانات حساسة بلا تسجيل». في 1 ديسمبر 2026، أعلنت <strong>AWS</strong> المعاينة المقيّدة لـ <strong>AWS Continuum for Agents Arabic</strong>: قدرة ضمن Continuum تكتشف الوكلاء العاملين عبر AWS وMicrosoft Azure وGoogle Cloud، بما فيها وكلاء الظل دون علامات أو تسجيل من المطورين، وتُعلِم عندما تتجاوز الصلاحيات المهمة المقصودة؛ مع جرد محدّث يُظهر الهوية والصلاحيات والنماذج والأدوات مع الأدلة، وعلى AWS نشر وكلاء EKS إلى Agent Registry في Bedrock AgentCore ليُطالب بها المالكون — لفرق الأمن والامتثال في المؤسسات العربية متعددة السحابات التي تُسرّع نشر الوكلاء أسرع من حوكمتها.</p>
      <p>المشكلة التي حلّتها: الوكلاء داخل حاويات أو serverless تبدو كتطبيقات عادية؛ Continuum يمنح رؤية دون تغيير كود؛ يقلل مخاطر الوصول الزائد؛ معاينة في Virginia وOregon وFrankfurt وIreland؛ مسار شركاء لتدريب CISO العرب على «جرد ثم حوكمة».</p>
      <p>القدرات الأساسية: اكتشاف متعدد سحابات؛ وكلاء ظل؛ جرد تلقائي؛ Agent Registry؛ أدلة صلاحيات.</p>
      <p>للمبدعين العرب: خدمة «أمن الوكلاء» — من يُفعّل Continuum ويُعد تقارير امتثال لعميل بـ1680–13800 دولار إعدادًا + 420–1680 دولار/شهر للمتابعة يبيع طمأنينة لمجالس الإدارة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS Continuum for Agents Arabic؟</h3>
        <ul>
          <li><strong>تفعيل Continuum + جرد + سياسات + تدريب أمن:</strong> 9–22 يومًا — 1680–13800 دولار/عميل.</li>
          <li><strong>مراجعة جرد الوكلاء وتقارير المخاطر شهريًا:</strong> — 420–1680 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب تقرير مجلس إدارة بالعربية:</strong> — 70–280 دولار/حزمة.</li>
          <li><strong>ورش «حوكمة الوكلاء متعددة السحابات»:</strong> — 56–224 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Continuum</span>
        <span class="tag">Security</span>
        <span class="tag">Multi-Cloud</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 02-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="02-12-2026 -- 12-AM.html">
          📰 2 ديسمبر 2026 — 12 منتصف الليل (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "02-12-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/02-12-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/02-12-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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