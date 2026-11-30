#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 30-11-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "30-11-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Atlassian Rovo 3 Arabic · Zoom AI Companion 3 Arabic · "
    "monday.com AI Blocks 3 Arabic · Intercom Fin 3 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Atlassian Rovo 3 Arabic، Zoom AI Companion 3 Arabic، monday.com AI Blocks 3 Arabic، Intercom Fin 3 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 30 نوفمبر 2026 | 08 صباحاً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI العالمية</span>
      <h1>من Atlassian Rovo 3 Arabic الذي يُجيب عن «أين وصل مشروع الرياض؟» من Jira وConfluence بلغة مدير عربي، إلى Zoom AI Companion 3 Arabic الذي يُلخّص اجتماعك ويُرسل مهام الفريق قبل أن تغلق الكاميرا، ومن monday.com AI Blocks 3 Arabic الذي يُحوّل وصفًا عربيًا بسيطًا إلى لوحة مشاريع حيّة مع تذكيرات وتقارير، إلى Intercom Fin 3 Arabic الذي يُعالج تذاكر الدعم بالعربية ويُسلّمها للإنسان عند الحاجة — أربع قصص صباحية في 30 نوفمبر 2026 لمن يريد دخلًا مبنيًا على أدوات عالمية تُوقظ الفريق مع أول فنجان قهوة!</h1>
      <p class="hero-sub">صباح العمليات والاجتماعات والمشاريع والدعم: مؤسستك تفهم السؤال بالعربية، اجتماعاتك لا تضيع في التدوينات، لوحاتك تُبنى من الكلام، وعملاؤك يشعرون أن أحدًا يسمعهم فورًا. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 30 نوفمبر 2026</span>
        <span>☀️ 08 صباحاً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Atlassian Rovo 3 Arabic: اسأل مؤسستك بالعربية — إجابة من Jira وConfluence والبريد في ثوانٍ!</h2>
      <p class="article-lead">«مدير المشاريع ينتظر ساعة على Slack ليعرف من يعيق الإطلاق — والوثيقة مدفونة في Confluence منذ أسبوع». في 30 نوفمبر 2026، أطلقت <strong>Atlassian</strong> <strong>Atlassian Rovo 3 Arabic</strong>: طبقة الذكاء الموحّدة فوق Jira وConfluence وBitbucket وTrello وAtlassian Home، تفهم الأسئلة بالفصحى ولهجات مبسطة، تُجمع السياق من التذاكر والصفحات والمرفقات، تُبرز التعارضات بين المهام والمواعيد، تُقترح الخطوة التالية بصيغة قابلة للنسخ، تُنشئ مسودات تحديث حالة بالعربية، تحترم صلاحيات المستخدم والفرق، تتكامل مع Slack وMicrosoft Teams وGoogle Meet، تدعم وكلاء Rovo Agents لتشغيل سير متكرر، ويُرسل ملخصًا صباحيًا لقائد المشروع — لشركات تقنية وتطوير عقاري وتجزئة 50–5000 موظف في المنطقة.</p>
      <p>المشكلة التي حلّتها: Rovo 2 كان أقوى في الإنجليزية التقنية؛ الإصدار 3 يُعالج مصطلحات عربية للمشاريع المحلية، يربط أهداف OKR بالمهام اليومية، يُقلّل البحث اليدوي بنسبة كبيرة في التجارب المبكرة، يدعم Atlassian Guard للبيانات الحساسة، مسار شركاء Solution Partners للتنفيذ، وتدريب على حدود الثقة عند الربط مع أنظمة خارجية عبر Forge.</p>
      <p>القدرات الأساسية: بحث مؤسسي عربي؛ وكلاء Rovo؛ ملخصات مشاريع؛ مسودات حالة؛ حوكمة صلاحيات.</p>
      <p>للمبدعين العرب: مكتب «عمليات Atlassian الذكية» — من يُفعّل Rovo لـ3–8 فرق بـ1350–11400 دولار إعدادًا + 338–1350 دولار/شهر للضبط يخدم شركات تضيع أيامًا في تتبع المشاريع يدويًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Atlassian Rovo 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط مساحات + قوالب أسئلة + تدريب قادة فرق:</strong> 8–16 يومًا — 1350–11400 دولار/عميل.</li>
          <li><strong>مراجعة دقة الإجابات وتحديث المعجم شهريًا:</strong> — 338–1350 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 سؤال تنفيذي جاهز (تسليم، مخاطر، موارد):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «إدارة معرفة بالعربية مع Rovo»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Atlassian</span>
        <span class="tag">Rovo</span>
        <span class="tag">Jira</span>
        <span class="tag">Knowledge</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Zoom AI Companion 3 Arabic: الاجتماع ينتهي — المهام والملخص بالعربية تصل قبل رنين الهاتف التالي!</h2>
      <p class="article-lead">«انتهت الساعة ولا أحد يتذكر مَن يتولى عرض الميزانية — والتسجيل طويل كفيلم». في 30 نوفمبر 2026، أطلقت <strong>Zoom</strong> <strong>Zoom AI Companion 3 Arabic</strong>: مساعد اجتماعات محسّن للفصحى المهنية، يُلخّص النقاش في فقرات واضحة، يستخرج بنود العمل مع المالك والموعد، يُترجم ملخصًا سريعًا بين العربية والإنجليزية عند الحاجة، يُولّد مسودة بريد متابعة للحضور، يُجيب على «ماذا قُرّر بخصوص…؟» من سجل الاجتماع، يعمل على Zoom Meetings وZoom Phone وTeam Chat، يحترم إعدادات الخصوصية والتسجيل، يتكامل مع Microsoft 365 وGoogle Workspace وSalesforce، ويُرسل تقريرًا أسبوعيًا لمدير العمليات — لفرق مبيعات وقانونية واستشارات في الخليج ومصر.</p>
      <p>المشكلة التي حلّتها: الإصدار 2 كان يُخطئ أحيانًا في أسماء الأشخاص العربية؛ الإصدار 3 يُحسّن التعرف على الكيانات المحلية، يُميّز بين قرار واقتراح، يدعم قوالب ملخص لاجتماعات مجلس إدارة ومراجعات أداء، مسار شركاء Zoom للتنفيذ، وتدريب على سياسات عدم تخزين محتوى حساس في مناطق منظّمة.</p>
      <p>القدرات الأساسية: ملخص عربي؛ مهام تلقائية؛ بريد متابعة؛ أسئلة على التسجيل؛ تكامل CRM.</p>
      <p>للمبدعين العرب: خدمة «اجتماعات بلا ضياع» — من يُضبط AI Companion لمؤسسة 80–800 موظفًا بـ980–8200 دولار إعدادًا + 245–980 دولار/شهر للمراجعة يبيع وقتًا تنفيذيًا ثمينًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Zoom AI Companion 3 Arabic؟</h3>
        <ul>
          <li><strong>قوالب ملخص + صلاحيات + تدريب 4 أنواع اجتماعات:</strong> 5–12 يومًا — 980–8200 دولار/عميل.</li>
          <li><strong>مراجعة دقة المهام وتحسين القوالب شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب جاهزة (مبيعات، مجلس، onboarding، دعم):</strong> — 49–196 دولار/حزمة.</li>
          <li><strong>ورش «اجتماعات منتجة بالعربية مع Zoom AI»:</strong> — 45–180 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Zoom</span>
        <span class="tag">AI Companion</span>
        <span class="tag">Meetings</span>
        <span class="tag">Productivity</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>monday.com AI Blocks 3 Arabic: صِف مشروعك بالعربية — لوحة أعمدة وتذكيرات وتقارير تُبنى أمامك!</h2>
      <p class="article-lead">«نريد لوحة لمتابعة حملة رمضان والمخزون والدعم — والفريق ينتظر أسبوعًا على مستشار». في 30 نوفمبر 2026، أطلقت <strong>monday.com</strong> <strong>monday.com AI Blocks 3 Arabic</strong>: كتل ذكاء داخل monday work management تفهم وصفًا عربيًا للعملية، تُقترح أعمدة وحالات وأتمتة، تُولّد Dashboard للمدير بلغة أرقام واضحة، تكتب تحديثات حالة للعميل الداخلي، تربط Slack وGmail وZendesk، تُنبّه عند تأخر مرحلة حرجة، تدعم WorkForms بالعربية، تحترم أدوار العرض والتحرير، وتُصدّر تقريرًا أسبوعيًا PDF — لوكالات تسويق ومقاولات وتجارة إلكترونية في MENA.</p>
      <p>المشكلة التي حلّتها: AI Blocks 2 كان يحتاج إنجليزية تقنية للوصف الدقيق؛ الإصدار 3 يقبل جملًا عربية طبيعية، يُقترح قوالب قطاعية (عقارات، فعاليات، تجزئة)، يقلّل أخطاء الأتمتة بمراجعة قبل التفعيل، مسار شركاء monday للمنطقة، وتدريب على تصميم لوحات قابلة لإعادة البيع كقوالب.</p>
      <p>القدرات الأساسية: بناء لوحات من النص؛ أتمتة؛ تقارير؛ نماذج عربية؛ تكاملات.</p>
      <p>للمبدعين العرب: استوديو «لوحات جاهزة» — من يبيع 6–15 قالبًا قطاعيًا مُفعّلًا بـ AI Blocks بـ720–6080 دولار/عميل + 180–720 دولار/شهر للصيانة يحوّل monday إلى منتج خدمة متكرر.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من monday.com AI Blocks 3 Arabic؟</h3>
        <ul>
          <li><strong>ورشة اكتشاف + لوحة + أتمتة + تدريب:</strong> 6–14 يومًا — 720–6080 دولار/عميل.</li>
          <li><strong>تحديث الأعمدة والتنبيهات شهريًا:</strong> — 180–720 دولار/عميل/شهر.</li>
          <li><strong>سوق قوالب (تسويق، HR، مخزون) بـ 35–140 دولار/قالب:</strong> — دخل سلبي.</li>
          <li><strong>دورات «إدارة عمل بالعربية مع monday AI»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">monday.com</span>
        <span class="tag">AI Blocks</span>
        <span class="tag">Workflow</span>
        <span class="tag">Templates</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Intercom Fin 3 Arabic: تذكرة دعم بالعربية — إجابة فورية، تصعيد ذكي، ورضا يُقاس ليلًا!</h2>
      <p class="article-lead">«العميل يسأل عن الشحن إلى جدة الساعة 11 ليلًا — والبوت يرد إنجليزية جامدة». في 30 نوفمبر 2026، أطلقت <strong>Intercom</strong> <strong>Intercom Fin 3 Arabic</strong>: وكيل دعم محادثي يقرأ مركز المساعدة والسياسات بفصحى ولهجات خليجية مبسطة، يُجيب بمصادر مُقتبسة، يُحوّل للموظف مع ملخص عربي كامل، يُقترح ردودًا للوكلاء أثناء المحادثة، يُصنّف المشاعر ويُنبّه عند غضب متكرر، يتكامل مع Shopify وStripe وHubSpot، يدعم WhatsApp وMessenger والموقع، يحترم GDPR وخيارات عدم التسجيل، ويُرسل تقرير CSAT ووقت الحل — لعلامات SaaS وتجارة إلكترونية وتمويل استهلاكي.</p>
      <p>المشكلة التي حلّتها: Fin 2 كان يتعثر في التعاملات المالية المعقدة؛ الإصدار 3 يُحسّن الأسئلة الاستيضاحية، يدعم مسارات استرداد واشتراك بلغة قانونية مبسطة، يُقلّل التصعيد غير الضروري، مسار شركاء Intercom للوكالات، وتدريب على حدود الادعاءات في الأسواق المنظّمة.</p>
      <p>القدرات الأساسية: دعم عربي؛ تصعيد بملخص؛ اقتراحات للوكلاء؛ قنوات متعددة؛ تحليلات رضا.</p>
      <p>للمبدعين العرب: وكالة «دعم ذكي» — من يُفعّل Fin لمتجر أو تطبيق بـ1100–9200 دولار إعدادًا + 275–1100 دولار/شهر للتحسين يبني MRR حيث كل محادثة تبدأ بلغة العميل الحقيقية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Intercom Fin 3 Arabic؟</h3>
        <ul>
          <li><strong>مركز مساعدة + Fin + اختبار محادثات + تدريب:</strong> 7–15 يومًا — 1100–9200 دولار/عميل.</li>
          <li><strong>تحسين الإجابات ومراجعة التصعيد شهريًا:</strong> — 275–1100 دولار/عميل/شهر.</li>
          <li><strong>حزمة 50 سؤالاً شائعًا جاهزًا (شحن، فواتير، إلغاء):</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «دعم عملاء بالعربية مع Intercom Fin»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Intercom</span>
        <span class="tag">Fin</span>
        <span class="tag">Support</span>
        <span class="tag">CX</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 30-11-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="30-11-2026 -- 08-AM.html">
          📰 30 نوفمبر 2026 — 08 صباحاً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "30-11-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/30-11-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/30-11-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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