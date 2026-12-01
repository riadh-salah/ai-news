#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 01-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "01-12-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Misraj Workforces 2 Arabic · Misraj Baseer 2 Arabic · "
    "X-Shift Agentic AI 2 Arabic · Voysera Voice AI 2 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Misraj Workforces 2 Arabic، Misraj Baseer 2 Arabic، X-Shift Agentic AI 2 Arabic، Voysera Voice AI 2 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 1 ديسمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI العالمية</span>
      <h1>من Misraj Workforces 2 Arabic الذي يُوظّف وكلاءً يشبهون موظفين حقيقيين — إدارة، عمليات، وامتثال بالفصحى واللهجات قبل أن تفتح صناديق الوارد، إلى Misraj Baseer 2 Arabic الذي يُحرّر أرشيفك العربي من PDF ومسح ضوئي إلى بيانات جاهزة للذكاء الاصطناعي، ومن X-Shift Agentic AI 2 Arabic الذي يُجيب ويُنفّذ طلبات العملاء صوتًا وكتابةً بلهجة سعودية وخليجية، إلى Voysera Voice AI 2 Arabic الذي يُجيب مكالمات البنوك والمستشفيات بصوت طبيعي لا يُفرّقه المستمع عن إنسان — أربع قصص صباحية في 1 ديسمبر 2026 لمن يريد دخلًا مبنيًا على أدوات عربية أولًا تخدم العالم العربي والأسواق العالمية!</h1>
      <p class="hero-sub">صباح الموظف الرقمي والوثائق الذكية وتجربة العملاء والصوت: مؤسستك تعمل بلغتها، أرشيفك يصبح قابلًا للبحث، قنواتك تُغلق الطلبات دون انتظار، ومكالماتك تُجاب أثناء ازدحام الاتصالات. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 1 ديسمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Misraj Workforces 2 Arabic: موظفون رقميون يفهمون العربية — عمليات، دعم، وتحليل في suite واحد!</h2>
      <p class="article-lead">«نحتاج فريقًا يعمل على مطالبات التأمين والتقارير والامتثال — لكن التوظيف يستغرق أشهرًا والأرشيف عربي غير منظم». في 1 ديسمبر 2026، أطلقت <strong>Misraj AI</strong> <strong>Misraj Workforces 2 Arabic</strong>: الجيل الثاني من suite موظفي الذكاء الاصطناعي المبنية للمؤسسات والجهات الحكومية، تضم وكلاء أدوار (إدارة، عمليات، دعم، تحليل، تطوير) يفهمون الفصحى واللهجات الخليجية والشامية والمغاربية، يُعالجون مستندات معقدة، يُلخصون تقارير مالية وتشغيلية، يُجيبون مواطنين وعملاء بأسلوب رسمي أو حواري حسب السياق، يتكاملون مع Baseer وLahjawi وKAWN داخل منصة واحدة، يحترمون سياسات الخصوصية الإقليمية، يُوثّقون كل إجراء للتدقيق، ويُرسلون لوحة صباحية للمدير عن ما أُنجز تلقائيًا — للبنوك والتأمين والتعليم والخدمات العامة في الخليج وشمال أفريقيا.</p>
      <p>المشكلة التي حلّتها: الإصدار الأول كان قويًا في العرض التجريبي؛ Workforces 2 يُقدّم تخصيص دور لكل وكيل، قواعد تصعيد بشرية، موصلات SAP وOracle وMicrosoft، مسارات نشر على AWS ومحليًا، شهادات شركاء Misraj، وتدريبًا على حدود الوكيل في القرارات المالية والقانونية.</p>
      <p>القدرات الأساسية: وكلاء أدوار؛ فهم لهجات؛ معالجة مستندات؛ تكامل مؤسسي؛ حوكمة وتدقيق.</p>
      <p>للمبدعين العرب: مكتب «قوى عاملة ذكية» — من يُصمّم 4–8 وكلاء لعميل بـ1780–14800 دولار إعدادًا + 445–1780 دولار/شهر للصيانة يخدم قطاعات تغرق في معالجة ورقية عربية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Misraj Workforces 2 Arabic؟</h3>
        <ul>
          <li><strong>تصميم أدوار + موصلات + سياسات + تدريب:</strong> 14–26 يومًا — 1780–14800 دولار/عميل.</li>
          <li><strong>مراجعة أداء الوكلاء وتحسين المهام شهريًا:</strong> — 445–1780 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 وكلاء جاهزين (دعم، امتثال، تقارير، مشتريات، موارد بشرية):</strong> — 89–356 دولار/حزمة.</li>
          <li><strong>ورش «موظفون رقميون بالعربية مع Workforces»:</strong> — 58–232 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Misraj</span>
        <span class="tag">Workforces</span>
        <span class="tag">Agents</span>
        <span class="tag">Enterprise</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Misraj Baseer 2 Arabic: من أرشيف PDF إلى معرفة حية — جداول، عناوين، وبحث للمؤسسة!</h2>
      <p class="article-lead">«عقود وسياسات وتقارير قديمة — ملايين الصفحات لا يجدها أحد عند الحاجة». في 1 ديسمبر 2026، أطلقت <strong>Misraj AI</strong> <strong>Misraj Baseer 2 Arabic</strong>: منصة ذكاء الوثائق العربية التي تُحوّل المسوّدات والملفات الممسوحة إلى Markdown منظّم يحافظ على العناوين والجداول والمراجع، يدعم مصطلحات إنجليزية داخل النص العربي، يُمكّن البحث الدلالي فوق الأرشيف، يربط Workforces وقواعد RAG المؤسسية، يُسرّع أتمتة الامتثال والقانون والأرشفة، يحترم العزل بين المشاريع، ويُصدّر تقرير جودة OCR لكل دفعة — للبنوك والجامعات والجهات الحكومية التي تسعى لرقمنة المعرفة العربية.</p>
      <p>المشكلة التي حلّتها: Baseer 1 كان ممتازًا في الدقة؛ الإصدار 2 يُعالج دفعات ضخمة، يُصحّح تشوهات الخطوط، يُميّز التواقيع والأختام، يتكامل مع S3 وAzure Blob وSharePoint، مسار شركاء للرقمنة، وتدريب على مراجعة بشرية للوثائق الحساسة.</p>
      <p>القدرات الأساسية: OCR عربي؛ تحويل منظم؛ بحث دلالي؛ دفعات ضخمة؛ تكامل RAG.</p>
      <p>للمبدعين العرب: استوديو «رقمنة معرفة» — من يُنفّذ مشروع أرشيف 50 ألف–2 مليون صفحة بـ2100–92000 دولار حسب الحجم + 420–2100 دولار/شهر للفهرسة يبني خط إيرادات طويل الأمد مع مؤسسات تملك تاريخًا ورقيًا عربيًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Misraj Baseer 2 Arabic؟</h3>
        <ul>
          <li><strong>مسح أرشيف + ضبط جودة + ربط بحث + تدريب:</strong> 21–60 يومًا — 2100–92000 دولار/مشروع.</li>
          <li><strong>صيانة فهرسة وتحديث نماذج شهريًا:</strong> — 420–2100 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب امتثال وقانون جاهزة للفهرسة:</strong> — 95–380 دولار/حزمة.</li>
          <li><strong>ورش «من PDF إلى ذكاء مؤسسي بالعربية مع Baseer»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Misraj</span>
        <span class="tag">Baseer</span>
        <span class="tag">OCR</span>
        <span class="tag">Documents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>X-Shift Agentic AI 2 Arabic: وكيل يستمع ويقرر وينفّذ — صوت، دردشة، وحجوزات في منصة واحدة!</h2>
      <p class="article-lead">«العميل يتصل باللهجة ويتوقع حلًا — لا قائمة خيارات آلة». في 1 ديسمبر 2026، أطلقت <strong>X-Shift</strong> <strong>X-Shift Agentic AI 2 Arabic</strong>: منصة وكيلية عربية أولًا تُصمّم لتجربة العملاء والتحول الرقمي في السعودية والمنطقة، تستمع عبر الصوت والدردشة والقنوات الرقمية، تفهم السياق من البداية حتى الإنهاء، تحجز مواعيد وتُغلق طلبات خدمة وتُشغّل حملات، تتكامل مع CRM ومراكز الاتصال والتذاكر وقواعد المعرفة، تحترم إقامة البيانات والمتطلبات التنظيمية المحلية، تُقدّم تحليلات «صباح الخدمة» لقائد العمليات، وتدعم اللهجات السعودية والخليجية في الحوار — للاتصالات والخدمات المالية والمرافق والقطاع العام.</p>
      <p>المشكلة التي حلّتها: الإصدار الأول كان يركز على الرد؛ Agentic AI 2 يُنفّذ مهام حقيقية عبر موصلات، يُقلّل التحويل للبشري بنسب محسّنة في التجارب الميدانية، يُصمّم مسارات أزمة، مسار شركاء X-Shift للتكامل، وتدريب على ضبط نبرة العلامة في كل قناة.</p>
      <p>القدرات الأساسية: وكيل صوت ونص؛ تنفيذ مهام؛ تكامل CX؛ امتثال محلي؛ تحليلات تشغيلية.</p>
      <p>للمبدعين العرب: وكالة «تجربة وكيلية» — من يُطلق X-Shift لعميل متعدد القنوات بـ1450–12600 دولار إعدادًا + 362–1450 دولار/شهر للضبط يخدم مؤسسات تستثمر في CX الوطني وVision 2030.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من X-Shift Agentic AI 2 Arabic؟</h3>
        <ul>
          <li><strong>ربط قنوات + مسارات خدمة + اختبار لهجات + تدريب:</strong> 10–20 يومًا — 1450–12600 دولار/عميل.</li>
          <li><strong>مراقبة محادثات وتحسين النصوص شهريًا:</strong> — 362–1450 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 سيناريوهات جاهزة (حجز، شكوى، تجديد، دفع):</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «وكلاء خدمة عملاء بالعربية مع X-Shift»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">X-Shift</span>
        <span class="tag">Agentic</span>
        <span class="tag">CX</span>
        <span class="tag">Voice</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Voysera Voice AI 2 Arabic: مكالمة واحدة — تأكيد موعد، دفع، أو تحويل للخبير بلهجة طبيعية!</h2>
      <p class="article-lead">«خط الاتصال مزدحم صباحًا — والعميل يغلق قبل أن يصل للموظف». في 1 ديسمبر 2026، أطلقت <strong>Voysera</strong> <strong>Voysera Voice AI 2 Arabic</strong>: منصة وكلاء صوت عربية أولًا للبنوك والمستشفيات وشركات التأمين والاتصالات والتجزئة، تُجيب المكالمات بلهجات MENA بصوت بشري الطابع، تُؤكّد المواعيد وتُحدّث السجلات، تُعالج استفسارات شائعة دون انتظار، تُحوّل للموظف مع ملخص عربي كامل، تتكامل مع أنظمة المواعيد والدفع والـ CRM، تحترم تسجيل المكالمات والموافقات، تُقيس رضا المستمع وزمن الحل، وتُرسل تقرير صباحي لمدير مركز الاتصال — للمؤسسات التي تخدم ملايين المتصلين بالعربية يوميًا.</p>
      <p>المشكلة التي حلّتها: Voice 1 كان جيدًا في الإنجليزية؛ الإصدار 2 يُحسّن التعامل مع الضوضاء واللهجات، يدعم إعادة الاتصال التلقائي، يُطبّق سياسات عدم مشاركة بيانات حساسة صوتيًا، مسار شركاء Voysera، وتدريب على اختبار A/B للنبرة.</p>
      <p>القدرات الأساسية: صوت عربي؛ حجز ودفع؛ تصعيد ذكي؛ تكامل مركز اتصال؛ تقارير رضا.</p>
      <p>للمبدعين العرب: مركز «صوت ذكي» — من يُفعّل Voysera على خط واحد أو عشرة بـ1320–11400 دولار إعدادًا + 330–1320 دولار/شهر للتحسين يقلّل تكلفة الدقيقة ويزيد إغلاق الطلبات في ساعات الذروة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Voysera Voice AI 2 Arabic؟</h3>
        <ul>
          <li><strong>ربط خطوط + نصوص صوتية + تكامل أنظمة + اختبار:</strong> 8–18 يومًا — 1320–11400 دولار/عميل.</li>
          <li><strong>تحليل مكالمات وتحسين السيناريوهات شهريًا:</strong> — 330–1320 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 رد جاهز لقطاع (بنك، عيادة، تأمين، متجر):</strong> — 66–264 دولار/حزمة.</li>
          <li><strong>ورش «مراكز اتصال صوتية بالعربية مع Voysera»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Voysera</span>
        <span class="tag">Voice</span>
        <span class="tag">Contact Center</span>
        <span class="tag">Banking</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 01-12-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="01-12-2026 -- 08-AM.html">
          📰 1 ديسمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "01-12-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/01-12-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/01-12-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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