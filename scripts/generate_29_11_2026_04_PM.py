#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 29-11-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "29-11-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Semrush AI Toolkit 4 Arabic · MuleSoft Anypoint AI 3 Arabic · "
    "Lattice AI HR 3 Arabic · Xero JAX AI 3 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Semrush AI Toolkit 4 Arabic، MuleSoft Anypoint AI 3 Arabic، Lattice AI HR 3 Arabic، Xero JAX AI 3 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 29 نوفمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من Semrush AI Toolkit 4 Arabic الذي يُحوّل كلماتك المفتاحية إلى خطة SEO وحملات ومحتوى يتصدر Google قبل أن يغرب النهار، إلى MuleSoft Anypoint AI 3 Arabic الذي يُربط CRM وفواتيرك ومتجرك في تدفق واحد بأمر عربي، ومن Lattice AI HR 3 Arabic الذي يُجيب الموظف عن المزايا والأداء بلسان بشري دافئ، إلى Xero JAX AI 3 Arabic الذي يُفسّر التدفق النقدي للمطاعم والعيادات ويُنبّهك على الفواتير المتأخرة — أربع قصص مسائية في 29 نوفمبر 2026 لروّاد الأعمال والوكالات الذين يريدون أدوات عالمية ودخلًا يُضيء ساعة الغروب!</h1>
      <p class="hero-sub">مساء التسويق والتكامل والموارد البشرية والمالية: حملاتك تُخطَّط، أنظمتك تتحدث، فريقك يشعر بالوضوح، وصفحاتك المالية تُروى بلغة بسيطة. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — أسلوب يأسرك من أول عنوان.</p>
      <div class="hero-meta">
        <span>📅 29 نوفمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Semrush AI Toolkit 4 Arabic: تسويق يُفكّر قبلك — كلمات مفتاحية، محتوى، ومنافسون بلمسة عربية!</h2>
      <p class="article-lead">«نكتب مقالاتًا طويلة ولا أحد يصل إلينا من البحث — والمنافس السعودي يسرق كل الكلمات الحارة». في 29 نوفمبر 2026، أطلقت <strong>Semrush</strong> <strong>Semrush AI Toolkit 4 Arabic</strong>: منصة ذكاء تسويقية تفهم سوق MENA، تُحلّل الكلمات المفتاحية بالعربية والإنجليزية معًا، تُقترح عناوين مقالات ومنشورات بصوت علامتك، تُرسم خريطة محتوى ربع سنوية، تُراقب ترتيب المنافسين في الخليج ومصر والمغرب، تُولّد meta descriptions وFAQ جاهزة للـ RTL، تُربط Google Ads وSearch Console ووسائل التواصل، تُنبّه عند سقوط صفحة مهمة، يُصدّر تقريرًا مسائيًا للمدير بالفصحى، وتتكامل مع WordPress وWebflow — لوكالات SEO ومتاجر إلكترونية وشركات خدمات تريد ظهورًا عضويًا حقيقيًا.</p>
      <p>المشكلة التي حلّتها: Toolkit 3 كان يُعيد نصوصًا إنجليزية مترجمة حرفيًا؛ الإصدار 4 يفهم المصطلحات المحلية (حجز، عروض رمضان، تمويل سيارات)، يضبط طول المحتوى لكل قناة، يقترح clusters جاهزة، مسار شركاء Semrush للوكالات العربية، وتدريب على قراءة intent وليس حجم البحث فقط.</p>
      <p>القدرات الأساسية: بحث عربي؛ خطط محتوى؛ تحليل منافسين؛ إعلانات ذكية؛ تقارير مسائية.</p>
      <p>للمبدعين العرب: استوديو «نمو عضوي» — من يُفعّل Semrush AI لعلامة 3–25 موقعًا بـ1180–10200 دولار إعدادًا + 295–1180 دولار/شهر للتحسين يخدم عملاء يدفعون إعلانات دون استراتيجية بحث منظمة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Semrush AI Toolkit 4 Arabic؟</h3>
        <ul>
          <li><strong>تدقيق SEO + خريطة محتوى + قوالب عربية + ربط Analytics:</strong> 10–18 يومًا — 1180–10200 دولار/عميل.</li>
          <li><strong>مراجعة ترتيب وتحديث مقالات شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 outline جاهز (مدونة، landing، FAQ):</strong> — 74–296 دولار/حزمة.</li>
          <li><strong>ورش «تسويق بحث بالعربية مع Semrush AI»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Semrush</span>
        <span class="tag">SEO</span>
        <span class="tag">Content</span>
        <span class="tag">Marketing</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>MuleSoft Anypoint AI 3 Arabic: أنظمتك تتكلّم مع بعضها — تكامل، أتمتة، وواجهات من جملة عربية!</h2>
      <p class="article-lead">«عندنا Shopify وOracle وWhatsApp وكل واحد يعيش في جزيرة — والفاتورة تُنسخ يدويًا ثلاث مرات». في 29 نوفمبر 2026، أطلقت <strong>Salesforce</strong> <strong>MuleSoft Anypoint AI 3 Arabic</strong>: مساعد تكامل يقرأ وصف العملية بالعربية، يُقترح APIs وconnectors جاهزة، يُولّد تدفقات Mule بأمان enterprise، يُختبر endpoints قبل الإنتاج، يُوثّق كل خطوة بالفصحى التقنية المبسطة، يُراقب الأخطاء ويُقترح إصلاحًا، يتكامل مع RPA وData Cloud، يحترم سياسات البيانات والتشفير، يُنبّه عند تعطّل sync ليلًا، ويُرسل «ملخص تكامل المساء» لمدير العمليات — لشركات تجارة ومالية وتعليم 80–5000 موظف في MENA.</p>
      <p>المشكلة التي حلّتها: Anypoint AI 2 كان يحتاج مهندس integration لكل سؤال؛ الإصدار 3 يُترجم «عندما يُدفع العميل أرسل إيصالًا عربيًا على واتساب» إلى flow كامل، يدعم مسارات migration من iPaaS قديمة، مسار شهادات MuleSoft للشركاء، وتدريب على governance دون إبطاء الابتكار.</p>
      <p>القدرات الأساسية: تكامل ذكي؛ توليد flows؛ مراقبة؛ توثيق عربي؛ حوكمة بيانات.</p>
      <p>للمبدعين العرب: مكتب «ربط الأنظمة» — من يُنفّذ 4–10 تكاملات لعميل بـ1450–12600 دولار إعدادًا + 360–1440 دولار/شهر للصيانة يخدم مؤسسات تكبر أسرع من قدرتها التقنية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من MuleSoft Anypoint AI 3 Arabic؟</h3>
        <ul>
          <li><strong>رسم خرائط أنظمة + flows + اختبار + تدريب IT:</strong> 14–28 يومًا — 1450–12600 دولار/عميل.</li>
          <li><strong>مراقبة وتطوير تدفقات جديدة شهريًا:</strong> — 360–1440 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب تكامل (دفع، مخزون، CRM، HR):</strong> — 80–320 دولار/حزمة.</li>
          <li><strong>ورش «أتمتة مؤسسية بالعربية مع MuleSoft»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">MuleSoft</span>
        <span class="tag">Integration</span>
        <span class="tag">API</span>
        <span class="tag">Enterprise</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Lattice AI HR 3 Arabic: موارد بشرية تُجيب بلطف — إجازات، أداء، وتطوير بلسان يفهمه كل موظف!</h2>
      <p class="article-lead">«مائة سؤال يوميًا في Slack: متى الإجازة؟ من يوافق؟ ما سياسة العمل عن بُعد؟ — وفريق HR منهك». في 29 نوفمبر 2026، أطلقت <strong>Lattice</strong> <strong>Lattice AI HR 3 Arabic</strong>: مساعد موارد بشرية داخل منصة Lattice يقرأ سياساتك ومخططات التطوير، يُجيب الموظف بالفصحى أو أسلوبًا وديًا حسب إعدادات الشركة، يُلخّص تقييمات الأداء إلى نقاط نمو عملية، يُقترح مسارات تعلم مرتبطة بالأهداف، يُذكّر المدير بمحادثات 1:1، يُحسب رصيد الإجازات بدقة، يتكامل Slack وTeams وEmail، يحترم الخصوصية ولا يكشف رواتب دون صلاحية، يُولّد «نشرة مساء الفريق» للمديرين، ويدعم قوانين العمل في دول الخليج ومصر — لشركات تقنية ووكالات 50–800 موظف.</p>
      <p>المشكلة التي حلّتها: Lattice AI 2 كان يُجيب من مستندات PDF قديمة؛ الإصدار 3 يُحدّث الإجابة عند تغيير السياسة، يفهم أسئلة حساسة ويُصعّد للبشري، مسار شركاء Lattice للاستشارات، وتدريب على tone of voice لكل علامة عمل.</p>
      <p>القدرات الأساسية: إجابات HR عربية؛ أداء وتطوير؛ تذكيرات مديرين؛ تكامل فرق؛ خصوصية.</p>
      <p>للمبدعين العرب: باقة «HR ذكي» — من يُفعّل Lattice AI لشركة 80–400 موظفًا بـ920–8000 دولار إعدادًا + 230–920 دولار/شهر للتحديث يخدم شركات نمو سريع في MENA.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Lattice AI HR 3 Arabic؟</h3>
        <ul>
          <li><strong>سياسات + قاعدة معرفة + تدفقات أداء + تدريب مديرين:</strong> 8–16 يومًا — 920–8000 دولار/عميل.</li>
          <li><strong>مراجعة إجابات وتحديث سياسات شهريًا:</strong> — 230–920 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قوالب محادثة (إجازة، ترقية، remote، onboarding):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «تجربة موظف بالعربية مع Lattice AI»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Lattice</span>
        <span class="tag">HR</span>
        <span class="tag">People</span>
        <span class="tag">Performance</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Xero JAX AI 3 Arabic: محاسبك الرقمي يشرح لك الربح — فواتير، ضرائب، وتدفق نقدي بلغة المالك!</h2>
      <p class="article-lead">«الشهر انتهى ولا أعرف إن كنا رابحين — الجداول تُرهبني والمحاسب غير متاح». في 29 نوفمبر 2026، أطلقت <strong>Xero</strong> <strong>Xero JAX AI 3 Arabic</strong>: مساعد مالي داخل Xero يتحدث بالفصحى البسيطة، يُصنّف المصروفات والإيرادات تلقائيًا، يُفسّر هامش الربح والتدفق النقدي في جمل قصيرة، يُطابق الفواتير مع المدفوعات البنكية، يُنبّه على فواتير عملاء متأخرة ومصروفات مكررة، يُقترح ضبط مخزون للمتاجر الصغيرة، يُحضّر ملخصًا لمحاسب خارجي أو هيئة ضريبية، يتكامل Stripe وPayPal ومتاجر إلكترونية، يدعم عملات MENA، ويُرسل «تقرير مساء المالك» على البريد أو واتساب — للمطاعم والعيادات والمقاولين والمتاجر 5–80 موظفًا.</p>
      <p>المشكلة التي حلّتها: JAX 2 كان يخلط المصطلحات المحاسبية؛ الإصدار 3 يُترجم كل رقم إلى قرار («ادفع الموردين غدًا»، «اطلب دفعة من العميل X»)، مسار شركاء Xero للمحاسبين العرب، وتدريب على قراءة التقارير دون Excel معقد.</p>
      <p>القدرات الأساسية: تصنيف ذكي؛ شرح عربي؛ مطابقة بنكية؛ تنبيهات مالية؛ تقارير مسائية.</p>
      <p>للمبدعين العرب: مكتب «مالية مبسطة» — من يُفعّل Xero JAX لـ6–20 عميل SMB بـ680–5800 دولار إعدادًا + 170–680 دولار/شهر لكل عميل يبني دخلًا متكررًا مع أصحاب أعمال يخافون الأرقام.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Xero JAX AI 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط بنك + فواتير + قواعد تصنيف + تدريب المالك:</strong> 5–12 يومًا — 680–5800 دولار/عميل.</li>
          <li><strong>مراجعة أرقام وتقارير شهرية:</strong> — 170–680 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 تقارير جاهزة (ربح، ضريبة، رواتب، مخزون):</strong> — 52–208 دولار/حزمة.</li>
          <li><strong>ورش «قراءة أرقام عملك بالعربية مع Xero JAX»:</strong> — 38–152 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Xero</span>
        <span class="tag">Accounting</span>
        <span class="tag">SMB</span>
        <span class="tag">Finance</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 29-11-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="29-11-2026 -- 04-PM.html">
          📰 29 نوفمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "29-11-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/29-11-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/29-11-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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