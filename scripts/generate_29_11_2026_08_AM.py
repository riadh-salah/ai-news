#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 29-11-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "29-11-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Salesforce Agentforce 3 Arabic · Klaviyo AI Marketing 3 Arabic · "
    "Dropbox Dash 3 Arabic · Freshworks Freddy AI 4 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Salesforce Agentforce 3 Arabic، Klaviyo AI Marketing 3 Arabic، Dropbox Dash 3 Arabic، Freshworks Freddy AI 4 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 29 نوفمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI العالمية</span>
      <h1>من Salesforce Agentforce 3 Arabic الذي يُغلق صفقةً ويُحدّث CRM قبل أن تبرد قهوتك، إلى Klaviyo AI Marketing 3 Arabic الذي يُكتب رسالة الصباح المناسبة لكل عميل في الخليج والمغرب، ومن Dropbox Dash 3 Arabic الذي يُجيب عن سؤالك من أي ملف في مؤسستك بلغة عربية واضحة، إلى Freshworks Freddy AI 4 Arabic الذي يُحلّ تذكرة دعم ويُلخّص المحادثة للمدير في دقائق — أربع قصص صباحية في 29 نوفمبر 2026 لروّاد الأعمال والوكالات الذين يريدون أدوات عالمية ودخلًا يُوقِظ الفرص مع أول ضوء!</h1>
      <p class="hero-sub">صباح المبيعات والتسويق والملفات والدعم: صفقاتك تتحرك، حملاتك تُخصّص، معرفتك تُبحث بذكاء، والعملاء يشعرون أن أحدهم يستمع. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — أسلوب يأسرك من أول عنوان.</p>
      <div class="hero-meta">
        <span>📅 29 نوفمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Salesforce Agentforce 3 Arabic: وكيل مبيعات يعمل معك — تأهيل، عروض، ومتابعات بالفصحى قبل الاجتماع التالي!</h2>
      <p class="article-lead">«ثلاثة عشر عميلًا محتملًا طرحوا أسئلة الليلة — ولم يُسجَّل أي منهم كفرصة حتى صباح اليوم». في 29 نوفمبر 2026، أطلقت <strong>Salesforce</strong> <strong>Salesforce Agentforce 3 Arabic</strong>: وكلاء ذكاء داخل منصة CRM يفهمون استفسارات الموقع والبريد وواتساب والدردشة، يُجيبون من قاعدة معرفة وكتب وموقعك بالفصحى المهنية، يُؤهلون الزائر حسب الميزانية والقطاع والجدول الزمني، يُنشئون فرصة ومهمة تلقائيًا، يُكتبون متابعات بريد ورسائل بصوت فريقك، يتكاملون مع Einstein وData Cloud وSlack، يُصعّدون للبشري مع ملخص عربي كامل، يُقيسون أي مسار يُغلق الصفقة، ويُرسلون «نشرة صباح الإيرادات» لرئيس المبيعات — لشركات B2B والخدمات والتعليم في MENA.</p>
      <p>المشكلة التي حلّتها: Agentforce 2 كان يخلط اللهجات ويُعيد نصوصًا عامة؛ الإصدار 3 يثبت persona لكل علامة، يحترم ساعات الرد، يدعم RTL في كل قناة، يقترح مسارات جاهزة (تأهيل، تجربة، تفاوض، تجديد)، مسار شركاء Salesforce MENA، وتدريب على حدود الوكيل في القطاعات المنظّمة.</p>
      <p>القدرات الأساسية: وكلاء عرب؛ تأهيل ذكي؛ متابعات آلية؛ تكامل CRM؛ تقارير صباحية.</p>
      <p>للمبدعين العرب: مكتب «مبيعات ذكية» — من يُفعّل Agentforce لشركة 20–400 مندوب بـ1560–13200 دولار إعدادًا + 390–1560 دولار/شهر للتحسين يخدم علامات تدفع إعلانات دون مسار متابعة منظم.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Salesforce Agentforce 3 Arabic؟</h3>
        <ul>
          <li><strong>قاعدة معرفة + وكلاء + تدفقات CRM + تدريب الفريق:</strong> 10–18 يومًا — 1560–13200 دولار/عميل.</li>
          <li><strong>مراجعة محادثات وتحسين الردود شهريًا:</strong> — 390–1560 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 وكلاء جاهزين (تأهيل، دعم، تجديد، upsell):</strong> — 88–352 دولار/حزمة.</li>
          <li><strong>ورش «مبيعات بالذكاء الاصطناعي بالعربية مع Agentforce»:</strong> — 54–216 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Salesforce</span>
        <span class="tag">CRM</span>
        <span class="tag">Agents</span>
        <span class="tag">Sales</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Klaviyo AI Marketing 3 Arabic: كل مشترك يستيقظ على رسالة له — توقيت، قناة، وعرض قبل الإفطار!</h2>
      <p class="article-lead">«أرسلنا حملة «جمعة بيضاء» لكل دول الخليج بنفس النص — وانخفض الفتح في عُمان بينما ارتفع في السعودية». في 29 نوفمبر 2026، أطلقت <strong>Klaviyo</strong> <strong>Klaviyo AI Marketing 3 Arabic</strong>: محرك تسويق يعتمد على البيانات يُحلّل شراء السلة والتطبيق والبريد وSMS وpush، يُختار أفضل قناة ووقت لكل مستخدم حسب المنطقة الزمنية، يُكتب نصوصًا بالفصحى أو أسلوبًا تجاريًا خفيفًا حسب إعدادات العلامة، يُقترح عروض استرداد سلة وترقية قبل الإلغاء، يُختبر عناوين صباحية مناسبة للعطل المحلية، يتكامل Shopify وWooCommerce وMeta وTikTok، يُنبّه عند تراجع شريحة محددة، ويُصدّر ملخص الحملة الصباحي للمسوّق — لتجارة إلكترونية واشتراكات وجمال في المنطقة.</p>
      <p>المشكلة التي حلّتها: Marketing 2 كان يُنتج رسائل طويلة لا تناسب push؛ الإصدار 3 يضبط الطول لكل قناة، يدعم محتوى RTL في كل قالب، يقترح segments جاهزة (VIP، شراء أول، سبات، إعادة تفعيل)، مسار شركاء Klaviyo للوكالات، وتدريب على قراءة الإيرادات المنسوبة لا معدلات فتح سطحية.</p>
      <p>القدرات الأساسية: تخصيص عربي؛ اختيار قناة؛ حملات ذكية؛ تنبيهات أداء؛ تكامل تجارة.</p>
      <p>للمبدعين العرب: استوديو «lifecycle تجاري» — من يُفعّل Klaviyo AI لمتجر أو تطبيق بـ1280–10800 دولار إعدادًا + 320–1280 دولار/شهر للتحسين يخدم علامات تبيع بالكمية دون رسائل شخصية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Klaviyo AI Marketing 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط متجر + segments + قوالب عربية + اختبار A/B:</strong> 8–16 يومًا — 1280–10800 دولار/عميل.</li>
          <li><strong>مراجعة أداء وتحديث نصوص القنوات شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 تدفقات جاهزة (ترحيب، سلة، VIP، win-back):</strong> — 76–304 دولار/حزمة.</li>
          <li><strong>ورش «تسويق بالبيانات بالعربية مع Klaviyo»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Klaviyo</span>
        <span class="tag">Email</span>
        <span class="tag">Marketing</span>
        <span class="tag">Ecommerce</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Dropbox Dash 3 Arabic: ابحث في كل ملفات شركتك بجملة عربية — إجابات، روابط، وملخصات فورية!</h2>
      <p class="article-lead">«المهندس يبحث عن عقد المورد من 2023 — وأضاع ساعتين بين Google Drive وSlack والبريد». في 29 نوفمبر 2026، أطلقت <strong>Dropbox</strong> <strong>Dropbox Dash 3 Arabic</strong>: مساعد بحث مؤسسي يفهم سؤالك بالعربية أو الإنجليزية، يبحث في Dropbox وGoogle Workspace وMicrosoft 365 وNotion وSlack وJira، يُلخّص المستندات الطويلة إلى نقاط تنفيذية، يُقترح الملف الصحيح مع مقتطف سياق، يحترم صلاحيات الوصول دون تسريب، يتكامل SSO وسياسات الاحتفاظ، يُنبّه عند تعارض نسختين من نفس العقد، يدعم RTL في العرض والملخص، ويُرسل «ملخص معرفة الصباح» للفرق التي تعتمد على وثائق متفرقة — لشركات تقنية واستشارات وقانونية 30–3000 موظف.</p>
      <p>المشكلة التي حلّتها: Dash 2 كان يُرجع نتائج إنجليزية فقط؛ الإصدار 3 يفهم مصطلحات عربية شائعة في العقود والمالية، يربط الإجابة بالمصدر، مسار شركاء Dropbox Enterprise، وتدريب على حوكمة البحث في البيانات الحساسة.</p>
      <p>القدرات الأساسية: بحث عربي؛ تلخيص مستندات؛ تكامل سحابي؛ صلاحيات؛ تقارير معرفة.</p>
      <p>للمبدعين العرب: باقة «مكتبة ذكية» — من يُفعّل Dash لشركة بـ980–8400 دولار إعدادًا + 245–980 دولار/شهر للصيانة يخدم فرقًا تخسر أيامًا أسبوعيًا في البحث اليدوي.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Dropbox Dash 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط مصادر + سياسات صلاحيات + تدريب الفرق:</strong> 6–14 يومًا — 980–8400 دولار/عميل.</li>
          <li><strong>مراجعة استعلامات شائعة وتحسين الفهرسة شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب سؤال عربي (عقود، موارد بشرية، مالية، مشاريع):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «إدارة المعرفة بالعربية مع Dropbox Dash»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Dropbox</span>
        <span class="tag">Search</span>
        <span class="tag">Knowledge</span>
        <span class="tag">Enterprise</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Freshworks Freddy AI 4 Arabic: الدعم يُجيب أولًا — تذاكر، محادثات، ورضا العميل بلغة واضحة!</h2>
      <p class="article-lead">«مئات التذاكر تتراكم بعد عطلة نهاية الأسبوع — والعملاء ينتظرون ردًا بالعربية يفهمونه». في 29 نوفمبر 2026، أطلقت <strong>Freshworks</strong> <strong>Freshworks Freddy AI 4 Arabic</strong>: مساعد ذكي داخل Freshdesk وFreshchat يقرأ تذاكر العملاء وسجل المحادثات ومركز المساعدة، يُقترح ردودًا بالفصحى أو باللهجة المصرية أو الخليجية حسب إعدادات العلامة، يُلخّص سلسلة شكاوى طويلة إلى خطوات حل، يُنفّذ إجراءات (استرداد، ترقية خطة، إعادة شحن) ضمن صلاحيات، يُصعّد للإنسان مع سياق عربي كامل، يتكامل Shopify وStripe وSlack، يُقيس رضا بعد كل تذكرة، يُولّد مقالات مساعدة من أسئلة متكررة، ويُرسل «تقرير صباح الخدمة» لمدير العمليات — لتجارة إلكترونية واتصالات وتعليم إلكتروني في MENA.</p>
      <p>المشكلة التي حلّتها: Freddy 3 كان يُكرر إجابات بلا تخصيص؛ الإصدار 4 يربط كل رد بسجل العميل، يدعم واتساب وبريد ودردشة موحدة، يقترح macros عربية للوكلاء، مسار شركاء Freshworks MENA، وتدريب على موازنة الأتمتة والتصعيد البشري.</p>
      <p>القدرات الأساسية: ردود عربية؛ تلخيص تذاكر؛ أتمتة إجراءات؛ قنوات متعددة؛ تقارير رضا.</p>
      <p>للمبدعين العرب: مكتب «دعم ذكي» — من يُفعّل Freddy AI لـ5–12 عميل دعم بـ840–7200 دولار إعدادًا + 210–840 دولار/شهر لكل عميل يبني دخلًا متكررًا مع مراكز تغرق في زمن الاستجابة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Freshworks Freddy AI 4 Arabic؟</h3>
        <ul>
          <li><strong>مركز مساعدة + تدفقات + تكامل قنوات + تدريب الوكلاء:</strong> 7–15 يومًا — 840–7200 دولار/عميل.</li>
          <li><strong>مراجعة جودة الردود وتحديث المقالات شهريًا:</strong> — 210–840 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 macro عربي (إرجاع، فواتير، تفعيل، حساب):</strong> — 56–224 دولار/حزمة.</li>
          <li><strong>ورش «تجربة دعم بالعربية مع Freddy AI»:</strong> — 40–160 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Freshworks</span>
        <span class="tag">Support</span>
        <span class="tag">Helpdesk</span>
        <span class="tag">CX</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 29-11-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="29-11-2026 -- 08-AM.html">
          📰 29 نوفمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "29-11-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/29-11-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/29-11-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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