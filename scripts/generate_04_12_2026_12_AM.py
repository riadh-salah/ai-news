#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 04-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "04-12-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Foundry MCP Server Arabic · Copilot Declarative MCP Arabic · "
    "Google Managed MCP Arabic · Sanity MCP GA Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Foundry MCP Server Arabic، Copilot Declarative MCP Arabic، Google Managed MCP Arabic، Sanity MCP GA Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 4 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية</span>
      <h1>من Foundry MCP Server Arabic الذي يُشغّل اكتشاف النماذج والتقييم من السحابة دون خادم محلي، إلى Copilot Declarative MCP Arabic الذي يجعل Microsoft 365 وكيلًا يقرأ سير عملك الحقيقي، ومن Google Managed MCP Arabic الذي يُغذّي الوكيل بخرائط وتحليلات حية عبر رابط واحد، إلى Sanity MCP GA Arabic الذي يُنشئ مشروعًا وينشر مخططًا ويملأ المحتوى من محادثة واحدة — أربع قصص ليلية في 4 ديسمبر 2026 لمن يريد دخلًا من تكامل المؤسسات وإدارة المحتوى والحوكمة!</h1>
      <p class="hero-sub">ليلة البروتوكول الموحّد: Microsoft تعطي Copilot أذرعًا على بيانات الشركة، وFoundry يُدير النماذج من نقطة نهاية واحدة، وGoogle تُسلّم Maps وBigQuery جاهزين للوكلاء، وSanity يُغلق دائرة «وصف المنتج → مخطط → نشر». أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 4 ديسمبر 2026</span>
        <span>🌃 12 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Foundry MCP Server Arabic: نقطة نهاية سحابية — اكتشف النماذج وقيّم الوكلاء من المحادثة!</h2>
      <p class="article-lead">«الوكيل ذكي لكنه أعمى عن حصص الحصة وأي نموذج انتهت صلاحيته». في أواخر 2025 وبداية 2026، نقلت <strong>Microsoft</strong> تجربة <strong>Foundry MCP Server Arabic</strong> من خادم محلي إلى خدمة سحابية معاينة على <code>mcp.ai.azure.com</code>: وكيلك يستكشف النماذج، يقارن القدرات، يتحقق من الحصص، ينشر نماذجًا، ويشغّل تقييمات على بياناتك — دون لمس واجهات برمجة خلفية مباشرة. المصادقة عبر OAuth مع Entra ID وصلاحيات المستخدم الفعلية؛ المسؤول يتحكم بالسياسات؛ VS Code وGitHub Copilot ومساعد Foundry يتصلون بنفس البروتوكول. للعرب في المؤسسات: من يُدير عشرات النماذج في أوروبا والخليج يوفر أسابيع تكامل ويُقلّل أخطاء «نموذج قديم ما زال يعمل في الإنتاج».</p>
      <p>المشكلة التي حلّتها: كل مهمة كانت تتطلب سكربتًا أو لوحة منفصلة؛ MCP يُوحّد القراءة والكتابة على Foundry؛ التوصية بترقية النموذج تصبح حوارًا لا جدولًا ميتًا؛ فرق الذكاء الاصطناعي العربية تستطيع تدريب مبيعاتهم على سير عمل واحد داخل المحرر.</p>
      <p>القدرات الأساسية: نقطة نهاية عامة؛ OAuth وEntra؛ استكشاف ونشر نماذج؛ تقييم وكلاء؛ تكامل Copilot وFoundry.</p>
      <p>للمبدعين العرب: استشارات «بوابة Foundry للوكلاء» — من يُسلّم مسارًا جاهزًا لاكتشاف النماذج + تقييم أسبوعي + سياسات حصة بـ1320–10840 دولار إعدادًا + 330–1320 دولار/شهر للمراقبة يخدم بنوك وتقنية معلومات وشركات اتصالات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Foundry MCP Server Arabic؟</h3>
        <ul>
          <li><strong>ربط Foundry MCP + قوالب تقييم لقطاعك:</strong> 8–22 يومًا — 1320–10840 دولار/عميل.</li>
          <li><strong>مراجعة الحصص وترقيات النماذج شهريًا:</strong> — 330–1320 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 تقارير «مقارنة نماذج» جاهزة للإدارة:</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «MCP على Foundry دون خادم محلي»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Microsoft</span>
        <span class="tag">Foundry</span>
        <span class="tag">MCP</span>
        <span class="tag">Azure</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Copilot Declarative MCP Arabic: Copilot يصبح وكيل مؤسستك — وليس محادثة عامة!</h2>
      <p class="article-lead">«الموظف يسأل Copilot عن عقدًا لكنه لا يرى نظام العقود الحقيقي». مع التوفر العام لدعم <strong>Model Context Protocol</strong> في الوكلاء التصريحية، أصبح <strong>Copilot Declarative MCP Arabic</strong> جسرًا رسميًا: تُعرّف وكيلًا تصريحيًا، تربطه بنقطة MCP لسير العمل أو SaaS أو نظام داخلي، فيقرأ وينفّذ ضمن صلاحيات المستخدم داخل Teams وOutlook وWord. Microsoft 365 Agents Toolkit في VS Code يُبسّط الإعداد بنقرات؛ الشركات العربية التي تستخدم Microsoft 365 بالفعل تربح أسرع من بناء واجهة دردشة منفصلة. النتيجة: Copilot يُجيب من بياناتك، لا من تخمين النموذج.</p>
      <p>المشكلة التي حلّتها: التكاملات المخصّصة كانت بطيئة ومكرّرة؛ البروتوكول الموحّد يُسرّع الإطلاق؛ الحوكمة تبقى على هوية Microsoft 365؛ فرق الموارد البشرية والمبيعات والقانون في المنطقة تستفيد من وكيل واحد عبر التطبيقات التي يعرفونها.</p>
      <p>القدرات الأساسية: وكلاء تصريحية؛ MCP عام؛ Agents Toolkit؛ تكامل M365؛ صلاحيات المستخدم.</p>
      <p>للمبدعين العرب: مكتب «وكلاء Copilot للمؤسسة» — من يُصمّم 4 وكلاء (مبيعات، قانون، دعم، موارد بشرية) مربوطة بأنظمة عميل بـ1150–9480 دولار إعدادًا + 288–1150 دولار/شهر للصيانة يخدم شركات متوسطة وكبرى.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Copilot Declarative MCP Arabic؟</h3>
        <ul>
          <li><strong>تصميم وكيل تصريحي + ربط MCP لنظام العميل:</strong> 10–24 يومًا — 1150–9480 دولار/عميل.</li>
          <li><strong>اختبار صلاحيات وتحديث التعليمات شهريًا:</strong> — 288–1150 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب أوامر جاهزة لفرق المبيعات:</strong> — 60–240 دولار/حزمة.</li>
          <li><strong>ورش «من الفكرة إلى Copilot وكيل في أسبوع»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Microsoft 365</span>
        <span class="tag">Copilot</span>
        <span class="tag">MCP</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Google Managed MCP Arabic: خرائط وتحليلات وبنية تحتية — رابط واحد للوكيل!</h2>
      <p class="article-lead">«الوكيل يخطّط رحلة من ذاكرته، لا من المطاعم المفتوحة الآن». في ديسمبر 2025، أطلقت <strong>Google Cloud</strong> خوادم <strong>Google Managed MCP Arabic</strong> المُدارة عن بُعد: بدل أسابيع بناء موصلات هشة، تلصق عنوان نقطة نهاية في وكيلك فيتصل بـMaps وBigQuery وCompute Engine وKubernetes Engine. مساعد تحليلات يستعلم BigQuery مباشرة؛ وكيل عمليات يتفاعل مع البنية؛ مخطّط رحلات يستمد أماكنًا محدّثة من Maps وليس تخمينًا. الحماية عبر IAM وModel Armor ضد حقن الأوامر وتسريب البيانات، مع سجلات تدقيق. المعاينة العامة بدون تكلفة إضافية لعملاء المؤسسة الذين يدفعون بالفعل — والتوسع أسبوعيًا نحو أدوات Google الأخرى.</p>
      <p>المشكلة التي حلّتها: الموصلات اليدوية لا تُحجم؛ الخوادم المُدارة تُقلّل العطل؛ الأرضية الحية للخرائط والبيانات ترفع جودة القرار؛ شركات السياحة والتجارة واللوجستيات العربية تبني وكلاء دون فريق بنية تحتية ضخم.</p>
      <p>القدرات الأساسية: Maps MCP؛ BigQuery MCP؛ GCE وGKE؛ IAM وModel Armor؛ معاينة مُدارة.</p>
      <p>للمبدعين العرب: وكالة «وكلاء Google السحابية» — من يُسلّم مسار رحلات سياحية + لوحة مؤشرات BigQuery + حوكمة IAM بـ1250–10250 دولار إعدادًا + 312–1250 دولار/شهر يخدم سياحة وتجزئة وتحليلات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google Managed MCP Arabic؟</h3>
        <ul>
          <li><strong>تصميم وكيل Maps/BigQuery + سياسات IAM:</strong> 9–20 يومًا — 1250–10250 دولار/عميل.</li>
          <li><strong>مراجعة Model Armor والسجلات شهريًا:</strong> — 312–1250 دولار/عميل/شهر.</li>
          <li><strong>حزمة 4 قوالب (سياحة، مخزون، دعم فني):</strong> — 70–280 دولار/حزمة.</li>
          <li><strong>ورش «وكيل سحابي دون أسبوعين موصلات»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google Cloud</span>
        <span class="tag">MCP</span>
        <span class="tag">Maps</span>
        <span class="tag">BigQuery</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Sanity MCP GA Arabic: من الجملة إلى مشروع ومخطط ومحتوى — دون سطر CLI!</h2>
      <p class="article-lead">«المطوّر يريد قاعدة محتوى لكنه عالق عند تثبيت الحزم». مع التوفر العام لـ<strong>Sanity MCP GA Arabic</strong>، يتصل وكيلك في Cursor أو Claude Code أو Lovable بخادم بعيد عبر OAuth — أكثر من أربعين أداة للمستندات والمخططات وإصدارات المحتوى وتوليد الصور. الجديد: <code>create_project</code> لإنشاء مشروع، و<code>deploy_schema</code> لنشر المخطط من المحادثة، ثم ملء الحقول مباشرة؛ تعليمات مدمجة تُعلّم الوكيل المراجع والمصفوفات؛ استجابات واعية بالرموز مع ترقيم صفحات؛ قواعد رسمية تُحدَّث من السحابة بدل ملفات قديمة على القرص. للمبدعين العرب: وكالات محتوى ومتاجر إلكترونية تبني كتالوجًا عربيًا كاملًا من برومبت واحد.</p>
      <p>المشكلة التي حلّتها: الإعداد التقليدي كان يقتل الزخم؛ نشر المخطط برمجيًا يُغلق حلقة التطوير؛ OAuth يُظهر التعديلات باسمك في السجل؛ فرق التسويق والمنتج تتحدث لغة واحدة مع المطورين عبر الوكيل.</p>
      <p>القدرات الأساسية: خادم بعيد؛ deploy_schema؛ create_project؛ صور وتوليد؛ OAuth؛ 40+ أداة.</p>
      <p>للمبدعين العرب: استوديو «محتوى Sanity بالوكلاء» — من يُسلّم كتالوج منتجات + مدونة + هوية بصرية عبر MCP بـ980–8040 دولار إعدادًا + 245–980 دولار/شهر للتحديثات يخدم تجارة إلكترونية وناشرين.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Sanity MCP GA Arabic؟</h3>
        <ul>
          <li><strong>إعداد مشروع + مخطط + 20 مستندًا نموذجيًا:</strong> 6–16 يومًا — 980–8040 دولار/عميل.</li>
          <li><strong>صيانة مخطط ومحتوى وإصدارات شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قوالب محتوى عربي (منتج، مدونة، فريق):</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «من الوصف إلى CMS حيّ في جلسة»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Sanity</span>
        <span class="tag">MCP</span>
        <span class="tag">CMS</span>
        <span class="tag">Content</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 04-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="04-12-2026 -- 12-AM.html">
          📰 4 ديسمبر 2026 — 12 صباحًا (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "04-12-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/04-12-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/04-12-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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