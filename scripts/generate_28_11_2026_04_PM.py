#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 28-11-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "28-11-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "PandaDoc AI Rooms 3 Arabic · Braze Sage AI 3 Arabic · "
    "HubSpot Customer Agent 2 Arabic · Synthesia AI Video Avatars 3 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — PandaDoc AI Rooms 3 Arabic، Braze Sage AI 3 Arabic، HubSpot Customer Agent 2 Arabic، Synthesia AI Video Avatars 3 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 28 نوفمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من PandaDoc AI Rooms 3 Arabic الذي يُحوّل عرضًا عربيًا إلى غرفة صفقة تُوقَّع قبل أن يغادر العميل المكتب، إلى Braze Sage AI 3 Arabic الذي يُختار الرسالة والتوقيت والقناة لكل مشترك في MENA، ومن HubSpot Customer Agent 2 Arabic الذي يُجيب ويُؤهّل ويُحدّث CRM في محادثة واحدة بالفصحى، إلى Synthesia AI Video Avatars 3 Arabic الذي يُنتج فيديو تدريبًا أو مبيعات بصوت عربي أصيل خلال دقائق — أربع قصص مسائية في 28 نوفمبر 2026 لروّاد الأعمال والوكالات الذين يريدون أدوات عالمية ودخلًا يُضيء ساعة الغروب!</h1>
      <p class="hero-sub">مساء الصفقات والولاء والمحادثات والفيديو: عروضك تُغلق، قنواتك تتحدث، العملاء يشعرون بالاهتمام، والمحتوى المرئي يُبنى دون استوديو. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — أسلوب يأسرك من أول عنوان.</p>
      <div class="hero-meta">
        <span>📅 28 نوفمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>PandaDoc AI Rooms 3 Arabic: غرفة الصفقة تُغلق وحدها — عرض، توقيع، ومتابعة بلسان مهندس المبيعات!</h2>
      <p class="article-lead">«أرسلنا عرض السعر بالبريد — والعميل فتحه مرة واختفى في الظل». في 28 نوفمبر 2026، أطلقت <strong>PandaDoc</strong> <strong>PandaDoc AI Rooms 3 Arabic</strong>: تجربة «غرفة صفقة» ذكية تُجمع العرض والعقد والملحقات والفيديو التعريفي في رابط واحد RTL، تُكتب نصوص العرض من brief عربي مع أسعار وجداول دفع، تُخصّص الصفحة حسب قطاع العميل (تعليم، لوجستيات، تقنية)، تُتتبع من فتح الملف ومن قرأ البند الحرج، تُرسل تذكيرات واتساب وبريد بصوت فريقك، تُقترح خصمًا أو ملحقًا عند التعثر، تتكامل HubSpot وSalesforce وStripe للدفع المسبق، تُولّد ملخصًا عربيًا للمدير عن حرارة الصفقة، وتدعم التوقيع الإلكتروني والهوية المحلية — لوكالات B2B ومقدمي الخدمات في الخليج ومصر والمغرب.</p>
      <p>المشكلة التي حلّتها: Rooms 2 كان يُنتج نصوصًا عامة بلا قيمة مضافة واضحة؛ الإصدار 3 يقرأ ملف العميل في CRM، يُميّز بين عرض أولي وعقد نهائي، يدعم بنود امتثال عربية شائعة، يُنبّه عند بند قد يحتاج مراجعة قانونية، مسار شركاء PandaDoc MENA، وتدريب على ربط الدفعات المرحلية مع حالة التوقيع.</p>
      <p>القدرات الأساسية: غرف صفقات عربية؛ تتبع تفاعل؛ تذكيرات ذكية؛ توقيع ودفع؛ تكامل CRM.</p>
      <p>للمبدعين العرب: استوديو «أغلق الصفقة بالعربية» — من يُبني 5–15 غرفة صفقة لعميل بـ980–8200 دولار إعدادًا + 195–780 دولار/شهر للتحسين يخدم فرق مبيعات تخسر الوقت في متابعة PDF مبعثرة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من PandaDoc AI Rooms 3 Arabic؟</h3>
        <ul>
          <li><strong>قوالب عرض + غرف صفقة + ربط CRM ودفع:</strong> 5–12 يومًا — 980–8200 دولار/عميل.</li>
          <li><strong>اختبار عناوين وتذكيرات وتحسين التوقيع شهريًا:</strong> — 195–780 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 غرف جاهزة (SaaS، استشارات، تعليم، عقار):</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «أغلق الصفقة بالعربية مع PandaDoc AI Rooms»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">PandaDoc</span>
        <span class="tag">Sales</span>
        <span class="tag">Contracts</span>
        <span class="tag">RTL</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Braze Sage AI 3 Arabic: رسالة واحدة لكل عميل — توقيت، قناة، ولهجة قبل موجة الغروب!</h2>
      <p class="article-lead">«نرسل نفس الحملة للمليون مشترك — ونستغرب من انخفاض الفتح في جدة واستمراره في القاهرة». في 28 نوفمبر 2026، أطلقت <strong>Braze</strong> <strong>Braze Sage AI 3 Arabic</strong>: منصة قرار تسويقي تُحلّل سلوك الشراء والتطبيق والبريد وSMS وواتساب، تُختار أفضل قناة لكل مستخدم، تُكتب نصوص push وبريد ورسائل داخل التطبيق بالفصحى أو اللهجة المهنية المضبوطة، تُقترح عروض ترقية واسترداد قبل الإلغاء، تُختبر تلقائيًا عناوين مسائية مناسبة لرمضان والعطل المحلية، تتكامل Shopify وMagento وتطبيقات الجوال، تُنبّه عند تراجع cohort محدد، وتُصدّر «ملخص مساء الحملة» للمسوّق — للتجارة الإلكترونية والبنوك الرقمية والتطبيقات في MENA.</p>
      <p>المشكلة التي حلّتها: Sage 2 كان يُكرر صياغات ولا يفصل بين خليجي ومصري في نفس القالب؛ الإصدار 3 يثبت persona لكل شريحة، يحترم ساعات هدوء الإرسال، يدعم محتوى RTL في كل قناة، يُقترح journeys جاهزة (تسجيل، تفعيل، إعادة شراء)، مسار شركاء Braze للوكالات، وتدريب على قراءة lift الحقيقي لا vanity metrics.</p>
      <p>القدرات الأساسية: تخصيص عربي؛ اختيار قناة؛ journeys ذكية؛ تنبيهات أداء؛ تكامل متاجر.</p>
      <p>للمبدعين العرب: مكتب «ولاء ذكي» — من يُفعّل Sage لمتجر 50 ألف–2 مليون عميل بـ1650–14200 دولار + 420–1680 دولار/شهر للتحسين يخدم علامات تدفع إعلانات دون lifecycle منظم.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Braze Sage AI 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط بيانات + journeys + اختبار A/B عربي:</strong> 10–18 يومًا — 1650–14200 دولار/عميل.</li>
          <li><strong>مراجعة أداء وتحديث نصوص القنوات شهريًا:</strong> — 420–1680 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 journeys جاهزة (تفعيل، سلة مهجورة، VIP، إعادة تفعيل):</strong> — 88–352 دولار/حزمة.</li>
          <li><strong>ورش «تسويق lifecycle بالعربية مع Braze Sage»:</strong> — 54–216 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Braze</span>
        <span class="tag">Marketing</span>
        <span class="tag">Lifecycle</span>
        <span class="tag">Personalization</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>HubSpot Customer Agent 2 Arabic: وكيل يتحدث مع عميلك — إجابة، تأهيل، وتحديث CRM في جلسة واحدة!</h2>
      <p class="article-lead">«زائر الموقع طرح سؤالًا بالعربية الساعة الرابعة مساءً — وانصرف لأن الرد تأخر ولم يُسجّل كفرصة». في 28 نوفمبر 2026، أطلقت <strong>HubSpot</strong> <strong>HubSpot Customer Agent 2 Arabic</strong>: وكيل محادثة مدمج في Marketing Hub وService Hub يفهم أسئلة ما قبل البيع والدعم، يُجيب من قاعدة معرفة وكتب وموقعك بالفصحى الواضحة، يُؤهّل الزائر (الميزانية، التوقيت، القطاع) ويُنشئ deal تلقائيًا، يُحوّل للبشري عند طلب معقّد مع ملخص عربي كامل، يتكامل مع البريد وواتساب والدردشة، يحترم GDPR وسياسات الاحتفاظ، يُقيس أي سؤال يُغلق الصفقة وأي رد يزيد التصعيد، ويُرسل تقريرًا مسائيًا لرئيس المبيعات — للشركات الناشئة والوكالات 10–500 موظف على HubSpot.</p>
      <p>المشكلة التي حلّتها: الإصدار الأول كان chatbot بلا سياق CRM؛ الإصدار 2 يربط كل رد بسجل الاتصالات، يدعم لهجة مهنية خليجية ومصرية حسب إعداد العلامة، يُنبّه عند ادعاء تسعير غير معتمد، مسار شريك HubSpot Solutions، وتدريب على حدود الوكيل في القطاعات المنظّمة.</p>
      <p>القدرات الأساسية: محادثة عربية؛ تأهيل تلقائي؛ تكامل CRM؛ تصعيد ذكي؛ تحليل مسائية.</p>
      <p>للمبدعين العرب: باقة «وكيل HubSpot ليلة الذروة» — من يُفعّل Customer Agent لـ4–8 عملاء بـ880–6400 دولار إعدادًا + 220–880 دولار/شهر لكل عميل يبني دخلًا متكررًا مع فرق تخسر زيارات الموقع المسائية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من HubSpot Customer Agent 2 Arabic؟</h3>
        <ul>
          <li><strong>قاعدة معرفة + تدفق تأهيل + اختبار محادثات:</strong> 6–14 يومًا — 880–6400 دولار/عميل.</li>
          <li><strong>مراجعة نية المستخدم وتحسين الردود شهريًا:</strong> — 220–880 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 سيناريو حوار (تسعير، demo، دعم، إلغاء):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «مبيعات ودعم ذكيان بالعربية مع HubSpot»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">HubSpot</span>
        <span class="tag">Agent</span>
        <span class="tag">CRM</span>
        <span class="tag">Chat</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Synthesia AI Video Avatars 3 Arabic: فيديو احترافي بصوت عربي — تدريب، مبيعات، وonboarding دون استوديو!</h2>
      <p class="article-lead">«العميل يريد فيديو تعريفًا بالمنتج بالعربية غدًا — والاستوديو محجوز لأسبوعين». في 28 نوفمبر 2026، أطلقت <strong>Synthesia</strong> <strong>Synthesia AI Video Avatars 3 Arabic</strong>: منصة فيديو ذكية تُحوّل نصًا عربيًا إلى مقدّم افتراضي يتحدث بإيقاع طبيعي، تدعم فصحى مهنية وأنماط صوت خليجية ومصرية معتدلة، تُولّد شرائح وعناوين وانتقالات متوافقة مع هوية العلامة، تُترجم وتحوّل فيديو إنجليزي إلى نسخة عربية مزامنة، تتكامل LMS وHubSpot وYouTube، تُنبّه عند نطق مصطلح تقني يحتاج مراجعة، تُصدّر SRT عربي، وتُقيس أي فيديو يُكمله المتدرب — للموارد البشرية والمبيعات والتعليم عبر الإنترنت في المنطقة.</p>
      <p>المشكلة التي حلّتها: Avatars 2 كان يبدو روبوتيًا في الحركة والنطق الطويل؛ الإصدار 3 يُحسّن إيماءات الوجه، يدعم تقسيم النص لجمل قصيرة، قوالب «تدريب أسبوع أول» و«pitch عميل» و«سياسة موارد بشرية»، مسار شركاء Synthesia للوكالات، وتدريب على حقوق الصورة والموافقات الداخلية.</p>
      <p>القدرات الأساسية: أفاتار عربي؛ قوالب جاهزة؛ ترجمة فيديو؛ تكامل تعليم؛ تحليل مشاهدة.</p>
      <p>للمبدعين العرب: استوديو «فيديو بدون كاميرا» — من يُنتج 8–24 فيديو شهريًا لعميل بـ720–5800 دولار/شهر أو 180–1450 دولار/فيديو يخدم شركات تؤجّل التدريب لغياب محتوى مرئي عربي.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Synthesia AI Video Avatars 3 Arabic؟</h3>
        <ul>
          <li><strong>سكربت + أفاتار + هوية بصرية + نشر:</strong> 2–6 أيام/فيديو — 180–1450 دولار/فيديو.</li>
          <li><strong>اشتراك إنتاج شهري (تدريب، مبيعات، مساعدة):</strong> — 720–5800 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 فيديوهات onboarding عربي جاهزة:</strong> — 95–380 دولار/حزمة.</li>
          <li><strong>ورش «محتوى فيديو عربي بسرعة مع Synthesia»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Synthesia</span>
        <span class="tag">Video</span>
        <span class="tag">Training</span>
        <span class="tag">Avatars</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 28-11-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="28-11-2026 -- 04-PM.html">
          📰 28 نوفمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "28-11-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/28-11-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/28-11-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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