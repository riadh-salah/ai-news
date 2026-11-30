#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 30-11-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "30-11-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "HubSpot Breeze AI 3 Arabic · Canva Magic Studio 4 Arabic · "
    "Shopify Sidekick 3 Arabic · Notion AI 3.5 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — HubSpot Breeze AI 3 Arabic، Canva Magic Studio 4 Arabic، Shopify Sidekick 3 Arabic، Notion AI 3.5 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 30 نوفمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من HubSpot Breeze AI 3 Arabic الذي يُحوّل رسالة واتساب من عميل إلى صفقة ومتابعة تلقائية قبل غروب الشمس، إلى Canva Magic Studio 4 Arabic الذي يُولّد هوية بصرية وحملات RTL من جملة عربية واحدة، ومن Shopify Sidekick 3 Arabic الذي يُدير مخزونك ووصف منتجاتك وإعلاناتك بلغة صاحب المتجر، إلى Notion AI 3.5 Arabic الذي يُحوّل أفكارك المتناثرة إلى خطة عمل وتقارير يفهمها فريقك فورًا — أربع قصص مسائية في 30 نوفمبر 2026 لمن يريد دخلًا من أدوات عالمية تُشعل المساء!</h1>
      <p class="hero-sub">مساء المبيعات والتصميم والتجارة الإلكترونية والمعرفة: عملاؤك يُرعَون، علامتك تتألق، متجرك يبيع والوثائق تُكتب من تلقاء نفسها. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 30 نوفمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>HubSpot Breeze AI 3 Arabic: عميلك يرسل «كم السعر؟» — الرد، الصفقة، والمتابعة تُنجز بالعربية قبل المغيب!</h2>
      <p class="article-lead">«عشرة عملاء محتملين على واتساب ولا أحد يرد بسرعة كافية — والصفقة تُسرق من المنافس». في 30 نوفمبر 2026، أطلقت <strong>HubSpot</strong> <strong>HubSpot Breeze AI 3 Arabic</strong>: طبقة ذكاء موحّدة فوق CRM والتسويق والمبيعات والخدمة، تفهم الرسائل بالفصحى واللهجات المبسطة، تُصنّف النية (شراء، شكوى، استفسار)، تُولّد ردًا بصوت علامتك، تُنشئ صفقة وتعيّنها لمسؤول المبيعات، تُجدول متابعة تلقائية، تُلخّص محادثة طويلة لمدير الفريق، تربط Meta وWhatsApp Business وGmail وLinkedIn، تحترم موافقة العميل وقوانين الخصوصية، تُقترح cross-sell من سجل الشراء، تُرسل «ملخص مساء المبيعات» للمدير، وتتكامل مع Shopify وZapier — لوكالات تسويق وشركات SaaS وعقارات وعيادات 10–500 موظف في MENA.</p>
      <p>المشكلة التي حلّتها: Breeze 2 كان أقوى في الإيميل الإنجليزي؛ الإصدار 3 يُعالج RTL في القوالب، يميّز بين «مهتم» و«يفاوض»، يدعم مسارات handoff للبشري بلمسة واحدة، مسار شركاء HubSpot Solutions، وتدريب على عدم الوعد بما لا تبيعه الشركة.</p>
      <p>القدرات الأساسية: CRM ذكي؛ ردود عربية؛ أتمتة مبيعات؛ تلخيص محادثات؛ تقارير مسائية.</p>
      <p>للمبدعين العرب: مكتب «مبيعات ذكية» — من يُفعّل Breeze لشركة 5–40 مستخدمًا بـ1280–10800 دولار إعدادًا + 320–1280 دولار/شهر للضبط يخدم فرقًا تخسر صفقات لبطء الرد.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من HubSpot Breeze AI 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط CRM + قنوات + قوالب رد + تدريب مبيعات:</strong> 8–16 يومًا — 1280–10800 دولار/عميل.</li>
          <li><strong>مراجعة جودة الردود وتحسين النبرة شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 20 مسار أتمتة (lead، متابعة، شكوى، تجديد):</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «مبيعات واتساب بالعربية مع Breeze»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">HubSpot</span>
        <span class="tag">CRM</span>
        <span class="tag">Sales</span>
        <span class="tag">WhatsApp</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Canva Magic Studio 4 Arabic: علامتك تُولد من جملة — شعار، بوستر، وفيديو RTL قبل أن تبرد القهوة!</h2>
      <p class="article-lead">«العميل يريد حملة كاملة غدًا — والمصمم مشغول وكل اقتراح يبدو مترجمًا». في 30 نوفمبر 2026، أطلقت <strong>Canva</strong> <strong>Canva Magic Studio 4 Arabic</strong>: استوديو تصميم ذكي يفهم اتجاه RTL والخطوط العربية، يُحوّل وصفًا مثل «مقهى فاخر في الرياض، ألوان ترابية، عرض رمضان» إلى هوية بصرية ومنشورات وستوري وفيديو قصير، يُولّد نصوص إعلانية بالفصحى أو لهجة محددة، يُقترح خطوطًا مقروءة على الجوال، يُعدّل الصور بإزالة خلفية وملء تلقائي، يُنشئ عروض تقديمية للعملاء، يتكامل Brand Kit وTeams، يحترم حقوق المحتوى ويُميّز AI-generated، يُصدّر بصيغ جاهزة للمطابع الرقمية، ويُرسل «حزمة المساء» للوكالة — لمنشئي محتوى ووكالات إعلان ومتاجر 1–200 شخص في المنطقة.</p>
      <p>المشكلة التي حلّتها: Magic Studio 3 كان يعكس ترتيب النص أحيانًا؛ الإصدار 4 يُثبت محاذاة RTL، يدعم أسماء علامات محلية في القوالب، يقترح نسب أبعاد لكل منصة عربية شائعة، مسار Canva Partners للوكالات، وتدريب على prompt بالعربية لنتائج ثابتة.</p>
      <p>القدرات الأساسية: تصميم عربي؛ فيديو قصير؛ هوية بصرية؛ نصوص إعلانية؛ تعاون فرق.</p>
      <p>للمبدعين العرب: استوديو «حملات سريعة» — من يبيع باقة 12 تصميمًا شهريًا بـ95–380 دولار/عميل باستخدام Magic Studio يضاعف الإنتاج دون توظيف مصمم بدوام كامل.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Canva Magic Studio 4 Arabic؟</h3>
        <ul>
          <li><strong>هوية + قوالب شهرية + Brand Kit + تدريب فريق:</strong> 4–10 أيام — 890–7600 دولار/عميل.</li>
          <li><strong>إنتاج حملات وتحديث قوالب شهريًا:</strong> — 95–380 دولار/عميل/شهر (اشتراك حملات).</li>
          <li><strong>حزمة 30 منشور جاهز (قصة، ريل، بنر):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «تصميم تسويقي بالعربية مع Canva AI»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Canva</span>
        <span class="tag">Design</span>
        <span class="tag">Brand</span>
        <span class="tag">Video</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Shopify Sidekick 3 Arabic: متجرك يفهمك — مخزون، أوصاف، وإعلانات من أمر عربي واحد!</h2>
      <p class="article-lead">«مئتا منتج بلا وصف جذاب — والإعلان يحرق الميزانية دون مبيعات». في 30 نوفمبر 2026، أطلقت <strong>Shopify</strong> <strong>Shopify Sidekick 3 Arabic</strong>: مساعد تجارة إلكترونية داخل لوحة Shopify يتحدث بالفصحى البسيطة، يُحسّن أوصاف المنتجات لSEO عربي، يُقترح عناوين وعروض موسمية (رمضان، العودة للمدارس)، يُحلّل مبيعات اليوم ويُنبّه على نقص مخزون، يُولّد إعلانات Meta وGoogle من كتالوجك، يُجيب «لماذا انخفض التحويل؟» بجمل واضحة، يتكامل مع بوابات دفع MENA وشركات شحن محلية، يحترم سياسات المحتوى ويمنع وعودًا مضللة، يُعدّ مسودة بريد حملة للعملاء، ويُرسل «تقرير مساء التاجر» — لمتاجر أزياء وإلكترونيات ومستحضرات 1–50 موظفًا في الخليج ومصر والمغرب.</p>
      <p>المشكلة التي حلّتها: Sidekick 2 كان يخلط بين اللهجات؛ الإصدار 3 يضبط لهجة العلامة، يربط inventory بالإعلانات تلقائيًا، مسار Shopify Partners العرب، وتدريب على قراءة مقاييس التحويل دون مصطلحات معقدة.</p>
      <p>القدرات الأساسية: أوصاف ذكية؛ إعلانات؛ مخزون؛ تحليل مبيعات؛ تقارير مسائية.</p>
      <p>للمبدعين العرب: وكالة «متاجر ناجحة» — من يُدير 3–15 متجرًا بـ720–6200 دولار إعدادًا + 180–720 دولار/شهر لكل متجر يبني دخلًا متكررًا من تجار يغرقون في التفاصيل التقنية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Shopify Sidekick 3 Arabic؟</h3>
        <ul>
          <li><strong>تهيئة متجر + أوصاف + إعلانات + تدريب التاجر:</strong> 5–12 يومًا — 720–6200 دولار/متجر.</li>
          <li><strong>تحسين تحويل ومخزون وإعلانات شهريًا:</strong> — 180–720 دولار/متجر/شهر.</li>
          <li><strong>حزمة 50 وصف منتج محسّن للبحث العربي:</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «تجارة إلكترونية بالعربية مع Sidekick»:</strong> — 40–160 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Shopify</span>
        <span class="tag">Ecommerce</span>
        <span class="tag">Retail</span>
        <span class="tag">Ads</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Notion AI 3.5 Arabic: فكرة على ورقة — خطة، مهام، وويكي فريق بالعربية في دقائق!</h2>
      <p class="article-lead">«الاجتماع انتهى والقرارات في ست ملاحظات مختلفة — ولا أحد يعرف الخطوة التالية». في 30 نوفمبر 2026، أطلقت <strong>Notion</strong> <strong>Notion AI 3.5 Arabic</strong>: مساعد معرفة داخل مساحات العمل يفهم الفصحى والعناوين المختلطة، يُحوّل ملاحظات الاجتماع إلى مهام مع مالك وموعد، يُولّد ويكي داخليًا من نقاط مبعثرة، يُلخّص مستندات طويلة لمدير ينقصه الوقت، يُقترح قاعدة بيانات لمتابعة عملاء أو محتوى، يُترجم مقاطع تقنية بين العربية والإنجليزية عند الحاجة، يتكامل Slack وGitHub وGoogle Drive، يحترم صلاحيات الصفحات، يدعم قوالب RTL في العروض، ويُرسل «مسودة مساء المشروع» لقائد الفريق — لفرق ناشئة واستشارات ووكالات 3–150 شخصًا.</p>
      <p>المشكلة التي حلّتها: Notion AI 3 كان ضعيفًا في الجداول العربية؛ الإصدار 3.5 يُثبت أعمدة RTL، يربط المهام بالأهداف الربعية، مسار Notion Consultants، وتدريب على هيكلة wiki لا تتحول إلى فوضى.</p>
      <p>القدرات الأساسية: تلخيص عربي؛ مهام تلقائية؛ ويكي ذكي؛ قواعد بيانات؛ تعاون فرق.</p>
      <p>للمبدعين العرب: استشارات «مساحة عمل ذكية» — من يُهيكل Notion AI لشركة 10–80 مستخدمًا بـ840–7200 دولار إعدادًا + 210–840 دولار/شهر للصيانة يخدم فرقًا تعيش في الفوضى المعلوماتية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Notion AI 3.5 Arabic؟</h3>
        <ul>
          <li><strong>هيكلة wiki + قواعد بيانات + قوالب اجتماع + تدريب:</strong> 6–14 يومًا — 840–7200 دولار/عميل.</li>
          <li><strong>تحديث مساحة ومراجعة ملخصات شهريًا:</strong> — 210–840 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب (OKR، CRM خفيف، محتوى، onboarding):</strong> — 48–192 دولار/حزمة.</li>
          <li><strong>ورش «إنتاجية فرق بالعربية مع Notion AI»:</strong> — 38–152 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Notion</span>
        <span class="tag">Productivity</span>
        <span class="tag">Wiki</span>
        <span class="tag">Teams</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 30-11-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="30-11-2026 -- 04-PM.html">
          📰 30 نوفمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "30-11-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/30-11-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/30-11-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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