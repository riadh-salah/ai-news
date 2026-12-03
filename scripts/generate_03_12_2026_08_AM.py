#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 03-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "03-12-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Ai2 MolmoWeb 2 Arabic · Perplexity Code Mode Arabic · "
    "Superhuman Docs Agents Arabic · AWS AI Factories Frontier Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Ai2 MolmoWeb 2 Arabic، Perplexity Code Mode Arabic، Superhuman Docs Agents Arabic، AWS AI Factories Frontier Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 3 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI العالمية</span>
      <h1>من Ai2 MolmoWeb 2 Arabic الذي يجول الويب بعينين مفتوحتين وأوزان Apache للجميع، إلى Perplexity Code Mode Arabic الذي يُشغّل عشرات أدوات البحث بسكربت واحد دون تضخيم السياق، ومن Superhuman Docs Agents Arabic الذي يعمل في المستند بينما أنت بعيد، إلى AWS AI Factories Frontier Arabic الذي يُدخل Claude وOpenAI إلى مركز بياناتك دون أن يغادر النص مقرّك — أربع قصص صباحية في 3 ديسمبر 2026 لمن يريد دخلًا من وكلاء الويب والأتمتة المكتبية والذكاء المحلي!</h1>
      <p class="hero-sub">صباح المتصفح والكود والمستندات والبنية: تصفّح طويل بموديل مفتوح، بحث أرخص بأداة واحدة مُوازية، وكلاء يُذكَرون في التعليقات ويُنفّذون المهام، ونماذج حدّية داخل جدران مؤسستك. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 3 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Ai2 MolmoWeb 2 Arabic: وكيل يرى الصفحة ويُتمّ المهمة — ومفتوح المصدر للعرب!</h2>
      <p class="article-lead">«افتح، انقر، املأ النموذج، وانتظر التأكيد — الوكيل النصّي يتعب عند المهام البصرية الطويلة». في 2 ديسمبر 2026، أعلنت <strong>Ai2</strong> عن <strong>Ai2 MolmoWeb 2 Arabic</strong> ضمن سلسلة MolmoWeb للوكلاء البصريين: إصدارات مفتوحة الوزن بتراخيص Apache 2.0 بأحجام 4B و9B و27B مبنية على Qwen3.5، مع خط أنابيب توليد بيانات وكود تدريب ومجموعة تقييم — والإصدار الأكبر يُكمل 46% من مهام التصفح المعقّدة على Odysseys، ويرفض 95.5% من الطلبات الضارة على WebTailBench، ويرتفع نجاح Online-Mind2Web إلى 75.3% بعد التعلم المعزّز. للمطورين العرب هذا يعني وكيل ويب قابل للاستضافة الذاتية دون API سحابي إجباري.</p>
      <p>المشكلة التي حلّتها: مهام الويب الطويلة كانت تتطلب نماذج مغلقة باهظة؛ MolmoWeb 2 يُقارب أداء نماذج الرأس ويُبقي البيانات عندك؛ الأوزان المفتوحة تُسهّل التخصيص للغات وواجهات عربية؛ رفض الطلبات الضارة يُقلّل مخاطر الاستخدام العام.</p>
      <p>القدرات الأساسية: رؤية صفحة؛ 4B/9B/27B؛ Apache 2.0؛ تقييم Odysseys؛ تعلم معزّز؛ Hugging Face.</p>
      <p>للمبدعين العرب: استوديو «وكيل ويب لقطاعك» — من يُهيّئ MolmoWeb 2 لمواقع حكومية وتجارة إلكترونية عربية بـ1320–10900 دولار إعدادًا + 330–1320 دولار/شهر لمراقبة النجاح يخدم شركات لوجستية وحجز وسوق إلكتروني.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Ai2 MolmoWeb 2 Arabic؟</h3>
        <ul>
          <li><strong>نشر مُدار + قوالب مهام + اختبار أمان:</strong> 9–22 يومًا — 1320–10900 دولار/عميل.</li>
          <li><strong>مراقبة معدل نجاح المهام وتدريب fine-tune شهريًا:</strong> — 330–1320 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 سيناريو تصفح (حجز، فاتورة، تتبع شحنة):</strong> — 70–280 دولار/حزمة.</li>
          <li><strong>ورش «وكيل ويب مفتوح على GPU محلي»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Ai2</span>
        <span class="tag">MolmoWeb</span>
        <span class="tag">Open Weights</span>
        <span class="tag">Web Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Perplexity Code Mode Arabic: أداة واحدة — عشرات الاستدعاءات المتوازية بتكلفة أقل!</h2>
      <p class="article-lead">«كل بحث يملأ نافذة السياق — والفاتورة تتضاعف». في 2 ديسمبر 2026، أطلقت <strong>Perplexity</strong> <strong>Perplexity Code Mode Arabic</strong> في Agent API تحت اسم programmatic_tool_calling: النموذج يكتب سكربت JavaScript يستدعي الأدوات مباشرة داخل حلقة الوكيل عبر QuickJS WebAssembly، يُشغّل web_search وfetch_url وMCP وأدوات الملفات بالتوازي، ويُبقي في السياق النتائج المصفّاة فقط — بدلاً من جولة نموذج كاملة بعد كل استدعاء. الوضع متاح في مستويات الجهد high وxhigh وultra، ويُقلّل تكلفة المهام الصعبة بعشرات النسب وفق أرقام المطوّر.</p>
      <p>المشكلة التي حلّتها: البحث العميق كان بطيئًا وغاليًا؛ Code Mode يُعيد استخدام منطق Search as Code دون حاوية Python منفصلة؛ الواجهة الموحّدة tools.* تُبسّط بناء وكلاء مخصصين؛ العرب الذين يبنون أبحاثًا مالية أو قانونية يوفرون آلاف الدولارات شهريًا على نفس الجودة.</p>
      <p>القدرات الأساسية: JavaScript أدوات؛ توازي؛ QuickJS؛ MCP؛ تصفية سياق.</p>
      <p>للمبدعين العرب: مكتب «وكلاء بحث مُحسّن التكلفة» — من يُصمّم سكربتات Code Mode لصناديق استثمار ومكاتب محاماة بـ1190–9850 دولار إعدادًا + 298–1190 دولار/شهر لضبط الأداء يبيع سرعة ووضوح فاتورة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Perplexity Code Mode Arabic؟</h3>
        <ul>
          <li><strong>تصميم سكربت أدوات + قياس تكلفة/مهمة:</strong> 7–18 يومًا — 1190–9850 دولار/عميل.</li>
          <li><strong>تحسين شهري للتوازي وحدود الأدوات:</strong> — 298–1190 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب بحث (أسواق، أخبار، امتثال):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «FinOps لوكلاء Perplexity»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Perplexity</span>
        <span class="tag">Code Mode</span>
        <span class="tag">Agent API</span>
        <span class="tag">FinOps</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Superhuman Docs Agents Arabic: اذكر الوكيل في التعليق — والمهمة تُنجَز في الخلفية!</h2>
      <p class="article-lead">«المستند مفتوح لكن لا أحد يُكمل الجدول». في 2 ديسمبر 2026، أعلنت <strong>Superhuman</strong> <strong>Superhuman Docs Agents Arabic</strong> في نسخة تجريبية لخطط Pro وTeam: وكلاء مبنيون بلغة طبيعية داخل المستند، تُذكَر بـ @ في تعليق أو بطاقة أو لوحة، يقرؤون السياق ويُنجزون ويردّون في نفس الخيط؛ ومُشغّلات تُشغّل الوكيل عند إضافة صفحة أو تغيّر جدول حتى دون فتح الملف؛ ووكلاء كتابة مبنية على Grammarly للاقتراحات الفورية؛ وكل إجراء مُسجّل في سجل الإصدارات مع صلاحيات مثل الموظفين — إزالة الوكيل من المستند يوقف صلاحياته فورًا.</p>
      <p>المشكلة التي حلّتها: الأتمتة كانت خارج المستند؛ Docs Agents يُدمج التنفيذ في مكان العمل اليومي؛ المُشغّلات تُحوّل النماذج إلى عمليات؛ الشفافية تُطمئن المدراء العرب في قطاعات منظّمة.</p>
      <p>القدرات الأساسية: @mention؛ مُشغّلات جدول؛ Superhuman Go؛ Grammarly؛ سجل إصدارات.</p>
      <p>للمبدعين العرب: وكالة «أتمتة مستندات فرق» — من يُبني 8 وكلاء جاهزين لشركات ناشئة عربية (تعيين مهام، متابعة معوقات، FAQ) بـ980–8400 دولار إعدادًا + 245–980 دولار/شهر للصيانة يخدم إدارات مشاريع وموارد بشرية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Superhuman Docs Agents Arabic؟</h3>
        <ul>
          <li><strong>تصميم وكلاء + ربط أدوات + مُشغّلات:</strong> 6–16 يومًا — 980–8400 دولار/عميل.</li>
          <li><strong>مراجعة سجلات الوكلاء وتحديث التعليمات شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 قوالب (تتبع مشروع، onboarding، دعم):</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «وكلاء داخل المستند دون كود»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Superhuman</span>
        <span class="tag">Docs</span>
        <span class="tag">Agents</span>
        <span class="tag">Productivity</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>AWS AI Factories Frontier Arabic: Claude وOpenAI داخل مركز بياناتك — والبيانات لا تغادر!</h2>
      <p class="article-lead">«القانون يمنع السحابة العامة — والفريق يريد Opus وGPT معًا». في 2 ديسمبر 2026، وسّعت <strong>AWS</strong> <strong>AWS AI Factories Frontier Arabic</strong>: بنية تُشغّلها Amazon داخل مركز بيانات العميل، مع نماذج Anthropic Claude وOpenAI عبر Bedrock للاستدلال محليًا افتراضيًا؛ وEnterprise Frontier Safeguards في معاينة عامة تربط Amazon S3 بحيث تبقى المطالبات والردود في تخزين العميل ولا تحتفظ AWS أو Anthropic بالبيانات؛ وتوافر النماذج يختلف جغرافيًا بما فيه Claude Fable — فرصة للبنوك والحكومات والرعاية الصحية العربية لبناء وكلاء دون خروج النصوص الحساسة.</p>
      <p>المشكلة التي حلّتها: الامتثال المحلي كان يعني تأخرًا في النماذج؛ AI Factories يُوحّد الحداثة والسيادة؛ Safeguards يُضيف طبقة مراجعة مؤسسية؛ الجمع بين مزوّدين يُقلّل الاعتماد على بائع واحد.</p>
      <p>القدرات الأساسية: on-premises؛ Claude وOpenAI؛ S3 safeguards؛ IAM؛ تنوّع جغرافي.</p>
      <p>للمبدعين العرب: استشارات «ذكاء اصطناعي مُتوافق محليًا» — من يُصمّم نشر AI Factories مع سياسات IAM وسجل تدقيق بـ1450–11800 دولار إعدادًا + 360–1440 دولار/شهر لمراجعة الامتثال يخدم قطاعًا مصرفيًا وحكوميًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS AI Factories Frontier Arabic؟</h3>
        <ul>
          <li><strong>تقييم امتثال + نشر مصنع AI + ربط Safeguards:</strong> 10–24 يومًا — 1450–11800 دولار/عميل.</li>
          <li><strong>مراجعة سجلات الاستدلال والسياسات شهريًا:</strong> — 360–1440 دولار/عميل/شهر.</li>
          <li><strong>حزمة وثائق حوكمة (ISO، بنوك، صحة):</strong> — 75–300 دولار/حزمة.</li>
          <li><strong>ورش «نماذج حدّية دون خروج البيانات»:</strong> — 54–216 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">AI Factories</span>
        <span class="tag">On-Prem</span>
        <span class="tag">Compliance</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 03-12-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="03-12-2026 -- 08-AM.html">
          📰 3 ديسمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "03-12-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/03-12-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/03-12-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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