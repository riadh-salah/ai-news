#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 01-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "01-12-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Zapier Agent-Built Zaps 2 Arabic · Honeycomb Goal Agents Arabic · "
    "AWS Quick Workspace Arabic · Datadog Bits AI 2 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Zapier Agent-Built Zaps 2 Arabic، Honeycomb Goal Agents Arabic، AWS Quick Workspace Arabic، Datadog Bits AI 2 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 1 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من Zapier Agent-Built Zaps 2 Arabic الذي يُحوّل طلبك في Claude أو Cursor إلى أتمتة تعمل ليلًا ونهارًا على أكثر من عشرة آلاف تطبيق، إلى Honeycomb Goal Agents Arabic الذي يراقب إطلاقك البرمجي ويُبلغك بالأسباب قبل أن يرن الجوال، ومن AWS Quick Workspace Arabic الذي يُحرّك وكيلًا بمؤشر مرئٍ داخل مستنداتك وجداولك وعروضك، إلى Datadog Bits AI 2 Arabic الذي يُغلق الحادث ويُصلحه دون انتظار مهندس ليلي — أربع قصص مسائية في 1 ديسمبر 2026 لمن يريد دخلًا مبنيًا على أتمتة ومراقبة ومكاتب ذكية تخدم العالم العربي!</h1>
      <p class="hero-sub">مساء الوكلاء الذين يبنون ويُشغّلون ويُصلحون: وكيلك يُنجز المهام المتكررة، فريقك ينام والإنتاج يُراقَب، مستنداتك تُحدَّث بذكاء، وحوادثك تُعالَج بسرعة. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 1 ديسمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Zapier Agent-Built Zaps 2 Arabic: وكيلك يبني الأتمتة — وأنت تبقى في Claude أو ChatGPT!</h2>
      <p class="article-lead">«كل أسبوع أطلب من المساعد نفس الشيء: فرز العملاء المحتملين، إرسال تذكير، تحديث الجدول — وأنا أعيد الكتابة يدويًا». في 1 ديسمبر 2026، أعلنت <strong>Zapier</strong> عن <strong>Zapier Agent-Built Zaps 2 Arabic</strong> في تجربة عامة: الجيل التالي من الأتمتة الذي يربط الوكيل الذي تستخدمه بالفعل (Claude، ChatGPT، Cursor، أو أي وكيل عبر MCP) بمنصة Zapier، فيقترح وكيلك بناء Zap عندما يتكرر طلبك، يكتبه كودًا حتميًا يعمل بنفس الطريقة كل مرة، يُوزّع آلاف جهات الاتصال حسب الأولوية، يُشغّل كودًا مخصصًا يكتبه الوكيل، يتوقف حتى يوافق إنسان على عقد حساس، يُصلّح نفسه عند العطل ويسأل قبل التغييرات عالية المخاطر، ويحوّل خطوات الذكاء المتكررة إلى خطوات تقليدية لتوفير التكلفة — مع سجل تشغيل وإعادة محاولة ولوحة موحدة لكل Zap بناه أي وكيل، عبر أكثر من 10,000 تطبيق.</p>
      <p>المشكلة التي حلّتها: الإصدار الأول كان يعتمد على بناء يدوي داخل Zapier؛ Agent-Built Zaps يُبقي المستخدم في بيئة الوكيل، استدعاءات MCP مجانية حتى 5 يناير 2027، تجربة Pro لكل حساب مجاني حتى 31 ديسمبر 2026، ومسار شركاء لتدريب الفرق العربية على «متى تُفوّض ومتى تُبقي يدًا بشرية».</p>
      <p>القدرات الأساسية: بناء من الوكيل؛ أتمتة معقدة؛ إصلاح ذاتي؛ MCP؛ 10,000+ تطبيق.</p>
      <p>للمبدعين العرب: مكتب «أتمتة بالوكلاء» — من يُصمّم مكتبة 6–15 Zap لعميل بـ980–8400 دولار إعدادًا + 245–980 دولار/شهر للصيانة يخدم شركات تغرق في مهام متكررة بين CRM وواتساب وجداول Google.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Zapier Agent-Built Zaps 2 Arabic؟</h3>
        <ul>
          <li><strong>اكتشاف مهام + بناء Zaps + MCP + تدريب:</strong> 7–18 يومًا — 980–8400 دولار/عميل.</li>
          <li><strong>مراقبة الأعطال وتحسين المسارات شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 مسارات جاهزة (leads، فواتير، onboarding، تقارير):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «أتمتة من الوكيل بالعربية مع Zapier»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Zapier</span>
        <span class="tag">Automation</span>
        <span class="tag">MCP</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Honeycomb Goal Agents Arabic: هدف واحد للفريق — الوكيل يراقب الإطلاق ويُرجع أدلة مرتبطة بالتتبع!</h2>
      <p class="article-lead">«أطلقنا إصدارًا جديدًا والليل طويل — ولا أحد يعرف إن كان الخطأ من قاعدة البيانات أم من الكاش». في 1 ديسمبر 2026، أعلنت <strong>Honeycomb</strong> الإتاحة العامة لـ <strong>Honeycomb Goal Agents Arabic</strong> وPersonal Agents ضمن منصة المراقبة المبنية لعصر الذكاء الاصطناعي: Goal Agents يعمل في الخلفية نحو هدف يحدده الفريق (مثل مراقبة إطلاق أو تحسين القياس)، يُرجع Findings كل منها مربوط باستعلام أو تتبع أو نشر، يميّز بين ما أكده وما هو فرضية، يشرح المسار المنطقي للاستنتاج، يبني ذاكرة جماعية للفريق عبر الزمن، يتعلم من التجارب السابقة، يعمل عبر Honeycomb أو Slack أو MCP، بينما Personal Agent يجيب أسئلة المهندس فور الطلب مع خصوصية المحادثة — للشركات الناشئة وفرق SRE من 5 إلى 500 مهندس حول العالم وفي مراكز البيانات العربية.</p>
      <p>المشكلة التي حلّتها: Team Agents في الوصول المبكر أُعيدت تسميتها Goal Agents مع توضيح Goals وFindings؛ Personal Agents مُتاحة لكل مستخدم عبر Honeycomb Intelligence؛ باقات ساعات Goal Agents قابلة للتوسعة لخطط Pro وEnterprise؛ وعروض حية في AWS re:Invent لمن يريد رؤية الربط بالتتبع عالي التعدد.</p>
      <p>القدرات الأساسية: أهداف فرق؛ تتبع مرتبط؛ Slack وMCP؛ ذاكرة مؤسسية؛ فرضيات واضحة.</p>
      <p>للمبدعين العرب: استشارة «مراقبة ذكية» — من يُعرّف 3–6 أهداف Goal Agent لعميل تقني بـ1650–12800 دولار إعدادًا + 415–1650 دولار/شهر للمراجعة يخدم فرقًا تخسر ساعات ليلية في تتبع الأعراض يدويًا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Honeycomb Goal Agents Arabic؟</h3>
        <ul>
          <li><strong>أهداف + قياس + Slack/MCP + تدريب SRE:</strong> 10–22 يومًا — 1650–12800 دولار/عميل.</li>
          <li><strong>مراجعة Findings وضبط الأهداف شهريًا:</strong> — 415–1650 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب أهداف (إطلاق، latency، أخطاء 5xx):</strong> — 78–312 دولار/حزمة.</li>
          <li><strong>ورش «SRE بالوكلاء والعربية مع Honeycomb»:</strong> — 55–220 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Honeycomb</span>
        <span class="tag">SRE</span>
        <span class="tag">Observability</span>
        <span class="tag">MCP</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>AWS Quick Workspace Arabic: وكيل بمؤشره الخاص — مستندات وجداول وعروض تُحدَّث وهي تُعرَض!</h2>
      <p class="article-lead">«التقرير يحتاج تحديثًا بعد تعليق المدير وإيميل العميل وأخبار السوق — والجميع ينتظر نسخة واحدة صحيحة». في 1 ديسمبر 2026، أعلنت <strong>Amazon Web Services</strong> عن <strong>AWS Quick Workspace Arabic</strong>: مكتب عمل ذكي يضم Quick Docs وQuick Sheets وQuick Slides كبدائل أصلية مبنية للذكاء الاصطناعي، وكل وكيل داخل الملف له مؤشر مرئي يُظهر أين يعمل، يُحدّث المعلومات ويُجيب على التعليقات ويُجري تغييرات متتبعة، يقترح تعديلات عند وصول خبر أو رسالة جديدة، يستورد ويُصدّر Word وExcel وPowerPoint، يضيف وضع صوتًا ووكلاء لسبعة قطاعات وربطًا مع Kiro للبرمجة، يبدأ الاشتراك من نحو 20 دولارًا للمستخدم شهريًا، مع معاينة Docs في ديسمبر وجداول وعروض في يناير 2027 — للمؤسسات التي تنافس Microsoft Copilot وGoogle Workspace وتبحث عن بيئة سحابية موحّدة.</p>
      <p>المشكلة التي حلّتها: Quick كان مساحة أعمال عامة؛ الإصدار الجديد يُدخل الوكلاء داخل الملفات نفسها بشفافية المؤشر، يقلل التعارض بين نسخ متعددة، مسار شركاء AWS للتدريب العربي على الحوكمة (من يوافق على التعديل)، وتكامل مع سياسات الامتثال الإقليمية.</p>
      <p>القدرات الأساسية: مستندات ذكية؛ مؤشر وكيل؛ تتبع تغييرات؛ استيراد Office؛ قطاعات متخصصة.</p>
      <p>للمبدعين العرب: مكتب «مكتب سحابي ذكي» — من يُهيّئ Quick Workspace لشركة 20–300 مستخدمًا بـ2200–18500 دولار إعدادًا + 440–1850 دولار/شهر للحوكمة يخدم جهات تريد مكتبًا عربيًا بسياسات موافقة واضحة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS Quick Workspace Arabic؟</h3>
        <ul>
          <li><strong>تهيئة مساحة + سياسات موافقة + قوالب + تدريب:</strong> 12–28 يومًا — 2200–18500 دولار/عميل.</li>
          <li><strong>مراجعة استخدام الوكلاء وتحديث القوالب شهريًا:</strong> — 440–1850 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب تقارير وعروض جاهزة:</strong> — 85–340 دولار/حزمة.</li>
          <li><strong>ورش «مكتب AWS الذكي بالعربية»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Quick</span>
        <span class="tag">Workspace</span>
        <span class="tag">Documents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Datadog Bits AI 2 Arabic: من التنبيه إلى الإصلاح — وكيل SRE يُغلق الحادث ويُرسل لك التقرير!</h2>
      <p class="article-lead">«الصفحة تعطلت الساعة 2 صباحًا — والمهندس يستيقظ ليجد أن السبب كان إعدادًا بسيطًا». في 1 ديسمبر 2026، أعلنت <strong>Datadog</strong> عن <strong>Datadog Bits AI 2 Arabic</strong> بقدرات جديدة على نموذج Scout 1.0: الوكيل يكتشف الحادث ويُحقّق ويُعالج ويُستعيد الخدمة بشكل مستقل ضمن حواجز يضعها الفريق، يُراجع النشاط قبل التنفيذ، يصل عبر Slack أو وكلاء البرمجة عبر خادم Datadog MCP، مع تكلفة تحقيق متوسطة أقل بعشر مرات مقارنة بالإطلاق الأول، ويُطلق مع AI Control Plane وAI Guard لحظر الإجراءات غير الآمنة فورًا وبوابة AI Gateway لتوجيه الإنفاق عبر أكثر من عشرة مزودي نماذج — لشركات تقنية وخدمات مالية وتجارة إلكترونية تعتمد Datadog في المنطقة العربية والعالم.</p>
      <p>المشكلة التي حلّتها: Bits كان يُشخّص أكثر مما يُصلح؛ الإصدار 2 يُكمّل الحلقة مع guardrails، يُوازن الثقة بالشفافية، مسار شركاء Datadog لتدريب «ما يُفوَّض للوكيل ليلًا»، وتكامل MCP مع Cursor وClaude لفريق التطوير العربي.</p>
      <p>القدرات الأساسية: تحقيق تلقائي؛ إصلاح ضمن حواجز؛ Scout 1.0؛ AI Guard؛ MCP.</p>
      <p>للمبدعين العرب: خدمة «عمليات آمنة بالوكلاء» — من يُعرّف سياسات Bits وGuard لعميل إنتاجي بـ1920–15800 دولار إعدادًا + 480–1920 دولار/شهر للمراجعة يبيع راحة ليلية لفرق DevOps صغيرة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Datadog Bits AI 2 Arabic؟</h3>
        <ul>
          <li><strong>سياسات + حواجز + Slack/MCP + تمارين حوادث:</strong> 11–24 يومًا — 1920–15800 دولار/عميل.</li>
          <li><strong>مراجعة إجراءات الوكيل وضبط Guard شهريًا:</strong> — 480–1920 دولار/عميل/شهر.</li>
          <li><strong>حزمة runbooks جاهزة لـ 5 أنواع حوادث شائعة:</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «إصلاح تلقائي آمن بالعربية مع Datadog Bits»:</strong> — 58–232 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Datadog</span>
        <span class="tag">Bits</span>
        <span class="tag">Incidents</span>
        <span class="tag">MCP</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 01-12-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="01-12-2026 -- 04-PM.html">
          📰 1 ديسمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "01-12-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/01-12-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/01-12-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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