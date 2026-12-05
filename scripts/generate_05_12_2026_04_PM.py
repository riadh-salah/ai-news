#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 05-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "05-12-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "GPT-5.2-Codex Arabic · Google Disco GenTabs Arabic · "
    "Gemini SynthID Video Verification Arabic · Gemini 2.5 Flash Native Audio Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — GPT-5.2-Codex Arabic، Google Disco GenTabs Arabic، Gemini SynthID Video Verification Arabic، Gemini 2.5 Flash Native Audio Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 5 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من GPT-5.2-Codex Arabic الذي يُطيل مهام البرمجة ساعات عبر ضغط السياق وإصلاحات ضخمة، إلى Google Disco GenTabs Arabic الذي يُحوّل عشرات التبويبات إلى تطبيق ويب تفاعلي واحد، ومن Gemini SynthID Video Verification Arabic الذي يكشف مقاطع الذكاء الاصطناعي في الفيديو والصوت، إلى Gemini 2.5 Flash Native Audio Arabic الذي يُجري حوارات صوتية طبيعية وترجمة فورية في السماعات — أربع قصص مسائية في 5 ديسمبر 2026 لمن يريد دخلًا من الكود الطويل والتصفح الذكي والتحقق من المحتوى والصوت التفاعلي!</h1>
      <p class="hero-sub">مساء الهندسة والتجربة والثقة والصوت: OpenAI تُرسل وكيل كود أقوى لمهاجرات ويندوز وأمن سيبراني، وGoogle Labs تعيد ترتيب الفوضى الرقمية كأدوات جاهزة، والتحقق من الفيديو يحمي العلامات من الأخبار المزيفة، والنماذج الصوتية تفتح منتجات دعم وترجمة وحجز بلا لوحة مفاتيح. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 5 ديسمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>GPT-5.2-Codex Arabic: وكيل كود يعمل ساعات — مهاجرات ويندوز وأمن سيبراني بجدية!</h2>
      <p class="article-lead">«المشروع يحتاج إعادة هيكلة لآلاف الملفات والجلسة تنتهي قبل أن يفهم الوكيل البنية كاملة». في ديسمبر 2025، أطلقت <strong>OpenAI</strong> <strong>GPT-5.2-Codex Arabic</strong>: نسخة من GPT-5.2 مُحسّنة لوكيل <strong>Codex</strong> عبر كل واجهات Codex للمشتركين المدفوعين. التحسينات تشمل <strong>ضغط السياق</strong> لعمل طويل الأمد دون فقدان الهدف، وأداء أقوى على التغييرات الكبيرة مثل إعادة الهيكلة والمهاجرات، ودعم أفضل لبيئات <strong>Windows</strong>، وقدرات أمن سيبراني أعمق. الشركة تطرح البرنامج تدريجيًا مع ضمانات أمان، وتجرب برنامجًا مدعوًا للمحترفين المعتمدين في الأمن — إشارة إلى أن الكود الطويل أصبح منتجًا لا تجربة ليلية.</p>
      <p>لماذا يهمّك: فرق التقنية العربية تستورد مشاريع أجنبية وتحتاج مهاجرات آمنة؛ الوكيل الطويل يُقلّل تكلفة الساعات البشرية؛ ويندوز لا يزال سوقًا كبيرًا في المؤسسات؛ خدمات الأمن تربط الذكاء الاصطناعي بالامتثال لا بالمخاطرة.</p>
      <p>القدرات الأساسية: ضغط سياق لعمل طويل؛ refactors وmigrations؛ Windows محسّن؛ أمن سيبراني؛ Codex لكل المستخدمين المدفوعين.</p>
      <p>للمبدعين العرب: مكتب «مهاجرات Codex» — من يُصمّم حزمة مهاجرة + مراجعة أمن + تدريب فريق بـ1280–10480 دولار إعدادًا + 320–1280 دولار/شهر للمتابعة يخدم شركات برمجيات وبنوك تقنية ومكاتب تكامل.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من GPT-5.2-Codex Arabic؟</h3>
        <ul>
          <li><strong>حزمة مهاجرة كود + حوكمة Codex مؤسسية:</strong> 10–24 يومًا — 1280–10480 دولار/عميل.</li>
          <li><strong>مراجعة جلسات الوكيل وتقليل التكلفة شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>قائمة تحقق أمن لـ10 سيناريو Codex:</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «مهاجرة آمنة بوكيل يعمل ساعات»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">OpenAI</span>
        <span class="tag">GPT-5.2-Codex</span>
        <span class="tag">Codex</span>
        <span class="tag">Cybersecurity</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Google Disco GenTabs Arabic: من فوضى التبويبات إلى تطبيق ويب واحد — بحث ورحلات بلا إرهاق!</h2>
      <p class="article-lead">«عشرون تبويبًا مفتوحًا لتخطيط رحلة ولا أحد يتذكر أين وضع السعر الأفضل». من <strong>Google Labs</strong> جاءت تجربة <strong>Google Disco GenTabs Arabic</strong>: متصفح تجريبي يضم <strong>GenTabs</strong> — أداة تُركّب تبويباتك المفتوحة وسجل المحادثة لتبني تطبيقات ويب تفاعلية مخصّصة لمهمتك الحالية. بدل التنقل بين الصفحات، تحصل على لوحة واحدة تجمع المقارنات والجداول والخطوات التالية؛ البحث المعقّد وتخطيط السفر وإدارة المهام عبر الإنترنت يتحول من تشتت إلى أداة مركّزة. للمستخدم العربي الذي يجمع معلومات بالعربية والإنجليزية، الفكرة بوابة لمنتجات «مساعد بحث» و«مخطّط رحلات» مبنية على نفس المنطق.</p>
      <p>لماذا يهمّك: الإرهاق الرقمي تكلفة حقيقية على الإنتاجية؛ توليد واجهة من السياق يُكمّل الوكلاء النصية؛ السفر والتعليم والمشتريات الكبيرة أسواق عربية ضخمة؛ المبكرون يبيعون قوالب GenTabs لقطاعات محددة.</p>
      <p>القدرات الأساسية: تجميع تبويبات؛ تطبيقات ويب تفاعلية؛ سياق محادثة؛ تجربة Labs؛ مهام معقّدة أونلاين.</p>
      <p>للمبدعين العرب: استوديو «تبويب واحد» — من يُبني 6 قوالب GenTabs لقطاع (سياحة، تعليم، عقار) + دليل استخدام بـ1140–9360 دولار إعدادًا + 285–1140 دولار/شهر للتحديث يخدم وكالات سفر ومنصات تعليم وشركات تسويق.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google Disco GenTabs Arabic؟</h3>
        <ul>
          <li><strong>قوالب GenTabs لقطاع + تدريب فرق بحث:</strong> 8–20 يومًا — 1140–9360 دولار/عميل.</li>
          <li><strong>صيانة القوالب وربط مصادر بيانات شهريًا:</strong> — 285–1140 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 تدفقات (رحلة، مقارنة أسعار، تعليم):</strong> — 56–224 دولار/حزمة.</li>
          <li><strong>ورش «من تبويبات متشعبة إلى لوحة قرار»:</strong> — 40–160 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Disco</span>
        <span class="tag">GenTabs</span>
        <span class="tag">Labs</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Gemini SynthID Video Verification Arabic: ارفع الفيديو وتعرف أين لمس الذكاء الاصطناعي الصورة والصوت!</h2>
      <p class="article-lead">«فيديو انتشر على المنصات ولا أحد يعرف إن كان مزيّفًا». أضافت <strong>Google</strong> إلى تطبيق <strong>Gemini</strong> أدوات تحقق جديدة تحت مظلة <strong>Gemini SynthID Video Verification Arabic</strong>: يمكنك رفع مقطع حتى <strong>100 ميغابايت</strong> أو <strong>90 ثانية</strong> والسؤال مباشرةً إن كان المحتوى مُولَّدًا أو مُعدَّلًا بأدوات Google AI. يعتمد Gemini على علامات <strong>SynthID</strong> غير المرئية لتحليل المسارين البصري والصوتي، وتحديد المقاطع التي تحتوي على عناصر مُولَّدة بالذكاء الاصطناعي. للإعلام العربي والعلامات والمنصات التعليمية: طبقة ثقة سريعة قبل النشر أو الاستثمار في حملة مبنية على فيديو مشكوك فيه.</p>
      <p>لماذا يهمّك: الأخبار المزيفة بالفيديو تُضر بالسمعة خلال ساعات؛ التحقق يصبح خدمة B2B؛ المحتوى المرخّص يحتاج إثبات أصل؛ التعليم والامتثال يطلبان أدلة قابلة للتدقيق.</p>
      <p>القدرات الأساسية: رفع فيديو؛ SynthID بصري وصوتي؛ تحديد المقاطع؛ حتى 90 ثانية؛ تطبيق Gemini.</p>
      <p>للمبدعين العرب: مكتب «تحقق قبل البث» — من يُدمج سير تحقق + تقارير + تدريب محررين بـ1120–9200 دولار إعدادًا + 280–1120 دولار/شهر للمراقبة يخدم قنوات إخبارية ووكالات علاقات عامة ومنصات UGC.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini SynthID Video Verification Arabic؟</h3>
        <ul>
          <li><strong>سير تحقق مؤسسي + تقارير امتثال:</strong> 7–18 يومًا — 1120–9200 دولار/عميل.</li>
          <li><strong>مراجعة حالات مشبوهة وتدريب محررين شهريًا:</strong> — 280–1120 دولار/عميل/شهر.</li>
          <li><strong>حزمة سياسة نشر فيديو + قائمة تحقق:</strong> — 54–216 دولار/حزمة.</li>
          <li><strong>ورش «اكتشاف التلاعب البصري للصحفيين»:</strong> — 38–152 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini</span>
        <span class="tag">SynthID</span>
        <span class="tag">Trust</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Gemini 2.5 Flash Native Audio Arabic: حوار صوتي طبيعي وترجمة فورية في سماعاتك — 70+ لغة!</h2>
      <p class="article-lead">«الروبوت الصوتي يقطع المستخدم ولا يفهم التعليمات المعقّدة». حدّثت <strong>Google</strong> نموذج <strong>Gemini 2.5 Flash Native Audio Arabic</strong> لمحادثات أقرب للبشر: تدفق أنعم، دقة أعلى، واستجابة أفضل للتعليمات في سير عمل معقّدة. النموذج متاح في <strong>AI Studio</strong> و<strong>Vertex AI</strong> و<strong>Gemini Live</strong> ولأول مرة في <strong>Search Live</strong>. بالتوازي، أُطلقت تجربة <strong>ترجمة كلام حية</strong> في تطبيق Google Translate: أكثر من <strong>70 لغة</strong> إلى سماعاتك مع الحفاظ على نبرة المتحدث الأصلية — بوابة لسياح عرب، ومراكز اتصال ثنائية اللغة، ومنتجات دعم صوتي دون كتابة.</p>
      <p>لماذا يهمّك: الصوت يفتح أسواق من لا يكتب بسهولة؛ الترجمة الحية تخدم السياحة والتجارة العابرة للحدود؛ Gemini Live يُسرّع بناء وكلاء صوت؛ المؤسسات تبيع «مكتب استقبال ذكي» بلهجات متعددة.</p>
      <p>القدرات الأساسية: صوت أصلي Flash؛ Gemini Live وSearch Live؛ Vertex وAI Studio؛ ترجمة حية 70+ لغة؛ حفظ النبرة.</p>
      <p>للمبدعين العرب: وكالة «صوت أولًا» — من يُصمّم 4 وكلاء صوت (حجز، دعم، ترجمة، تعليم) + اختبار لهجات بـ1220–10000 دولار إعدادًا + 305–1220 دولار/شهر للضبط يخدم فنادق وعيادات ومتاجر إلكترونية عربية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini 2.5 Flash Native Audio Arabic؟</h3>
        <ul>
          <li><strong>حزمة وكلاء صوت + تكامل CRM وهاتف:</strong> 9–22 يومًا — 1220–10000 دولار/عميل.</li>
          <li><strong>ضبط اللهجة ومراقبة الجودة الصوتية شهريًا:</strong> — 305–1220 دولار/عميل/شهر.</li>
          <li><strong>حزمة ترجمة حية لفعاليات ومؤتمرات:</strong> — 72–288 دولار/يوم فعالية.</li>
          <li><strong>ورش «بناء مساعد صوتي عربي في أسبوع»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Native Audio</span>
        <span class="tag">Gemini Live</span>
        <span class="tag">Translation</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 05-12-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="05-12-2026 -- 04-PM.html">
          📰 5 ديسمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "05-12-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/05-12-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/05-12-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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