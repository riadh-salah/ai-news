#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 03-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "03-12-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Salesforce AIforce MCP Arabic · Vercel MCP AI Gateway Arabic · "
    "Claude Managed Agents Bedrock Arabic · Gemini 4 Live Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Salesforce AIforce MCP Arabic، Vercel MCP AI Gateway Arabic، Claude Managed Agents Bedrock Arabic، Gemini 4 Live Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 3 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من Salesforce AIforce MCP Arabic الذي يُدخل بيانات العملاء ومهارات CRM إلى وكلاء Legora وLovable وGamma دون مغادرة تطبيقهم، إلى Vercel MCP AI Gateway Arabic الذي يُشغّل نصًا وصورًا وقراراتًا واستخراجًا من جلسة وكيل واحدة، ومن Claude Managed Agents Bedrock Arabic الذي يعمل ساعات ويحفظ تقدّمه تحت IAM وCloudTrail، إلى Gemini 4 Live Arabic الذي يُقلّص زمن أول صوت بأكثر من ثلاثة أضعاف ويُفعّل فيديو استباقيًا وأكثر من ألفي صوت — أربع قصص مسائية في 3 ديسمبر 2026 لمن يريد دخلًا من تكامل المؤسسات وبوابات النماذج والوكلاء الطويلة والتفاعل الصوتي الحي!</h1>
      <p class="hero-sub">مساء الربط والسرعة والاستمرارية والصوت: CRM داخل التطبيق الذي تستخدمه، أربع أدوات Gateway في MCP دون مفتاح منفصل، وكيل Claude يعود من حيث توقّف، وGemini Live يترجم ويتكلّم ويرى. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 3 ديسمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Salesforce AIforce MCP Arabic: بوابة واحدة — بيانات العملاء ومهارات CRM داخل تطبيقك!</h2>
      <p class="article-lead">«الوكيل ذكي لكنه أعمى عن الصفقات والعقود». في 3 ديسمبر 2026، أعلنت <strong>Salesforce</strong> عن توسيع <strong>Salesforce AIforce MCP Arabic</strong> لمنظومة الشركاء: Legora يجلب حسابات العملاء وشروط الصفقات من Salesforce إلى سير العمل القانوني؛ Lovable يبني تطبيقات مخصّصة على بيانات خط الأنابيب الحيّة مع الحفاظ على الصلاحيات؛ Gamma يُحوّل معلومات العملاء إلى عروض تقديمية مُنسّقة بالهوية — وكل ذلك عبر Headless Toolkit يتضمّن خادم MCP لـSalesforce، وMetadata Grounding، وطبقة HXL لتجارب تفاعلية داخل تطبيقات الذكاء الاصطناعي، وتسجيل هوية الوكلاء مع صلاحيات مُقيّدة. المتوقع أن يصل خادم MCP للتوافر العام في ديسمبر 2026، وتسجيل الوكلاء والحوكمة الأساسية في 8 ديسمبر على جميع الإصدارات دون تكلفة إضافية.</p>
      <p>المشكلة التي حلّتها: كانت الجسور بين CRM والتطبيقات الذكية مُكلّفة ومكرّرة؛ AIforce يُعطي الشريك بنية جاهزة بدل إعادة بناء تكامل المؤسسة؛ العرب في قطاع المبيعات والقانون يربحون وقتاً حين لا يُنسخ العميل يدويًا بين الأنظمة؛ الحوكمة المُدمجة تُطمئن فرق الامتثال.</p>
      <p>القدرات الأساسية: MCP Server؛ Legora/Lovable/Gamma؛ HXL؛ هوية وكيل؛ Metadata Grounding.</p>
      <p>للمبدعين العرب: استوديو «تكامل CRM للوكلاء» — من يُصمّم تدفقات MCP لفرق مبيعات عربية وربط Gamma للعروض بـ1180–9720 دولار إعدادًا + 295–1180 دولار/شهر لصيانة الصلاحيات يخدم شركات B2B وقانونية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Salesforce AIforce MCP Arabic؟</h3>
        <ul>
          <li><strong>ربط Salesforce MCP + قوالب Legora/Lovable:</strong> 8–20 يومًا — 1180–9720 دولار/عميل.</li>
          <li><strong>مراجعة هوية الوكلاء وسياسات الوصول شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 عروض Gamma مربوطة بـCRM:</strong> — 65–260 دولار/حزمة.</li>
          <li><strong>ورش «وكلاء المبيعات دون نسخ يدوي»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Salesforce</span>
        <span class="tag">AIforce</span>
        <span class="tag">MCP</span>
        <span class="tag">CRM</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Vercel MCP AI Gateway Arabic: أربع أدوات — نص وصورة وقرار واستخراج من جلسة واحدة!</h2>
      <p class="article-lead">«كل مهمة تحتاج مفتاح API جديد ونهاية مختلفة». في 2 ديسمبر 2026، أضافت <strong>Vercel</strong> إلى <strong>Vercel MCP AI Gateway Arabic</strong> أربع أدوات تُشغّل نماذج AI Gateway مباشرة من الوكيل: generate_ai_gateway_text للمحادثات، وgenerate_ai_gateway_image لإنشاء حتى أربع صور بخيارات الجودة والحجم، وgenerate_ai_gateway_decision لتصنيف وتوجيه وتحقق باحتمالات ودرجات، وgenerate_ai_gateway_extraction لسحب حقول مُهيكلة من نص أو PDF أو صورة. الوكيل يُمكنه تسلسل الأدوات في جلسة واحدة — مثلاً توليد صور ثم تقييمها بقرار — والمصادقة عبر تسجيل Vercel MCP دون مفتاح منفصل، والاستهلاك من رصيد AI Gateway للفريق.</p>
      <p>المشكلة التي حلّتها: فرق المنتج كانت تربط كل نموذج يدويًا؛ MCP يُوحّد الوصول؛ التوجيه والاستخراج يُقلّلان حاجة لسكربتات مخصّصة؛ المطورون العرب يبنون وكلاء دعم وفوترة أسرع على نفس البنية.</p>
      <p>القدرات الأساسية: نص/صورة/قرار/استخراج؛ تسلسل أدوات؛ AI Gateway؛ MCP auth.</p>
      <p>للمبدعين العرب: وكالة «وكلاء Vercel جاهزة» — من يُسلّم حزمة استخراج فواتير عربية + توليد بانرات + فلترة جودة بـ1050–8650 دولار إعدادًا + 262–1050 دولار/شهر لمراقبة الرصيد يخدم وكالات رقمية ومتاجر.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Vercel MCP AI Gateway Arabic؟</h3>
        <ul>
          <li><strong>تصميم سلسلة أدوات Gateway + نشر MCP:</strong> 6–16 يومًا — 1050–8650 دولار/عميل.</li>
          <li><strong>تحسين تكلفة الرصيد وحدود القرار شهريًا:</strong> — 262–1050 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب استخراج (فواتير، عقود، شحن):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «MCP + Gateway دون مفاتيح متعددة»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Vercel</span>
        <span class="tag">MCP</span>
        <span class="tag">AI Gateway</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Claude Managed Agents Bedrock Arabic: وكيل يعمل ساعات — وتقدّمه محفوظ تحت تحكم AWS!</h2>
      <p class="article-lead">«المهمة الطويلة تنقطع حين يُغلق الحوار». في 2 ديسمبر 2026، دخلت <strong>Claude Managed Agents Bedrock Arabic</strong> في معاينة عامة على Amazon Bedrock: AWS تُشغّل الوكيل وتحفظ تقدّمه حتى يعمل الفريق لساعات دون إعادة البناء من الصفر، مع IAM لمن يُستخدم الوكيل وCloudTrail لسجل النشاط — نفس ضوابط السحابة التي تعرفها فرقك. الإعلان يأتي إلى جانب توسعة Claude عبر AI Factories، لكن Managed Agents يُركّز على الاستمرارية المُدارة وليس الاستضافة المحلية وحدها؛ الامتثال يبقى على مستوى المؤسسة العربية التي تريد وكلاء بحث أو تدقيق أو ترحيل بيانات دون فقدان الحالة.</p>
      <p>المشكلة التي حلّتها: الوكلاء قصيرة المدى لا تلائم التدقيق والترحيل؛ الحفظ المُدار يُقلّل إعادة المحاولة؛ السجلات تُرضي المراجعة الداخلية؛ الفرق العربية تستطيع تشغيل وكيل ليلًا والعودة صباحًا لنتيجة كاملة.</p>
      <p>القدرات الأساسية: معاينة عامة؛ حفظ تقدّم؛ IAM؛ CloudTrail؛ Bedrock.</p>
      <p>للمبدعين العرب: مكتب «وكلاء Claude الطويلة» — من يُصمّم 6 مسارات (تدقيق كود، تجميع تقارير، مراجعة مستندات) بـ1280–10450 دولار إعدادًا + 320–1280 دولار/شهر لمراقبة الجلسات يخدم بنوك وتقنية معلومات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Claude Managed Agents Bedrock Arabic؟</h3>
        <ul>
          <li><strong>تصميم مسار وكيل طويل + سياسات IAM:</strong> 9–21 يومًا — 1280–10450 دولار/عميل.</li>
          <li><strong>مراجعة CloudTrail واستئناف الجلسات شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 4 قوالب تدقيق (أمان، امتثال، كود):</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «وكلاء ساعات على Bedrock»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Anthropic</span>
        <span class="tag">Claude</span>
        <span class="tag">Bedrock</span>
        <span class="tag">Managed Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Gemini 4 Live Arabic: صوت أسرع بثلاثة أضعاف — وفيديو استباقي وألفي صوت!</h2>
      <p class="article-lead">«المكالمة مع الذكاء الاصطناعي كانت تبدو كأنها عبر أقمار صناعية». في 2 ديسمبر 2026، أطلقت <strong>Google</strong> <strong>Gemini 4 Live Arabic</strong> إلى جانب جيل Live Translate: النموذج يُقلّص زمن أول صوت بأكثر من ثلاثة أضعاف مقارنةً بـGemini 3.8 Live، مع مستوى تفكير عالٍ اختياري لمهام متعددة الخطوات، ونسخ صوت مخصّص للمطورين، وفيديو استباقي واستجابات بصرية لحظية — وأكثر من ألفي صوت مُعبّر مسبق الإعداد في AI Studio وGemini Live API. الإصدار يصل إلى Antigravity وتطبيق Gemini والبحث، مع ترجمة حية منفصلة في Translate وMeet. للمبدعين العرب: بناء مراكز اتصال ودروس صوتية وتطبيقات ترشيد سياحي بصوت عربي طبيعي دون بنية بث مخصّصة.</p>
      <p>المشكلة التي حلّتها: التأخير كان يُقتل الثقة في المحادثة الصوتية؛ الفيديو الاستباقي يُفعّل سياقًا بصريًا قبل أن يطلب المستخدم؛ تنوّع الأصوات يُسهّل علامات تجارية عربية مميزة؛ التكامل مع Meet يُسرّع اجتماعات متعددة اللغات.</p>
      <p>القدرات الأساسية: زمن صوت؛ فيديو استباقي؛ 2000+ صوت؛ Live API؛ Antigravity.</p>
      <p>للمبدعين العرب: استوديو «تجارب Gemini Live عربية» — من يُسلّم بوت دعم صوتي + هوية صوت مخصّصة لعلامة تجارية بـ1120–9200 دولار إعدادًا + 280–1120 دولار/شهر لضبط الكمون يخدم سياحة وتعليمًا إلكترونيًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini 4 Live Arabic؟</h3>
        <ul>
          <li><strong>تصميم تدفق Live صوتي/فيديو + ضبط صوت العلامة:</strong> 7–18 يومًا — 1120–9200 دولار/عميل.</li>
          <li><strong>مراقبة الكمون وتحديث التعليمات شهريًا:</strong> — 280–1120 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 سيناريوهات (دعم، تدريب، ترشيد):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «محادثة حية دون بنية بث معقّدة»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini 4 Live</span>
        <span class="tag">Voice</span>
        <span class="tag">Realtime</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 03-12-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="03-12-2026 -- 04-PM.html">
          📰 3 ديسمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "03-12-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/03-12-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/03-12-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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