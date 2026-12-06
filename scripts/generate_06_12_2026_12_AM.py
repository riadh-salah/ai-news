#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 06-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "06-12-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Anthropic Bun Claude Code Arabic · Google DeepSearchQA Arabic · "
    "Gemini Nano Banana Pro Search Arabic · Google Antigravity IDE Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Anthropic Bun Claude Code Arabic، Google DeepSearchQA Arabic، Gemini Nano Banana Pro Search Arabic، Google Antigravity IDE Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 6 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية</span>
      <h1>من Anthropic Bun Claude Code Arabic الذي يُضاعف سرعة تشغيل JavaScript داخل بيئة البرمجة الوكيلية، إلى Google DeepSearchQA Arabic الذي يفتح معيارًا مفتوحًا لقياس وكلاء البحث العميق، ومن Gemini Nano Banana Pro Search Arabic الذي يُولّد صورًا احترافية داخل وضع AI في البحث لعشرات الدول، إلى Google Antigravity IDE Arabic الذي يُدير الوكلاء كفريق هندسي على سطح المكتب — أربع قصص ليلية في 6 ديسمبر 2026 لمن يريد دخلًا من السرعة والقياس والتصوير والتطوير الوكيلي!</h1>
      <p class="hero-sub">ليلة البنية التحتية والثقة: Anthropic تشتري سرعة Bun لدمجها في Claude Code، وGoogle تمنح السوق معيار بحث شفاف، والبحث يتحول من نصوص إلى صور بجودة Pro، وAntigravity يجعل بناء الوكلاء أقرب إلى إدارة مشروع حقيقي لا تجربة طرفية. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 6 ديسمبر 2026</span>
        <span>🌃 12 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Anthropic Bun Claude Code Arabic: حزمة JavaScript فائقة السرعة داخل Claude Code — اختبار وتشغيل بلا انتظار!</h2>
      <p class="article-lead">«الوكيل يُعيد تثبيت الحزم في كل جلسة والدقائق تضيع قبل أول سطر مفيد». في ديسمبر 2025، أعلنت <strong>Anthropic</strong> عن استحواذها على <strong>Bun</strong> — منصة موحّدة للتشغيل وإدارة الحزم والحزم والاختبارات في مشاريع JavaScript وTypeScript — بهدف دمجها عميقًا في <strong>Claude Code Arabic</strong>. Bun معروفة بسرعة تفوق البدائل الشائعة في التثبيت والاختبار؛ للفرق العربية التي تبني منتجات ويب وواجهات API، المعنى عملي: جلسات وكيل أقصر، تكلفة سحابية أقل، وحلقات «اكتب → اختبر → أصلِح» أسرع دون تبديل أدوات كل ساعة.</p>
      <p>لماذا يهمّك: وكلاء البرمجة أصبحوا خط إنتاج؛ البطء في البيئة يقتل هامش الربح في الاستشارات؛ TypeScript يسيطر على الشركات الناشئة العربية؛ الاستقرار قبل الميزات الجديدة هو ما تدفعه المؤسسات.</p>
      <p>القدرات الأساسية: وقت تشغيل سريع؛ مدير حزم؛ اختبارات مدمجة؛ تكامل Claude Code؛ هندسة ويب حديثة.</p>
      <p>للمبدعين العرب: استوديو «بيئة Bun للوكلاء» — من يُسلّم قالب مشروع + سياسات اختبار + مراقبة جلسات بـ1200–9840 دولار إعدادًا + 300–1200 دولار/شهر للصيانة يخدم شركات SaaS ووكالات تطوير وفرق منتج رقمي.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Anthropic Bun Claude Code Arabic؟</h3>
        <ul>
          <li><strong>قالب Bun + Claude Code مع اختبارات آلية:</strong> 7–19 يومًا — 1200–9840 دولار/عميل.</li>
          <li><strong>مراجعة أداء الجلسات وتقليل وقت CI شهريًا:</strong> — 300–1200 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 سيناريو وكيل (API، واجهة، ترحيل):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «من npm بطيء إلى Bun فوري»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Anthropic</span>
        <span class="tag">Bun</span>
        <span class="tag">Claude Code</span>
        <span class="tag">JavaScript</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Google DeepSearchQA Arabic: معيار مفتوح يقيس وكلاء البحث — شفافية قبل الوعود!</h2>
      <p class="article-lead">«العميل يسأل: كيف أثبت أن وكيلك يبحث حقًا وليس يُلخّص خيالًا؟». مع إطلاق <strong>Google</strong> لمعيار <strong>DeepSearchQA Arabic</strong> مفتوح المصدر، يحصل المطوّرون وأصحاب المنتجات على أداة قياس لاختبار وكلاء البحث العميق على مهام ويب حقيقية: تغطية الاستعلام، جودة الاستشهادات، وقدرة اكتشاف الفجوات. المعيار يرافق وكيل <strong>Gemini Deep Research</strong> عبر Interactions API؛ للسوق العربي في الاستشارات والإعلام والتمويل: لغة مشتركة تفصل بين العروض التسويقية والأداء القابل للتدقيق قبل توقيع عقد سنوي.</p>
      <p>لماذا يهمّك: البحث العميق أصبح منتجًا مدفوعًا؛ المعايير تُسرّع المشتريات المؤسسية؛ الشفافية تبني الثقة في اللغة العربية؛ من يُقيّم قبل البيع يفوز بعقود أطول.</p>
      <p>القدرات الأساسية: معيار مفتوح؛ مهام ويب واقعية؛ مقارنة وكلاء؛ اقتباسات؛ تكامل API.</p>
      <p>للمبدعين العرب: مكتب «تدقيق وكلاء البحث» — من يُشغّل DeepSearchQA على حل العميل + تقرير عربي + توصيات تحسين بـ1160–9520 دولار إعدادًا + 290–1160 دولار/شهر للمتابعة يخدم صناديق استثمار ومنصات إعلام وشركات ذكاء اصطناعي.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google DeepSearchQA Arabic؟</h3>
        <ul>
          <li><strong>تقييم وكيل بحث + تقرير امتثال بالعربية:</strong> 8–20 يومًا — 1160–9520 دولار/عميل.</li>
          <li><strong>إعادة القياس بعد كل إصدار نموذج شهريًا:</strong> — 290–1160 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 حالات اختبار قطاعية (طاقة، صحة، تجزئة):</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «بيع بحث عميق بأرقام لا بشعارات»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">DeepSearchQA</span>
        <span class="tag">Benchmark</span>
        <span class="tag">Research</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Gemini Nano Banana Pro Search Arabic: صور تفكيرية داخل البحث — للعلامات والمعلّمين والتسويق!</h2>
      <p class="article-lead">«المحتوى البصري يُستهلك في ثوانٍ لكن إنتاجه يأكل أيام فريق كامل». في ديسمبر 2025، وسّعت <strong>Google</strong> نموذج التوليد <strong>Nano Banana Pro</strong> داخل <strong>وضع AI في Search</strong> تحت اسم <strong>Gemini Nano Banana Pro Search Arabic</strong> في عشرات الدول بلغة الإنجليزية للمشتركين Pro وUltra، مع توسعات إضافية للجمهور في الولايات المتحدة. الفكرة: من صفحة البحث نفسها تُنشئ رسومًا توضيحية ولوحات تعليمية ومشاهد تسويقية دون الانتقال إلى أداة منفصلة. للمبدع العربي: قناة جديدة لخدمات «تصميم سريع» موجهة لحملات محلية ومؤسسات تعليمية تحتاج مرئيات عربية-إنجليزية متسقة.</p>
      <p>لماذا يهمّك: الصور ترفع التحويل في الإعلانات؛ المعلّمون يحتاجون شروحات مرئية؛ العلامات الصغيرة لا تملك استوديو دائم؛ البحث كمنصة توزيع يُقلّل الاحتكاك.</p>
      <p>القدرات الأساسية: توليد صور في Search؛ Nano Banana Pro؛ وضع AI؛ Pro وUltra؛ توسع جغرافي.</p>
      <p>للمبدعين العرب: وكالة «صور من البحث» — من يُبني 12 قالب حملة (تعليم، عقار، مطاعم) + دليل prompts عربي بـ1080–8880 دولار إعدادًا + 270–1080 دولار/شهر للتحديث يخدم تسويق رقمي ومدارس خاصة ومتاجر إلكترونية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini Nano Banana Pro Search Arabic؟</h3>
        <ul>
          <li><strong>قوالب حملات بصرية + دليل prompts عربي:</strong> 6–16 يومًا — 1080–8880 دولار/عميل.</li>
          <li><strong>تحديث المواسم والعروض شهريًا:</strong> — 270–1080 دولار/عميل/شهر.</li>
          <li><strong>حزمة 20 صورة نموذجية لقطاع واحد:</strong> — 48–192 دولار/حزمة.</li>
          <li><strong>ورش «حملة إعلانية من صفحة بحث واحدة»:</strong> — 36–144 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Nano Banana Pro</span>
        <span class="tag">Search</span>
        <span class="tag">Imaging</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Google Antigravity IDE Arabic: سطح مكتب وكيلي — محرر ومخطط مهام وسجل تنفيذ في مكان واحد!</h2>
      <p class="article-lead">«الوكيل أنجز التعديل لكن لا أحد يعرف أين توقف أو ماذا سيحدث تاليًا». مع منصة <strong>Google Antigravity IDE Arabic</strong>، تقدّم Google تجربة تطوير وكيلية على سطح المكتب: محرر مألوف، لوحة مهام للوكلاء، وسجل يُوضح الخطوات والأدوات التي نُفّذت — مصممة لبناء تطبيقات حقيقية باستخدام نماذج Gemini عبر API وVertex. المنصة تتكامل مع إطلاقات ديسمبر من Flash وDeep Research؛ للمطوّرين العرب: بديل منظم لسلسلة أوامر متفرقة، وقاعدة لبيع «فرق وكيل جاهزة» لقطاعات التجارة والتعليم والخدمات.</p>
      <p>لماذا يهمّك: الوكلاء دون واجهة إدارة يخيفون الإدارة؛ السجل يُسهّل التدقيق؛ سطح المكتب يُقلّل كسر السياق؛ المنتجات العربية تحتاج شريك تنفيذ لا منافس عشوائي.</p>
      <p>القدرات الأساسية: IDE وكيلي؛ تخطيط مهام؛ سجل تنفيذ؛ Gemini وVertex؛ تطوير تطبيقات.</p>
      <p>للمبدعين العرب: شركة «Antigravity كخدمة» — من يُسلّم 3 تطبيقات نموذجية (متجر، بوابة تعليم، لوحة عمليات) + تدريب فرق بـ1240–10160 دولار إعدادًا + 310–1240 دولار/شهر للدعم يخدم شركات متوسطة ومراكز تدريب تقني.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google Antigravity IDE Arabic؟</h3>
        <ul>
          <li><strong>حزمة 3 تطبيقات نموذجية + تدريب فرق:</strong> 10–22 يومًا — 1240–10160 دولار/عميل.</li>
          <li><strong>مراقبة سجل الوكلاء وتحسين التدفق شهريًا:</strong> — 310–1240 دولار/عميل/شهر.</li>
          <li><strong>كتالوج 15 مهمة وكيل جاهزة (CRUD، تقارير، تكامل):</strong> — 60–240 دولار/حزمة.</li>
          <li><strong>ورش «أول تطبيق وكيلي في يومين»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Antigravity</span>
        <span class="tag">IDE</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 06-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="06-12-2026 -- 12-AM.html">
          📰 6 ديسمبر 2026 — 12 صباحًا (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "06-12-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/06-12-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/06-12-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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