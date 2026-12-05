#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 05-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "05-12-2026 -- 08-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "GPT-5.2 Arabic · Gemini 3 Flash Arabic · Claude Skills Open Standard Arabic · "
    "Google A2UI Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — GPT-5.2 Arabic، Gemini 3 Flash Arabic، Claude Skills Open Standard Arabic، Google A2UI Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 5 ديسمبر 2026 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية</span>
      <h1>من GPT-5.2 Arabic الذي يُحوّل الجداول والعروض والمشاريع متعددة الخطوات إلى عمل يومي أسرع، إلى Gemini 3 Flash Arabic الذي يُقدّم ذكاءً حدوديًا بسرعة وتكلفة تناسب التكرار المكثّف، ومن Claude Skills Open Standard Arabic الذي يجعل سير العمل قابلًا للنقل بين المنصات مثل MCP، إلى Google A2UI Arabic الذي يُولّد واجهات فورية من كتالوج عناصر حسب سياق المحادثة — أربع قصص صباحية في 5 ديسمبر 2026 لمن يريد دخلًا من أدوات ديسمبر الأقوى وأفكار الربح الذكية!</h1>
      <p class="hero-sub">صباح المنافسة والإبداع: OpenAI تُسلّم نموذجًا لمعرفة العمل الاحترافية، وGoogle تُسرّع التفكير دون إبطاء الميزانية، وAnthropic تفتح المهارات كمعيار مفتوح للمجتمع، والواجهات الديناميكية تُغيّر تجربة الوكيل من نص إلى لوحة تفاعل. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 5 ديسمبر 2026</span>
        <span>☀️ 08 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>GPT-5.2 Arabic: Instant وThinking وPro — جداول وعروض وبرمجة بذكاء أعلى!</h2>
      <p class="article-lead">«العميل ينتظر تقريرًا ماليًا والنموذج السابق يتعثّر في الجداول الطويلة». في ديسمبر 2025، أطلقت <strong>OpenAI</strong> <strong>GPT-5.2 Arabic</strong> عبر ChatGPT للمشتركين المدفوعين وواجهة API للمطوّرين: ثلاثة أوضاع — <strong>Instant</strong> للاستجابة السريعة والكتابة والترجمة، و<strong>Thinking</strong> للبرمجة وتحليل المستندات الطويلة والتخطيط متعدد الخطوات، و<strong>Pro</strong> لأقصى دقة في المشاكل الحرجة. على معيار GDPval للمعرفة المهنية، ارتفع الأداء بشكل ملحوظ مقارنة بالجيل السابق؛ الرؤية والسياق الطويل واستدعاء الأدوات تحسّنت لخدمة فرق الاستشارات والبنوك والتقنية في المنطقة العربية دون إعادة اختراع سير العمل.</p>
      <p>لماذا يهمّك: العمل الاحترافي ليس محادثة عابرة — يحتاج جداول بيانات وعروضًا منظمة ومشاريع مترابطة؛ GPT-5.2 مُصمّم لهذا الطبقة لا للدردشة فقط؛ المطوّر يختار الوضع حسب التكلفة والزمن؛ الوكالات العربية تبيع «طبقة معرفة» وليس رخصة API خام.</p>
      <p>القدرات الأساسية: أوضاع Instant وThinking وPro؛ سياق طويل؛ رؤية محسّنة؛ أدوات ووكلاء؛ API وChatGPT.</p>
      <p>للمبدعين العرب: استوديو «مكتب ذكي 5.2» — من يُبني قوالب جداول وعروض عربية + تكامل أدوات + تدريب فرق بـ1240–10200 دولار إعدادًا + 310–1240 دولار/شهر للصيانة يخدم شركات استشارية ومكاتب محاسبة وشركات تقنية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من GPT-5.2 Arabic؟</h3>
        <ul>
          <li><strong>حزمة جداول وعروض + تكامل أدوات مؤسسية:</strong> 9–22 يومًا — 1240–10200 دولار/عميل.</li>
          <li><strong>مراجعة البرومبتات والتكلفة شهريًا:</strong> — 310–1240 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قوالب مهنية عربية:</strong> — 64–256 دولار/حزمة.</li>
          <li><strong>ورش «من محادثة إلى تقرير تنفيذي في ساعة»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">OpenAI</span>
        <span class="tag">GPT-5.2</span>
        <span class="tag">Knowledge Work</span>
        <span class="tag">API</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Gemini 3 Flash Arabic: ذكاء حدودي بسرعة البرق — برمجة وتحليل فيديو بتكلفة أقل!</h2>
      <p class="article-lead">«المنتج يحتاج مئات طلبات التفكير يوميًا والنموذج البطيء يأكل الميزانية». مع إطلاق <strong>Google</strong> لـ<strong>Gemini 3 Flash Arabic</strong>، يحصل المطوّرون والمؤسسات على نموذج يجمع سرعة التنفيذ مع قدرات تفكير محسّنة: أداء قوي على مهام البرمجة في SWE-bench Verified، وتحليل فيديو واستخراج بيانات بصريّة، واستخدام أدوات في تدفقات عالية التكرار. أصبح النموذج الافتراضي في تطبيق Gemini ووضع AI في Search، ومتاحًا عبر API وAntigravity وVertex AI — فرصة للشركات الناشئة العربية لبناء منتجات تفكّر بسرعة دون طبقة «Pro» في كل نقرة.</p>
      <p>لماذا يهمّك: التطوير التكراري يحتاج ردودًا سريعة مع منطق؛ Flash يملأ الفجوة بين الرخيص السطحي والبطيء الدقيق؛ تحليل الوسائط يفتح منتجات محتوى وتعليم ومراقبة؛ التكلفة المنخفضة تُحوّل الفكرة إلى إثبات بسرعة.</p>
      <p>القدرات الأساسية: تفكير سريع؛ برمجة قوية؛ فيديو وبيانات بصرية؛ أدوات؛ API وVertex وAntigravity.</p>
      <p>للمبدعين العرب: مكتب «Flash أولًا» — من يُصمّم معمارية طلبات + تخزين مؤقت + مراقبة تكلفة لمنتج SaaS بـ1160–9480 دولار إعدادًا + 290–1160 دولار/شهر للتحسين يخدم تطبيقات تعليم ومحتوى ودعم عملاء.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini 3 Flash Arabic؟</h3>
        <ul>
          <li><strong>هندسة طلبات Flash + مراقبة تكلفة لمنتج:</strong> 7–19 يومًا — 1160–9480 دولار/عميل.</li>
          <li><strong>تحسين التخزين المؤقت والحصص شهريًا:</strong> — 290–1160 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 تدفقات فيديو واستخراج بيانات:</strong> — 60–240 دولار/حزمة.</li>
          <li><strong>ورش «بناء MVP بتفكير Flash في أسبوع»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini 3 Flash</span>
        <span class="tag">Speed</span>
        <span class="tag">Vertex</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Claude Skills Open Standard Arabic: مهارات قابلة للنقل — Notion وCanva وFigma في دليل واحد!</h2>
      <p class="article-lead">«كل منصة تُعيد اختراع سير العمل من الصفر». في ديسمبر 2025، حوّلت <strong>Anthropic</strong> قدرة <strong>Skills</strong> إلى <strong>Claude Skills Open Standard Arabic</strong>: معيار مفتوح يجعل المهارات — تلك الحزم التي تُعلّم النموذج خطوات متكررة — محمولة عبر أدوات ومنصات مختلفة، بنفس فلسفة قابلية النقل التي يقدّمها MCP. أُطلق دليل مهارات جاهزة من شركاء مثل Notion وCanva وFigma وAtlassian؛ المسؤولون يوفّرون المهارات من لوحة الإدارة؛ الإنشاء والتحرير أصبح أسهل. للفرق العربية في التسويق والتصميم والعمليات: استثمار واحد في مهارة يعمل اليوم في Claude وغدًا في منصات أخرى تدعم المعيار.</p>
      <p>لماذا يهمّك: سير العمل المتكرر هو الذهب الخفي؛ المعيار المفتوح يقلّل القفل على مورّد واحد؛ دليل الشركاء يُسرّع الإطلاق؛ وكالات المحتوى تبيع «مهارات علامة» وليس برومبتات مبعثرة.</p>
      <p>القدرات الأساسية: معيار مفتوح؛ دليل مهارات؛ إدارة مؤسسية؛ تكامل شركاء؛ إنشاء وتعديل أسهل.</p>
      <p>للمبدعين العرب: استوديو «مهارات العلامة» — من يُصمّم 8–15 مهارة لعملية (محتوى، تصميم، دعم) + تدريب + حوكمة بـ1180–9720 دولار إعدادًا + 295–1180 دولار/شهر للتحديث يخدم وكالات تسويق وشركات SaaS وفرق عمل عن بُعد.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Claude Skills Open Standard Arabic؟</h3>
        <ul>
          <li><strong>حزمة مهارات مؤسسية + حوكمة وإدارة:</strong> 8–20 يومًا — 1180–9720 دولار/عميل.</li>
          <li><strong>تحديث المهارات ومراجعة الجودة شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 مهارة جاهزة لقطاع (تجزئة، تعليم):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «من برومبت إلى Skill قابل للنقل»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Anthropic</span>
        <span class="tag">Claude</span>
        <span class="tag">Skills</span>
        <span class="tag">Open Standard</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Google A2UI Arabic: الوكيل يبني الواجهة — حجز مطعم ونماذج دون دردشة لا نهائية!</h2>
      <p class="article-lead">«المستخدم يكتب عشر رسائل لتحديد التاريخ والوقت بدل النقر على تقويم». أعلنت <strong>Google</strong> عن مشروع مفتوح المصدر <strong>Google A2UI Arabic</strong> (Agent to UI): النماذج اللغوية تُركّب واجهات مخصّصة من كتالوج عناصر (<em>widgets</em>) وفق حاجة المحادثة الحالية — حقول تاريخ، قوائم خيارات، أزرار تأكيد — دون برمجة واجهة ثابتة لكل سيناريو. وكيل حجز المطاعم يعرض نموذجًا جاهزًا لعدد الأشخاص والقيود الغذائية؛ وكيل التجارة يعرض بطاقات منتجات؛ الدعم يعرض نموذج تذكرة. للمطوّرين العرب: تجربة رسومية جميلة وسهلة تُكمّل الذكاء اللغوي وتُقلّل التسرّب في المبيعات والخدمات.</p>
      <p>لماذا يهمّك: المحادثة وحدها تُرهق في المهام المنظّمة؛ الواجهة المولّدة تُسرّع الإنجاز؛ الكتالوج المفتوح يوحّد التصميم؛ منتجات B2B العربية تتميز بواجهة «تفهم المهمة» لا شات عام.</p>
      <p>القدرات الأساسية: توليد واجهة ديناميكي؛ كتالوج عناصر؛ مفتوح المصدر؛ سياق محادثة؛ تكامل وكلاء.</p>
      <p>للمبدعين العرب: وكالة «واجهات الوكيل» — من يُخصّص كتالوج عناصر عربية + هوية بصرية + 5 تدفقات نموذجية بـ1200–9840 دولار إعدادًا + 300–1200 دولار/شهر للصيانة يخدم تجارة إلكترونية وحجوزات وخدمات مالية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google A2UI Arabic؟</h3>
        <ul>
          <li><strong>كتالوج عناصر مخصّص + 5 تدفقات وكيل بواجهة ديناميكية:</strong> 9–21 يومًا — 1200–9840 دولار/عميل.</li>
          <li><strong>مراجعة تجربة المستخدم وتحديث العناصر شهريًا:</strong> — 300–1200 دولار/عميل/شهر.</li>
          <li><strong>حزمة 4 قوالب (حجز، دفع، استبيان، دعم):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «من شات إلى لوحة تفاعل في يومين»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">A2UI</span>
        <span class="tag">Agents</span>
        <span class="tag">Open Source</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 05-12-2026 -- 08-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="05-12-2026 -- 08-AM.html">
          📰 5 ديسمبر 2026 — 08 صباحًا (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "05-12-2026 -- 08-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/05-12-2026 -- 08-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/05-12-2026%20--%2008-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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