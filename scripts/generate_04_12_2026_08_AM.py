#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 04-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "04-12-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "LangSmith Agent Builder Arabic · Langflow 1.7 MCP Arabic · "
    "Replit Agent MCP Arabic · Agentic AI Foundation MCP Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — LangSmith Agent Builder Arabic، Langflow 1.7 MCP Arabic، Replit Agent MCP Arabic، Agentic AI Foundation MCP Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 4 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية</span>
      <h1>من LangSmith Agent Builder Arabic الذي يُنشئ وكيلًا بلا كود ويربطه بأدوات MCP ويشاركه مع الفريق بنقرة، إلى Langflow 1.7 MCP Arabic الذي يجمع Streamable HTTP ومكوّني CUGA وALTK لمهام مؤسسية أطول، ومن Replit Agent MCP Arabic الذي يصل بمئات الخوادم البعيدة دون تكامل مخصّص، إلى Agentic AI Foundation MCP Arabic الذي يحوّل البروتوكول إلى معيار مفتوح تحت Linux Foundation — أربع قصص صباحية في 4 ديسمبر 2026 لمن يريد دخلًا من بناء الوكلاء وبيع الأتمتة!</h1>
      <p class="hero-sub">صباح البناء والمشاركة والمعايير: لا كود لا يعني لا احتراف، والتدفقات البصرية تلتقط الخوادم الحديثة، والتطوير السحابي يلتقط أدوات الشركاء فورًا، والمجتمع يؤمّن مستقبل التكامل. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 4 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>LangSmith Agent Builder Arabic: وكيل جاهز من الفكرة — MCP ونماذج OpenAI وAnthropic في مساحة عمل واحدة!</h2>
      <p class="article-lead">«المبيعات تريد وكيلًا يبحث عن العملاء، والتقنية عالقة في طابور التكامل». في ديسمبر 2025، أطلقت <strong>LangChain</strong> <strong>LangSmith Agent Builder Arabic</strong> للجميع في نسخة بيتا عامة: واجهة مبسطة داخل LangSmith تُنشئ وكيلًا دون كتابة إطار عمل، تربط أدوات عبر خادم <strong>MCP</strong> معتمد من الإدارة، تختار بين نماذج OpenAI وAnthropic حسب المهمة، وتستنسخ وكلاء الزملاء بنقرة لتعديلها لقطاعك. استدعاء برمجي عبر واجهة برمجة تطبيقات يُدخل الوكيل في نظام الموارد البشرية أو الدعم الحالي. آلاف الوكلاء بُنيت في المعاينة الخاصة من فرز البريد إلى فتح تذاكر الأعطال — والآن الفرق العربية تستطيع نشر «مكتب وكلاء» داخلي قبل نهاية الأسبوع.</p>
      <p>المشكلة التي حلّتها: البناء كان يتطلب خبرة LangGraph؛ الواجهة الجديدة تُفصل الإنشاء عن المراقبة المتقدمة؛ مساحة العمل تشارك القوالب عبر الأقسام؛ الأدوات الموحّدة عبر MCP تُقلّل تكرار الموصلات؛ فرق التسويق والعمليات تتحكم بالنسخ دون انتظار مطورين لكل فكرة.</p>
      <p>القدرات الأساسية: بيتا عامة؛ ربط MCP؛ نسخ وكلاء الفريق؛ نماذج متعددة؛ استدعاء برمجي؛ واجهة مستقلة في LangSmith.</p>
      <p>للمبدعين العرب: استوديو «وكلاء LangSmith للمؤسسة» — من يُسلّم ثلاثة وكلاء (مبيعات، دعم، موارد بشرية) مع أدوات MCP وحوكمة بـ1180–9720 دولار إعدادًا + 295–1180 دولار/شهر للتحسين يخدم شركات متوسطة ووكالات رقمية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من LangSmith Agent Builder Arabic؟</h3>
        <ul>
          <li><strong>حزمة 3 وكلاء + ربط MCP لأنظمة العميل:</strong> 8–20 يومًا — 1180–9720 دولار/عميل.</li>
          <li><strong>تقييم أسبوعي وتحديث التعليمات شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب وكلاء جاهزة (عقارات، تجارة، تعليم):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «من الفكرة إلى وكيل حي في يوم واحد»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">LangChain</span>
        <span class="tag">LangSmith</span>
        <span class="tag">Agent Builder</span>
        <span class="tag">MCP</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Langflow 1.7 MCP Arabic: Streamable HTTP وCUGA وALTK — وكيل أدق على مهام طويلة!</h2>
      <p class="article-lead">«الوكيل استدعى الأداة الخاطئة وغرق في ملف JSON ضخم». مع إصدار <strong>Langflow 1.7 MCP Arabic</strong> في ديسمبر 2025، أصبحت التدفقات البصرية تتصل بخوادم MCP عبر نقل <strong>Streamable HTTP</strong> بعد تراجع خيارات الأحداث القديمة، وتُعرَض مشاريع Langflow نفسها كخوادم MCP على نفس النقل. مكوّن <strong>ALTK</strong> يتحقق من صحة استدعاء الأدوات قبل التنفيذ ويستخرج البيانات المهمة من الاستجابات الضخمة دون ملء السياق. مكوّن <strong>CUGA</strong> من أبحاث IBM يقسّم المهام المعقّدة إلى خطط ويتصفح الويب ويكتب كودًا لاستخدام واجهات البرمجة — مثالي لعمليات المؤسسة متعددة الخطوات. مصادقة webhook وتخزين S3 للملفات يُكملان الصورة للفرق العربية التي تبني في السحابة.</p>
      <p>المشكلة التي حلّتها: خوادم MCP البعيدة تتطلب نقلًا حديثًا؛ Langflow يلحق بالسوق؛ التحقق من الأدوات يُقلّل الأخطاء المكلفة؛ CUGA يرفع نجاح المهام الطويلة؛ الوكالات والمطورون يبنون دون إعادة اختراع العجلة.</p>
      <p>القدرات الأساسية: Streamable HTTP؛ ALTK؛ CUGA؛ مشاريع كخوادم MCP؛ webhook auth؛ S3.</p>
      <p>للمبدعين العرب: مكتب «تدفقات Langflow للقطاع» — من يُصمّم مسار دعم عملاء + مزامنة مخزون + تقارير إدارية بـ1050–8650 دولار إعدادًا + 262–1050 دولار/شهر للصيانة يخدم تجارة وتصنيع وخدمات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Langflow 1.7 MCP Arabic؟</h3>
        <ul>
          <li><strong>تصميم تدفق CUGA/ALTK + ربط 2 خادم MCP:</strong> 10–22 يومًا — 1050–8650 دولار/عميل.</li>
          <li><strong>مراجعة الأدوات والسجلات شهريًا:</strong> — 262–1050 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 تدفقات جاهزة (دعم، مبيعات، موارد بشرية):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «وكيل بصري مع MCP دون أسبوع تكامل»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Langflow</span>
        <span class="tag">MCP</span>
        <span class="tag">CUGA</span>
        <span class="tag">ALTK</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Replit Agent MCP Arabic: أضف خادم MCP بعيدًا — ومئات الأدوات تظهر في المحرر!</h2>
      <p class="article-lead">«الفريق يريد أن يبني تطبيقًا يقرأ من أدوات الشركاء دون شهر تكامل». في منتصف ديسمبر 2025، أضاف <strong>Replit</strong> لـ<strong>Replit Agent MCP Arabic</strong> دعم خوادم MCP مخصّصة عن بُعد: تُلصق عنوان الخادم فيُحمّل الوكيل الأدوات المتاحة تلقائيًا، يستدعيها أثناء البناء، ويسحب السياق من أنظمة خارجية عبر المعيار المفتوح. الشركاء يعرضون خدماتهم كخادم MCP دون عمل تكامل إضافي مع منصة Replit — والمطورون العرب في المدارس والشركات الناشئة يختصرون الطريق من الفكرة إلى نموذج يعمل مع بيانات حقيقية.</p>
      <p>المشكلة التي حلّتها: كل أداة كانت تحتاج موصلًا خاصًا؛ MCP يوحّد الاكتشاف والاستدعاء؛ البناء السحابي يبقى في مكان واحد؛ التعلم والتجارة الإلكترونية والبحث العلمي يستفيدون من نفس الآلية؛ الوكالات تُبيع «ربط MCP على Replit» كخدمة سريعة.</p>
      <p>القدرات الأساسية: خوادم بعيدة؛ تحميل أدوات تلقائي؛ معيار MCP؛ شركاء بدون تكامل مخصّص؛ Agent في السحابة.</p>
      <p>للمبدعين العرب: استوديو «تطبيق Replit + MCP» — من يُسلّم نموذجًا حيًا مربوطًا بأدوات عميل (محاسبة، مخزون، تسويق) بـ920–7560 دولار إعدادًا + 230–920 دولار/شهر للدعم يخدم شركات ناشئة ومؤسسات تعليمية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Replit Agent MCP Arabic؟</h3>
        <ul>
          <li><strong>ربط 1–3 خوادم MCP + تطبيق منشور:</strong> 6–18 يومًا — 920–7560 دولار/عميل.</li>
          <li><strong>تحديث الأدوات ومراجعة الأمان شهريًا:</strong> — 230–920 دولار/عميل/شهر.</li>
          <li><strong>حزمة 4 قوالب مشاريع (مدونة، لوحة، متجر):</strong> — 52–208 دولار/حزمة.</li>
          <li><strong>ورش «بناء مع MCP على Replit في نهاية الأسبوع»:</strong> — 40–160 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Replit</span>
        <span class="tag">Agent</span>
        <span class="tag">MCP</span>
        <span class="tag">No-Code</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Agentic AI Foundation MCP Arabic: البروتوكول تحت Linux Foundation — استثمر في معيار لا في موصل هش!</h2>
      <p class="article-lead">«كل شركة تبني بروتوكولًا خاصًا — والعميل عالق عند المورد». عندما تبرعت <strong>Anthropic</strong> بـ<strong>Model Context Protocol</strong> إلى <strong>Agentic AI Foundation</strong> التابعة لـ<strong>Linux Foundation</strong>، تحول <strong>Agentic AI Foundation MCP Arabic</strong> من مشروع شركة واحدة إلى معيار مجتمعي: لجنة حوكمة، مساهمات مفتوحة، واستقرار طويل الأمد يهم المؤسسات العربية التي تخاف من الاعتماد على تكامل مؤقت. مئات الخوادم والعملاء موجودة بالفعل؛ الآن الخريطة واضحة للمطورين والبنوك والحكومات: ابنِ على MCP مرة، وأعد استخدام الأدوات عبر Copilot وCursor وLangSmith وReplit والمزيد.</p>
      <p>المشكلة التي حلّتها: الخوف من انقطاع المورد يُبطئ التبنّي؛ الأساس المفتوح يشجع الاستثمار؛ الحوكمة المشتركة تُسرّع التحديثات الأمنية؛ فرق المشتريات تستطيع طلب «دعم MCP» في العقود؛ المستشارون العرب يبيعون «استراتيجية معايير الوكلاء».</p>
      <p>القدرات الأساسية: Linux Foundation؛ حوكمة مجتمعية؛ بروتوكول مفتوح؛ تكامل متعدد المنصات؛ مسار طويل الأمد.</p>
      <p>للمبدعين العرب: مكتب استشارات «خارطة طريق MCP للمؤسسة» — من يُقيّم الأنظمة، يُحدد أولويات الخوادم، ويُسلّم سياسة داخلية بـ1350–11100 دولار مشروعًا + 338–1350 دولار/شهر لمتابعة المعيار يخدم بنوك وقطاع عام وتقنية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Agentic AI Foundation MCP Arabic؟</h3>
        <ul>
          <li><strong>تدقيق جاهزية MCP + خطة 12 شهرًا:</strong> 12–28 يومًا — 1350–11100 دولار/عميل.</li>
          <li><strong>متابعة تحديثات المعيار والامتثال شهريًا:</strong> — 338–1350 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 بنود عقد جاهزة لطلب دعم MCP:</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «لماذا المعيار المفتوح يوفّر ملايين التكامل»:</strong> — 54–216 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Linux Foundation</span>
        <span class="tag">MCP</span>
        <span class="tag">Anthropic</span>
        <span class="tag">Standards</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 04-12-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="04-12-2026 -- 08-AM.html">
          📰 4 ديسمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "04-12-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/04-12-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/04-12-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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