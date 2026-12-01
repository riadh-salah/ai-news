#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 01-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "01-12-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "GitLab Duo 4 Arabic · Amplitude AI Guidance 3 Arabic · "
    "Okta Identity AI 3 Arabic · Sprinklr Service AI 3 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — GitLab Duo 4 Arabic، Amplitude AI Guidance 3 Arabic، Okta Identity AI 3 Arabic، Sprinklr Service AI 3 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 1 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية</span>
      <h1>من GitLab Duo 4 Arabic الذي يُغلق ثغرات الكود ويُراجع الدمج قبل أن تطفأ شاشة المطوّر، إلى Amplitude AI Guidance 3 Arabic الذي يُفسّر لماذا تذوب قاعدة مستخدميك ويُقترح تجارب بالعربية، ومن Okta Identity AI 3 Arabic الذي يُحارب محاولات الاختراق ويُبسّط الوصول دون تعطيل الفريق، إلى Sprinklr Service AI 3 Arabic الذي يُوحّد قنوات الدعم ويُجيب العميل بلهجته في ثوانٍ — أربع قصص ليلية في 1 ديسمبر 2026 لمن يريد دخلًا مبنيًا على أدوات عالمية تعمل بينما العالم ينام!</h1>
      <p class="hero-sub">ليلة التطوير والتحليلات والأمن والخدمة: كودك آمن، بياناتك تتكلم، هوياتك محمية، وعملاؤك يشعرون أن أحدًا يسمعهم عند الساعة الصفر. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 1 ديسمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>GitLab Duo 4 Arabic: زميل برمجي يفهم العربية — مراجعة، أمان، ووكلاء داخل خط الأنابيب!</h2>
      <p class="article-lead">«طلب الدمج منتظر منذ المساء — والمراجعة اليدوية لا تلحق سرعة الفريق». في 1 ديسمبر 2026، أطلقت <strong>GitLab</strong> <strong>GitLab Duo 4 Arabic</strong>: الجيل الرابع من الذكاء المدمج في GitLab يفهم أوامر عربية مبسطة وتعليقات المراجعة، يُلخّص تغييرات الفرع ويُبرز المخاطر الأمنية، يُقترح اختبارات ناقصة، يُولّد وصفًا تقنيًا للطلب، يُشغّل وكلاء Duo Workflow لتشغيل سيناريوهات متعددة الخطوات، يتكامل مع GitLab Duo Chat داخل المحرر والمتصفح، يحترم سياسات الامتثال ومنع تسريب الأسرار، يدعم النماذج عبر AI Gateway، ويُرسل تقريرًا ليليًا لقائد الهندسة عن جودة الكود — لفرق منتج وبنوك وتطبيقات مالية 20–2000 مطوّر في المنطقة.</p>
      <p>المشكلة التي حلّتها: Duo 3 كان أقوى مع الإنجليزية التقنية؛ الإصدار 4 يُعالج تعليقات مراجعة عربية، يربط الثغرات بتذاكر الأمان، يُقلّل زمن الدمج في التجارب المبكرة، يدعم GitLab Dedicated للبيانات الحساسة، مسار شركاء GitLab للتنفيذ، وتدريب على حدود الثقة عند توليد كود حرج.</p>
      <p>القدرات الأساسية: مراجعة عربية؛ وكلاء سير عمل؛ اقتراح اختبارات؛ أمان؛ تقارير قيادة.</p>
      <p>للمبدعين العرب: مكتب «هندسة برمجية ذكية» — من يُفعّل Duo 4 لثلاث فرق بـ1420–11900 دولار إعدادًا + 355–1420 دولار/شهر للضبط يخدم شركات تخسر ليالٍ في مراجعات متكررة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من GitLab Duo 4 Arabic؟</h3>
        <ul>
          <li><strong>سياسات + قوالب مراجعة + وكلاء + تدريب الفرق:</strong> 8–18 يومًا — 1420–11900 دولار/عميل.</li>
          <li><strong>مراجعة جودة الاقتراحات وتحديث القواعد شهريًا:</strong> — 355–1420 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قوالب مراجعة أمنية جاهزة:</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «تطوير آمن بالعربية مع GitLab Duo»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">GitLab</span>
        <span class="tag">Duo</span>
        <span class="tag">DevSecOps</span>
        <span class="tag">Code Review</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Amplitude AI Guidance 3 Arabic: منتجك يتكلم — سبب التسرب، فرصة النمو، وتجربة بجملة واحدة!</h2>
      <p class="article-lead">«اللوحة تُظهر انخفاضًا — لكن الاجتماع يضيع ساعة ولا أحد يعرف السبب الحقيقي». في 1 ديسمبر 2026، أطلقت <strong>Amplitude</strong> <strong>Amplitude AI Guidance 3 Arabic</strong>: مرشد ذكاء منتج داخل منصة التحليلات يفهم الأسئلة بالفصحى، يُفسّر مسارات المستخدم ونقاط التسرب، يُقترح تجارب مبنية على شرائح محلية، يُولّد ملخصًا تنفيذيًا للمدير، يربط السلوك بالإيرادات عند ربط بيانات التجارة، يتكامل مع Jira وSlack وNotion، يحترم حوكمة الأحداث والخصوصية، يدعم لوحات ذكية تُحدّث نفسها، ويُرسل «نشرة ليل المنتج» عند اكتشاف شذوذ — لشركات تطبيقات واشتراكات وتجارة رقمية في الخليج ومصر والمغرب.</p>
      <p>المشكلة التي حلّتها: Guidance 2 كان يحتاج صياغة إنجليزية دقيقة؛ الإصدار 3 يقبل أسئلة عربية طبيعية، يفهم مواسم رمضان والعطلات المحلية، يُقلّل خطوات من السؤال إلى التجربة، مسار شركاء Amplitude للتنفيذ، وتدريب على ضبط الثقة في توصيات تؤثر على خارطة الطريق.</p>
      <p>القدرات الأساسية: أسئلة عربية؛ تفسير تسرب؛ اقتراح تجارب؛ ملخصات قيادة؛ تكاملات.</p>
      <p>للمبدعين العرب: استوديو «نمو قائم على البيانات» — من يُربط Amplitude Guidance لفريق منتج بـ1280–10800 دولار إعدادًا + 320–1280 دولار/شهر للمتابعة يبيع للشركات الناشئة قرارات أسرع من أي مستشار عام.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Amplitude AI Guidance 3 Arabic؟</h3>
        <ul>
          <li><strong>هيكلة أحداث + لوحات + Guidance + تدريب PM:</strong> 7–16 يومًا — 1280–10800 دولار/عميل.</li>
          <li><strong>مراجعة التجارب وتحسين الشرائح شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 سؤالًا تنفيذيًا جاهزًا للوحات:</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «تحليلات منتج بالعربية مع Amplitude»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Amplitude</span>
        <span class="tag">Product Analytics</span>
        <span class="tag">Growth</span>
        <span class="tag">Experiments</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Okta Identity AI 3 Arabic: هوية تفكر — كشف التهديد، تبسيط الوصول، وتجربة موظف بلا احتكاك!</h2>
      <p class="article-lead">«محاولة دخول غريبة من الساعة الثانية صباحًا — والفريق الأمني لا يزال يراجع السجلات يدويًا». في 1 ديسمبر 2026، أطلقت <strong>Okta</strong> <strong>Okta Identity AI 3 Arabic</strong>: طبقة ذكاء فوق منصة الهوية تُترجم تنبيهات الأمان إلى فقرة عربية واضحة، تُقترح إجراءات احتواء فورية، تُبسّط طلبات الوصول للموظفين بالفصحى، تُولّد ملخصًا أسبوعيًا للمدير التنفيذي، تتكامل مع Okta Workflows وIdentity Governance، تحترم السياسات الإقليمية والامتثال، تدعم تسجيل دخول بلا كلمة مرور مع تفسير للمستخدم، تربط السلوك المشبوه بالسياق الوظيفي، وتُرسل «تقرير ليل الهوية» — لمؤسسات مالية واتصالات وصحة رقمية 500–50 ألف مستخدم في المنطقة.</p>
      <p>المشكلة التي حلّتها: Identity AI 2 كان يركز على الإنجليزية في لوحات الأمن؛ الإصدار 3 يُوجّه رسائل للموظف العربي، يُقلّل تذاكر مكتب المساعدة، يحسّن دقة كشف التصعيد غير الطبيعي، مسار شركاء Okta، وتدريب على حدود الإفصاح في الحوادث المنظّمة.</p>
      <p>القدرات الأساسية: تنبيهات عربية؛ احتواء مقترح؛ تبسيط وصول؛ حوكمة؛ تقارير تنفيذية.</p>
      <p>للمبدعين العرب: مكتب «هوية ذكية» — من يُنشر Identity AI لبيئة موحّدة بـ1650–13900 دولار إعدادًا + 412–1648 دولار/شهر للمراقبة يخدم مؤسسات تدفع غرامات بطء الاستجابة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Okta Identity AI 3 Arabic؟</h3>
        <ul>
          <li><strong>سياسات + Workflows + رسائل عربية + تدريب:</strong> 10–20 يومًا — 1650–13900 دولار/عميل.</li>
          <li><strong>محاكاة حوادث وتحسين القواعد شهريًا:</strong> — 412–1648 دولار/عميل/شهر.</li>
          <li><strong>حزمة 20 سيناريو احتواء جاهز للفرق:</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «أمن هوية بالعربية مع Okta»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Okta</span>
        <span class="tag">Identity</span>
        <span class="tag">Security</span>
        <span class="tag">IAM</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Sprinklr Service AI 3 Arabic: خدمة بلا طوابير — واتساب، إكس، والبريد بصوت واحد وبلهجة العميل!</h2>
      <p class="article-lead">«العميل يراسل على واتساب وإنستغرام والبريد — وكل قناة تُجيب لهجته بشكل مختلف». في 1 ديسمبر 2026، أطلقت <strong>Sprinklr</strong> <strong>Sprinklr Service AI 3 Arabic</strong>: محرك خدمة موحّد يقرأ سياساتك وقاعدة المعرفة بالعربية، يُجيب على القنوات الاجتماعية والرسائل والبريد بصوت متسق للعلامة، يُصعّد للوكيل مع ملخص كامل، يُقترح ردودًا للموظف أثناء المحادثة، يُصنّف المشاعر ويُنبّه عند غضب متكرر، يتكامل مع CRM وتجارة إلكترونية، يدعم لوحات جودة خدمة ليلية، يحترم قواعد الاحتفاظ بالبيانات، ويُولّد تقرير «أسئلة منتصف الليل المتكررة» — لعلامات تجزئة واتصالات وسفر وتمويل استهلاكي في MENA.</p>
      <p>المشكلة التي حلّتها: Service AI 2 كان يتعثر في التعاملات القانونية المعقدة؛ الإصدار 3 يُحسّن الأسئلة الاستيضاحية، يدعم لهجات خليجية ومصرية مبسطة، يُقلّل التصعيد غير الضروري، مسار شركاء Sprinklr للوكالات، وتدريب على حدود الادعاءات الترويجية في الردود الآلية.</p>
      <p>القدرات الأساسية: قنوات متعددة؛ رد عربي؛ تصعيد ذكي؛ اقتراحات للوكلاء؛ تحليلات رضا.</p>
      <p>للمبدعين العرب: وكالة «خدمة موحّدة» — من يُفعّل Sprinklr Service لعلامة متعددة القنوات بـ1180–9900 دولار إعدادًا + 295–1180 دولار/شهر للتحسين يبني عقود صيانة حيث كل محادثة تبدأ بلغة العميل الحقيقية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Sprinklr Service AI 3 Arabic؟</h3>
        <ul>
          <li><strong>قاعدة معرفة + قنوات + AI + اختبار محادثات:</strong> 9–18 يومًا — 1180–9900 دولار/عميل.</li>
          <li><strong>تحسين الردود ومراجعة التصعيد شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 40 ردًا جاهزًا (شحن، استرداد، اشتراك):</strong> — 54–216 دولار/حزمة.</li>
          <li><strong>ورش «خدمة عملاء موحّدة بالعربية مع Sprinklr»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Sprinklr</span>
        <span class="tag">Service AI</span>
        <span class="tag">CX</span>
        <span class="tag">Omnichannel</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 01-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="01-12-2026 -- 12-AM.html">
          📰 1 ديسمبر 2026 — 12 منتصف الليل (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "01-12-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/01-12-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/01-12-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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