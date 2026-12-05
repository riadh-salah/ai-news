#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 05-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "05-12-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Gemini Interactions API Arabic · Gemini Deep Research Agent Arabic · "
    "Anthropic Tool Search Arabic · Google Apigee MCP Hub Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Gemini Interactions API Arabic، Gemini Deep Research Agent Arabic، Anthropic Tool Search Arabic، Google Apigee MCP Hub Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 5 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية</span>
      <h1>من Gemini Interactions API Arabic الذي يجمع النماذج والوكلاء في نقطة REST واحدة مع تنفيذ خلفي ودعم MCP بعيد، إلى Gemini Deep Research Agent Arabic الذي يخطّط ويبحث ويُركّب تقاريرًا موثّقة، ومن Anthropic Tool Search Arabic الذي يُحرّر نافذة السياق من عشرات أدوات MCP دون فقدان الدقة، إلى Google Apigee MCP Hub Arabic الذي يُحوّل واجهات شركتك إلى أدوات يكتشفها الوكيل بأمان — أربع قصص ليلية في 5 ديسمبر 2026 لمن يريد دخلًا من البحث العميق وتكامل المؤسسة والوكلاء الذكية!</h1>
      <p class="hero-sub">ليلة الوكيل الذي يفكر أطول: Google تُسلّم البحث العميق للمطوّرين، وواجهة التفاعلات تُبسّط تاريخ المحادثة والأدوات، وAnthropic تُقلّص تكلفة السياق بنسبة ضخمة عبر البحث الديناميكي عن الأدوات، وApigee يجعل واجهاتك المؤسسية لغة الوكلاء. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 5 ديسمبر 2026</span>
        <span>🌃 12 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Gemini Interactions API Arabic: نقطة /interactions واحدة — نماذج ووكلاء وتنفيذ خلفي!</h2>
      <p class="article-lead">«كل وكيل يحتاج عميلًا مختلفًا وإدارة تاريخًا يدوية». في ديسمبر 2025، أطلقت <strong>Google DeepMind</strong> معاينة <strong>Gemini Interactions API Arabic</strong> عبر Gemini API وGoogle AI Studio: واجهة موحّدة مبنية خصيصًا للتطبيقات الوكيلية — رسائل متداخلة، أفكار، استدعاءات أدوات، وحالة يمكن تخزينها على الخادم لتخفيف أخطاء السياق وتقليل التكلفة عبر التخزين المؤقت. تستدعي النموذج بمعامل <code>model</code> مثل gemini-3-pro-preview، أو الوكيل بمعامل <code>agent</code>، مع دعم أدوات البحث وخوادم <strong>MCP</strong> البعيدة مباشرة من الطلب. للمطوّرين العرب: تطبيق واحد يخدم المحادثة السريعة والمهام الطويلة دون إعادة بناء طبقة الحالة في كل مرة.</p>
      <p>المشكلة التي حلّتها: generateContent قوي لكنه لا يُبسّط تاريخ الوكلاء المعقّد؛ التنفيذ الخلفي (<code>background=True</code>) يُحرّر العميل من اتصال مفتوح ساعات؛ نموذج بيانات قابل للتجميع يُسهّل التصحيح والبث؛ فرق المنتج في المنطقة تبني واجهات عربية دون تضحية بقابلية الصيانة.</p>
      <p>القدرات الأساسية: نقطة REST موحّدة؛ حالة خادمية اختيارية؛ تنفيذ خلفي؛ MCP بعيد؛ بث وتاريخ وكيلي.</p>
      <p>للمبدعين العرب: استشارات «طبقة تفاعلات Gemini» — من يُسلّم عميلًا جاهزًا + قوالب حالة + ربط MCP بـ1180–9720 دولار إعدادًا + 295–1180 دولار/شهر للمراقبة يخدم شركات ناشئة ومؤسسات إعلام وتعليم.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini Interactions API Arabic؟</h3>
        <ul>
          <li><strong>عميل تفاعلات + إدارة حالة + ربط أدوات:</strong> 8–21 يومًا — 1180–9720 دولار/عميل.</li>
          <li><strong>مراجعة التخزين المؤقت والتكلفة شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 قوالب تدفق (دعم، بحث، مبيعات):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «من generateContent إلى Interactions في يوم»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini</span>
        <span class="tag">Interactions API</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Gemini Deep Research Agent Arabic: بحث متعدد الخطوات وتقارير موثّقة — داخل تطبيقك!</h2>
      <p class="article-lead">«المستخدم يريد تقريرًا عن السوق السعودي لكن الروبوت يُلخّص من الذاكرة». مع <strong>Gemini Deep Research Agent Arabic</strong> عبر Interactions API، يحصل المطوّرون على وكيل بحث طويل الأمد مُدرَّب على تقليل الهلوسة: يخطّط الاستقصاء، يُصيغ الاستعلامات، يقرأ النتائج، يكتشف الفجوات، ويعيد البحث حتى يُنتج تقريرًا منظمًا مع اقتباسات دقيقة وإخراج JSON اختياري. النواة تستخدم Gemini 3 Pro؛ الأداء يرتفع على اختبارات مثل DeepSearchQA وBrowseComp؛ التكلفة أقل من الأجيال السابقة. قريبًا في البحث وNotebookLM والتطبيق — لكن المطوّر يمتلكه اليوم داخل منتجه.</p>
      <p>المشكلة التي حلّتها: البحث اليدوي بالوكلاء كان هشًا وبطيئًا؛ التخطيط التكراري يُحاكي محللًا بشريًا؛ الاقتباسات تُبني الثقة عند الجمهور العربي في الامتثال والاستشارات؛ خلفية ضخمة في البرومبت تُغذّي سياقًا قطاعيًا دون إغراق النافذة.</p>
      <p>القدرات الأساسية: وكيل deep-research-pro؛ تنفيذ خلفي؛ اقتباسات؛ JSON schema؛ بحث ويب عميق.</p>
      <p>للمبدعين العرب: مكتب «تقارير بحث آلية» — من يُخصّص وكيلًا لقطاع (طاقة، صحة، تجزئة) + قوالب عربية + مراجعة بشرية خفيفة بـ1350–11070 دولار إعدادًا + 338–1350 دولار/شهر للتحديثات يخدم صناديق استثمار وإعلام ودراسات سوق.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini Deep Research Agent Arabic؟</h3>
        <ul>
          <li><strong>تخصيص وكيل بحث لقطاع + قوالب تقرير عربية:</strong> 10–22 يومًا — 1350–11070 دولار/عميل.</li>
          <li><strong>مراجعات جودة ومصادر موثوقة شهريًا:</strong> — 338–1350 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 تقارير نموذجية جاهزة للبيع:</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «تقرير استثماري في ساعتين عبر API»:</strong> — 54–216 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Deep Research</span>
        <span class="tag">Gemini</span>
        <span class="tag">Reports</span>
        <span class="tag">API</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Anthropic Tool Search Arabic: مكتبة أدوات ضخمة دون حشو السياق — دقة أعلى!</h2>
      <p class="article-lead">«خمسون أداة MCP تُنهك النافذة قبل أن يبدأ العميل بالكلام». في أواخر 2025، قدّمت <strong>Anthropic</strong> قدرات استخدام أدوات متقدمة يتصدرها <strong>Anthropic Tool Search Arabic</strong>: بدل تحميل كل التعريفات مقدمًا، يُعلّم المطوّر الأدوات بـ<code>defer_loading: true</code> فيكتشفها Claude عند الحاجة عبر أداة بحث مخصّصة. الاختبارات الداخلية أظهرت تقليلًا كبيرًا في استهلاك الرموز مع ارتفاع دقة اختيار الأدوات على أنظمة MCP كبيرة — مع الحفاظ على إمكانية التخزين المؤقت للبرومبت لأن الأدوات المؤجّلة لا تدخل السياق الأولي. للفرق العربية التي تربط Slack وJira وGitHub وأنظمة داخلية: وكيل واحد ذكي دون فوضى تعريفات.</p>
      <p>المشكلة التي حلّتها: تضخم السياق يُكلف ويُربك النموذج؛ البحث عند الطلب يُحاكي مكتبة أدوات حقيقية؛ الأدوات الحرجة تبقى محمّلة فورًا عبر <code>defer_loading: false</code>؛ منصات خدمة وشركات برمجيات تبيع استقرارًا لا مجرد عدد أدوات.</p>
      <p>القدرات الأساسية: تأجيل التحميل؛ اكتشاف ديناميكي؛ توافق MCP؛ تخزين مؤقت؛ دقة أعلى.</p>
      <p>للمبدعين العرب: استوديو «بوابة أدوات Claude» — من يُصمّم طبقة بحث + تصنيف أدوات + سياسات لعميل بـ1220–10040 دولار إعدادًا + 305–1220 دولار/شهر للصيانة يخدم تقنية معلومات مؤسسية ومنتجات SaaS.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Anthropic Tool Search Arabic؟</h3>
        <ul>
          <li><strong>هندسة أدوات مؤجّلة + فهرس بحث قطاعي:</strong> 9–20 يومًا — 1220–10040 دولار/عميل.</li>
          <li><strong>قياس دقة الاختيار وتحديث الفهرس شهريًا:</strong> — 305–1220 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 أداة MCP جاهزة مع defer_loading:</strong> — 66–264 دولار/حزمة.</li>
          <li><strong>ورش «MCP كبير دون نافذة منتهية»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Anthropic</span>
        <span class="tag">Claude</span>
        <span class="tag">Tool Search</span>
        <span class="tag">MCP</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Google Apigee MCP Hub Arabic: واجهاتك المؤسسية تصبح أدوات يكتشفها الوكيل!</h2>
      <p class="article-lead">«الوكيل يريد بيانات الطلبات لكن كل قسم بنى واجهة برمجية بشكل مختلف». مع إعلان <strong>Google Cloud</strong> عن خوادم MCP المُدارة، يتوسع المسار عبر <strong>Google Apigee MCP Hub Arabic</strong> وAPI Hub: المؤسسة تُعرّض واجهاتها المبنية سابقًا — داخلية أو من طرف ثالث — كأدوات قابلة للاكتشاف للوكلاء، مع حوكمة عبر IAM وسجلات تدقيق وModel Armor. بدل موصلات هشة لكل نظام، عنوان MCP موحّد يربط خرائط Google وبيانات BigQuery بواجهات الأعمال الحقيقية. للشركات العربية في البنوك والاتصالات والتجارة: الوكيل يُنفّذ منطق العمل المعتمد لا نسخة مبسّطة منه.</p>
      <p>المشكلة التي حلّتها: التفتت بين «ذكاء عام» و«أنظمة تشغيل»؛ Apigee يُعيد استخدام استثمار الواجهات؛ الاكتشاف المركزي يُقلّل تكرار الأمان؛ فرق المنصة تتحكم بمن يرى أي أداة ومتى.</p>
      <p>القدرات الأساسية: Apigee وAPI Hub؛ واجهات كأدوات MCP؛ IAM وتدقيق؛ تكامل Maps وBigQuery؛ حماية النماذج.</p>
      <p>للمبدعين العرب: وكالة «جسر Apigee للوكلاء» — من يُخرِج كتالوج أدوات + سياسات + وكيل نموذجي بـ1280–10560 دولار إعدادًا + 320–1280 دولار/شهر للحوكمة يخدم بنوك وشركات اتصالات وتجارة إلكترونية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google Apigee MCP Hub Arabic؟</h3>
        <ul>
          <li><strong>كتالوج MCP من واجهات Apigee + وكيل نموذجي:</strong> 11–23 يومًا — 1280–10560 دولار/عميل.</li>
          <li><strong>مراجعة IAM والسجلات وModel Armor شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب (دفع، مخزون، عملاء):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «من API قديم إلى أداة وكيل في أسبوع»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Apigee</span>
        <span class="tag">Google Cloud</span>
        <span class="tag">MCP</span>
        <span class="tag">Enterprise</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 05-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="05-12-2026 -- 12-AM.html">
          📰 5 ديسمبر 2026 — 12 صباحًا (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "05-12-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/05-12-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/05-12-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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