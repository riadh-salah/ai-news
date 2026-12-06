#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 320-06-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 320
FILE_STEM = f"{EDITION_NUM}-06-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Cursor Debug Mode Arabic · Mistral Devstral 2 Vibe CLI Arabic · "
    "Meta Ads MCP Arabic · Adobe ChatGPT Apps Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Cursor Debug Mode Arabic، Mistral Devstral 2 Vibe CLI Arabic، Meta Ads MCP Arabic، Adobe ChatGPT Apps Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 6 ديسمبر 2026 | 8 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>من Cursor Debug Mode Arabic الذي يحوّل الإصلاح من تخمين إلى سجلات تشغيل حقيقية، إلى Mistral Devstral 2 Vibe CLI Arabic الذي يفتح وكيل برمجة مفتوح المصدر في الطرفية، ومن Meta Ads MCP Arabic الذي يُدير حملاتك من داخل Cursor دون لوحة منفصلة، إلى Adobe ChatGPT Apps Arabic الذي يجلب Photoshop وExpress وAcrobat إلى 800 مليون مستخدم أسبوعيًا — أربع قصص صباحية في 6 ديسمبر 2026 لمن يريد دخلًا من الجودة والسرعة والتسويق والإبداع!</h1>
      <p class="hero-sub">صباح الوكلاء الواقعية: تصحيح أخطاء بخطوات قابلة للقياس، برمجة بلا أسرار مع Mistral، إعلانات Meta عبر بروتوكول MCP، وإبداع Adobe داخل محادثة واحدة. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عناوين تشدّك وفقرات تُبقيك حتى آخر سطر.</p>
      <div class="hero-meta">
        <span>📅 6 ديسمبر 2026</span>
        <span>🌅 8 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
        <span>🔢 الإصدار {EDITION_NUM}</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Cursor Debug Mode Arabic: وضع تصحيح يقرأ سجلات التشغيل — أصل المشكلة قبل سطر الإصلاح!</h2>
      <p class="article-lead">«الوكيل أعاد كتابة نصف المشروع والخطأ ما زال يظهر في الإنتاج». في ديسمبر 2025، أطلقت <strong>Cursor</strong> وضع <strong>Debug Mode Arabic</strong>: حلقة وكيل جديدة مبنية على بيانات التشغيل الفعلية لا على التخمين. تختار الوضع من القائمة، تصف العطل بالتفصيل، فيُولّد الوكيل فرضيات متعددة، يُدرج نقاط تسجيل في الكود، ثم يطلب منك إعادة إنتاج الخطأ ليجمع الحالات والمسارات الزمنية. بعد ذلك يُقدّم إصلاحًا مركزًا—غالبًا بضع أسطر—وتُتحقق أنت يدويًا قبل أن يزيل الأدوات المؤقتة ويترك تغييرًا نظيفًا جاهزًا للنشر. للفرق العربية في FinTech والتجارة: ساعات أقل على الأخطاء «الشبحية»، وعقود صيانة أوضح للعملاء.</p>
      <p>لماذا يهمّك: أخطاء الإنتاج تكلف الثقة أكثر من الوقت؛ السجلات تُنهي جدالات «عندي يعمل»؛ التحقق البشري يمنع إصلاحات تجميلية؛ الاستشارات التقنية تُسعّر التصحيح كقيمة لا كساعات عشوائية.</p>
      <p>القدرات الأساسية: فرضيات متعددة؛ تسجيل تشغيلي؛ إعادة إنتاج الخطأ؛ إصلاح مركّز؛ تحقق بشري؛ تنظيف تلقائي للأدوات.</p>
      <p>للمبدعين العرب: مكتب «تصحيح بوضع Debug» — من يُسلّم بروتوكول فرضيات + قوالب تسجيل + تقرير ما بعد الإصلاح بـ980–8120 دولار/عقد + 245–980 دولار/شهر لصيانة الحالات الحرجة يخدم شركات SaaS ومتاجر إلكترونية وفرق موبايل.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Cursor Debug Mode Arabic؟</h3>
        <ul>
          <li><strong>حزمة تصحيح 5 حالات إنتاج مع تقارير:</strong> 6–14 يومًا — 980–8120 دولار/عميل.</li>
          <li><strong>مراقبة أخطاء متكررة وتحديث قوالب التسجيل شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>كتالوج 12 سيناريو عطل شائع (API، واجهة، تزامن):</strong> — 52–208 دولار/حزمة.</li>
          <li><strong>ورش «من تخمين الوكيل إلى إصلاح مُثبت»:</strong> — 38–152 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Cursor</span>
        <span class="tag">Debug Mode</span>
        <span class="tag">Agents</span>
        <span class="tag">Runtime</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Mistral Devstral 2 Vibe CLI Arabic: نموذج برمجة مفتوح وواجهة طرفية — وكيلك داخل المشروع كله!</h2>
      <p class="article-lead">«الوكيل يرى الملف المفتوح فقط ويُفسد البنية عبر المجلدات». أعلنت <strong>Mistral</strong> عن عائلة <strong>Devstral 2 Arabic</strong> بنسختين: 123 مليار معرّفة و24 مليارًا للأجهزة الأخف، بتراخيص مفتوحة تُشجّع النشر المحلي والسحابي. بالتوازي، أُطلق <strong>Mistral Vibe CLI Arabic</strong>: مساعد سطر أوامر يفهم هيكل المشروع وحالة Git، يُنفّذ تعديلات متعددة الملفات، يقبل مراجع @ للملفات و! للأوامر، ويُكمل المهام عبر بروتوكول التواصل بين الوكلاء في محررك المفضل. النموذج الكبير متاح مجانًا عبر واجهة Mistral لفترة إطلاق — فرصة للمطورين العرب لبناء منتجات «كود بلا حدود ترخيص» وبيع دعم تخصيص ونشر خاص.</p>
      <p>لماذا يهمّك: البرمجة الوكيلية لم تعد حكرًا على مزود واحد؛ الطرفية تُسرّع المسار من الفكرة إلى دمج؛ الترخيص المفتوح يُريح المؤسسات في الشرق الأوسط؛ الوكالات تُضيف قيمة بالتخصيص والحوكمة لا ببيع الوصول فقط.</p>
      <p>القدرات الأساسية: Devstral 2 وDevstral Small 2؛ Vibe CLI مفتوح المصدر؛ سياق مشروع كامل؛ تكامل IDE؛ إعداد config.toml؛ موافقة أدوات قابلة للضبط.</p>
      <p>للمبدعين العرب: شركة «نشر Devstral محليًا» — من يُثبت النموذج على GPU خاص + سياسات أدوات + تدريب فرق بـ1100–9020 دولار إعدادًا + 275–1100 دولار/شهر للتحديث يخدم بنوك ومشغلي سحابة ومراكز بحث.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Mistral Devstral 2 Vibe CLI Arabic؟</h3>
        <ul>
          <li><strong>نشر خاص + سياسات أمان أدوات + ورشة يومين:</strong> 9–18 يومًا — 1100–9020 دولار/عميل.</li>
          <li><strong>تحديث نماذج وضبط سير العمل شهريًا:</strong> — 275–1100 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قوالب مهام وكيل (ترحيل، مراجعة، اختبار):</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «أول PR بـ Vibe CLI في 90 دقيقة»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Mistral</span>
        <span class="tag">Devstral 2</span>
        <span class="tag">Vibe CLI</span>
        <span class="tag">Open Source</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Meta Ads MCP Arabic: حملات فيسبوك وإنستغرام من داخل الوكيل — أداء وإنشاء وتجارب بلا تبديل تبويب!</h2>
      <p class="article-lead">«فريق التسويق يعيش في Ads Manager والمطور يعيش في Cursor ولا يلتقيان». أطلقت <strong>Meta</strong> خوادم <strong>Model Context Protocol</strong> رسمية بعيدة، أبرزها <strong>Meta Ads MCP Arabic</strong> على <code>mcp.facebook.com/ads</code>: وكيلك يحلّل أداء الحملات، ينشئ إعلانات وكتالوجات، يراجع سلامة الإشارة، يُشغّل تجارب A/B، ويبحث في مركز المساعدة — بصلاحيات محددة وقابلة للتدقيق. العميل موثّق: Cursor وCodex CLI وClaude Code وGemini CLI وLangChain وZed وغيرها. للمسوّقين العرب ووكالات النمو: أتمتة تقارير يومية بلغة طبيعية، ومسودات حملات لعشرات العلامات دون نسخ يدوي بين المنصات.</p>
      <p>لماذا يهمّك: الإعلانات المدفوعة تُحرّك نمو المتاجر العربية؛ MCP يُوحّد الوصول الآمن؛ التقارير الآلية تُقلّل تكلفة الفريق؛ التجارب المنتظمة ترفع العائد على الإنفاق.</p>
      <p>القدرات الأساسية: تحليل حملات؛ إنشاء وتعديل إعلانات؛ صحة الإشارة؛ تجارب وسجلات؛ بحث مساعدة؛ صلاحيات نطاقية.</p>
      <p>للمبدعين العرب: وكالة «MCP للنمو» — من يُبني 8 قوالب تقرير صوتي/نصي + سير موافقة داخلي + تدريب مسوّقين بـ1050–8610 دولار إعدادًا + 262–1050 دولار/شهر للمتابعة يخدم تجارة إلكترونية وعيادات وعقارات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Meta Ads MCP Arabic؟</h3>
        <ul>
          <li><strong>لوحة وكيل + قوالب تقارير يومية بالعربية:</strong> 7–16 يومًا — 1050–8610 دولار/عميل.</li>
          <li><strong>مراجعة تجارب وتحسين ميزانيات أسبوعيًا:</strong> — 262–1050 دولار/عميل/شهر.</li>
          <li><strong>حزمة إطلاق حملة موسمية (رمضان، عودة مدارس):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «إعلانات Meta من محادثة واحدة»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Meta</span>
        <span class="tag">Ads MCP</span>
        <span class="tag">Marketing</span>
        <span class="tag">MCP</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Adobe ChatGPT Apps Arabic: Photoshop وExpress وAcrobat داخل المحادثة — إبداع للجميع بلا منحنى تعلم!</h2>
      <p class="article-lead">«العميل يريد صورة دعائية الآن لكن المصمم في إجازة». في 10 ديسمبر 2025، أطلقت <strong>Adobe</strong> تطبيقات <strong>Adobe ChatGPT Apps Arabic</strong>: <strong>Photoshop</strong> و<strong>Adobe Express</strong> و<strong>Acrobat</strong> داخل <strong>ChatGPT</strong> لـ800 مليون مستخدم أسبوعيًا — مجانًا على الويب وسطح المكتب وiOS، مع Express على أندرويد. تصف ما تريد بالكلمات: تحسين صورة عطلة، دعوة حفل، أو مستند PDF مصقول، والتطبيق ينفّذ عبر تقنية Adobe داخل المحادثة. للمبدعين العرب: خدمات «استوديو كلامي» للعلامات الصغيرة، مدارس، ومنظمات مجتمعية تحتاج مرئيات احترافية دون اشتراك معقد.</p>
      <p>لماذا يهمّك: المحتوى البصري يقود المبيعات في السوق العربي؛ ChatGPT واسع الانتشار؛ الإبداع المدمج يُقلّل الاحتكاك؛ فرص جديدة لتدريب وقوالب prompts عربية قطاعية.</p>
      <p>القدرات الأساسية: Photoshop في ChatGPT؛ Express متعدد المنصات؛ Acrobat للمستندات؛ واجهة حوارية؛ إتاحة عالمية مجانية؛ إبداع وكيلي.</p>
      <p>للمبدعين العرب: استوديو «برومبت إبداعي» — من يُسلّم 30 قالبًا عربيًا (مطاعم، عيادات، تعليم) + دليل جودة علامة بـ990–8130 دولار + 248–990 دولار/شهر لتحديث المواسم يخدم SME ووكالات محتوى ومؤثرين.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Adobe ChatGPT Apps Arabic؟</h3>
        <ul>
          <li><strong>مكتبة برومبتات علامة + دليل هوية بصرية:</strong> 5–12 يومًا — 990–8130 دولار/عميل.</li>
          <li><strong>تحديث قوالب المواسم والعروض شهريًا:</strong> — 248–990 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 أصلًا جاهزًا لحملة واحدة:</strong> — 50–200 دولار/حزمة.</li>
          <li><strong>ورش «صورة ومستند احترافي من جملة واحدة»:</strong> — 36–144 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Adobe</span>
        <span class="tag">ChatGPT</span>
        <span class="tag">Photoshop</span>
        <span class="tag">Creativity</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار {FILE_STEM}</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="{FILE_STEM}.html">
          📰 #{EDITION_NUM} — 6 ديسمبر 2026 — 8 صباحًا (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if FILE_STEM not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = f"news/{FILE_STEM}.html"
    encoded = FILE_STEM.replace(" ", "%20")
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/{encoded}.html) — أحدث إصدار #{EDITION_NUM} ({TOPICS_PLAIN}) "
        f"(4 أخبار + أفكار ربح من AI)"
    )
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if "أحدث إصدار" in line and "news/" in line:
            if FILE_STEM in line:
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
        "dolgar",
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