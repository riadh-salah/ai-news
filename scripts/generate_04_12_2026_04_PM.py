#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 04-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "04-12-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "GPT-5.1 Codex Max API Arabic · Vercel AI SDK 6 Arabic · "
    "Disney Sora Licensing Arabic · Cursor Codex Agent Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — GPT-5.1 Codex Max API Arabic، Vercel AI SDK 6 Arabic، Disney Sora Licensing Arabic، Cursor Codex Agent Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 4 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من GPT-5.1 Codex Max API Arabic الذي يُكمّل مهام برمجية ساعات عبر ضغط السياق وواجهة Responses، إلى Vercel AI SDK 6 Arabic الذي يُثبّت وكلاء قابلة لإعادة الاستخدام ودعم MCP كاملًا مع OAuth، ومن Disney Sora Licensing Arabic الذي يُحوّل أكثر من 200 شخصية إلى فيديوهات قصيرة قابلة للمشاركة باتفاق ثلاثي السنوات، إلى Cursor Codex Agent Arabic الذي يُحسّن استدعاء الأدوات ويحافظ على تتبّع التفكير لنماذج Codex — أربع قصص مسائية في 4 ديسمبر 2026 لمن يريد دخلًا من البرمجة الوكيلية والفيديو المرخّص وأطر التطوير الحديثة!</h1>
      <p class="hero-sub">مساء الكود الطويل والمعايير والترخيص والمحررات: النموذج يعمل ساعات دون أن ينسى الهدف، والإطار يُصدّر وكيلًا واحدًا لكل المنتج، وDisney يفتح بوابة محتوى مرخّص لصنّاع المحتوى، وCursor يُرقّي التجربة مع أحدث Codex. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 4 ديسمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>GPT-5.1 Codex Max API Arabic: واجهة برمجة تطبيقات للمهام الطويلة — refactors ليلية دون انقطاع الذاكرة!</h2>
      <p class="article-lead">«المهندس ذهب للمنزل والـ refactor على 80 ملفًا توقّف عند حد السياق». في 4 ديسمبر 2025، أتاحت <strong>OpenAI</strong> <strong>GPT-5.1 Codex Max API Arabic</strong> عبر واجهة <strong>Responses</strong> للجميع: نموذج مُصمّم للبرمجة الوكيلية يستخدم <strong>compaction</strong> ليقصّ التاريخ مع الإبقاء على الأهداف، فيستمر في إصلاح الاختبارات وإعادة هيكلة المشاريع عبر ملايين الرموز. نافذة 400 ألف رمز، مخرجات حتى 128 ألف رمز، دعم الصور، البحث على الويب، والمخرجات المهيكلة — ومُحسّن لبيئات Windows والسير العملية الحقيقية في مراجعة الطلبات والواجهات الأمامية. للفرق العربية: من يبيع «وكيل ليلي» يُسلّم تقريرًا صباحيًا بفرع جاهز للمراجعة يختصر أشهر توظيف مساعدين.</p>
      <p>المشكلة التي حلّتها: النماذج السابقة كانت تفقد الخطة عند امتلاء السياق؛ الضغط يُحافظ على التركيز؛ الكفاءة في الرموز تُخفّض التكلفة بنسبة ملحوظة على مهام مثل SWE-bench؛ التكامل مع Cursor وCLI ومراجعة الكود يعني مسارًا واحدًا من الفكرة إلى الدمج.</p>
      <p>القدرات الأساسية: Responses API؛ compaction؛ 400K سياق؛ وكيل متعدد الساعات؛ صور ويب؛ Windows؛ مراجعة PR.</p>
      <p>للمبدعين العرب: استوديو «فرق هندسية وكيلية» — من يُركّب GPT-5.1 Codex Max مع سياسات فرع وحوكمة بـ1420–11800 دولار إعدادًا + 355–1420 دولار/شهر لمراقبة التكلفة والجودة يخدم شركات SaaS وقطاع مالي وتجارة إلكترونية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من GPT-5.1 Codex Max API Arabic؟</h3>
        <ul>
          <li><strong>حزمة وكيل Codex + سياسات فرع + مراجعة آمنة:</strong> 10–24 يومًا — 1420–11800 دولار/عميل.</li>
          <li><strong>مراقبة الرموز وتقارير الجودة أسبوعيًا:</strong> — 355–1420 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب مهام (refactor، tests، docs):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>ورش «مهام ليلية آمنة مع Codex Max»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">OpenAI</span>
        <span class="tag">Codex Max</span>
        <span class="tag">Responses API</span>
        <span class="tag">Agentic</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Vercel AI SDK 6 Arabic: وكيل واحد لكل التطبيق — MCP مستقر مع OAuth وموارد وprompts!</h2>
      <p class="article-lead">«كل مسار في المنتج يُعيد تعريف الأدوات من الصفر». مع إطلاق <strong>Vercel AI SDK 6 Arabic</strong>، أصبحت فئة <strong>Agent</strong> تُعرّف النموذج والتعليمات والأدوات مرة واحدة ثم تُستخدم في الواجهة والخادم مع تدفق UI آمن الأنواع. حزمة <strong>@ai-sdk/mcp</strong> خرجت من التجريب إلى الاستقرار: مصادقة OAuth، الموارد (resources)، قوالب prompts الجاهزة، و<strong>elicitation</strong> عندما يطلب الخادم إدخالًا من المستخدم. للمطورين العرب على Next.js: تطبيق واحد يتصل بخوادم MCP للمحاسبة والدعم والتسويق دون تكرار طبقة التكامل في كل صفحة.</p>
      <p>المشكلة التي حلّتها: التجزئة بين «وكيل المحادثة» و«وكيل الخلفية»؛ SDK يوحّد الاستدعاء؛ MCP المستقر يُقلّل الشيفرات المؤقتة؛ OAuth يُرضي فرق الأمان؛ البث للواجهة يبقى سلسًا مع React وSvelte.</p>
      <p>القدرات الأساسية: Agent abstraction؛ MCP مستقر؛ OAuth؛ resources وprompts؛ elicitation؛ UI streaming.</p>
      <p>للمبدعين العرب: مكتب «تطبيقات Next + MCP» — من يُسلّم منتجًا بثلاث خوادم أدوات وحواجز صلاحيات بـ1280–10560 دولار إعدادًا + 320–1280 دولار/شهر للتحديث يخدم شركات ناشئة ووكالات رقمية في المنطقة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Vercel AI SDK 6 Arabic؟</h3>
        <ul>
          <li><strong>تطبيق Agent + ربط 2–3 خوادم MCP مع OAuth:</strong> 9–22 يومًا — 1280–10560 دولار/عميل.</li>
          <li><strong>تحديث الأدوات ومراجعة الأمان شهريًا:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 4 قوالب وكلاء (دعم، مبيعات، موارد بشرية):</strong> — 64–256 دولار/حزمة.</li>
          <li><strong>ورش «من صفحة واحدة إلى وكيل حي بـ AI SDK 6»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Vercel</span>
        <span class="tag">AI SDK 6</span>
        <span class="tag">MCP</span>
        <span class="tag">Next.js</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Disney Sora Licensing Arabic: أكثر من 200 شخصية مرخّصة — فيديو قصير للسوشيال باتفاق ثلاثي السنوات!</h2>
      <p class="article-lead">«المؤثر يريد مشهدًا بشخصية محبوبة دون مخاطرة قانونية». في 11 ديسمبر 2025، أعلنت <strong>The Walt Disney Company</strong> و<strong>OpenAI</strong> اتفاق <strong>Disney Sora Licensing Arabic</strong> لثلاث سنوات: منصة <strong>Sora</strong> تُولّد فيديوهات قصيرة يوجّهها المستخدم من أكثر من 200 شخصية من Disney وMarvel وPixar وStar Wars — أزياء ودعائم ومركبات وبيئات أيقونية دون صوت أو ملامح ممثلين حقيقيين. مجموعات مُنتقاة تُعرض على Disney+؛ Disney تستثمر مليار دولار في OpenAI وتستخدم واجهاتها لمنتجات جديدة؛ التوليد للمعجبين متوقّع في أوائل 2026 مع ضوابط سلامة وعمر مناسب. لصنّاع المحتوى العرب: فرصة «حملات مرخّصة» لعائلات وأطفال دون استوديو ضخم.</p>
      <p>المشكلة التي حلّتها: المحتوى المرخّص كان باهظًا وبطيئًا؛ الاتفاق يُوضّح الحدود القانونية؛ Disney+ يُوسّع الوصول؛ الضوابط تُطمئن العلامات والآباء؛ ChatGPT Images تشارك نفس الملكية الفكرية للصور الثابتة.</p>
      <p>القدرات الأساسية: 200+ شخصية؛ فيديو قصير؛ Disney+؛ استثمار وشراكة؛ ضوابط مسؤولة؛ 2026 للمعجبين.</p>
      <p>للمبدعين العرب: استوديو «محتوى مرخّص للعائلة» — من يُدير قنوات سوشيال بحملات Sora مرخّصة وقوالب قصصية بـ980–8120 دولار حملة + 245–980 دولار/شهر لإدارة الموافقات يخدم تسويقًا وقنوات تعليمية للأطفال.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Disney Sora Licensing Arabic؟</h3>
        <ul>
          <li><strong>حملة 8–15 فيديو مرخّص + storyboard عربي:</strong> 7–18 يومًا — 980–8120 دولار/عميل.</li>
          <li><strong>إدارة امتثال وتحديث سياسات المنصة شهريًا:</strong> — 245–980 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 قوالب قصص عائلية جاهزة للتخصيص:</strong> — 55–220 دولار/حزمة.</li>
          <li><strong>ورش «محتوى مرخّص بأمان — حقوق وحدود Sora»:</strong> — 42–168 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Disney</span>
        <span class="tag">Sora</span>
        <span class="tag">Licensing</span>
        <span class="tag">OpenAI</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Cursor Codex Agent Arabic: أدوات أشبه بالطرفية — وحفظ تتبّع التفكير لأداء Codex لا يتهاوى!</h2>
      <p class="article-lead">«الوكيل بدأ يكتب سكربتات Python عشوائية بدل تعديل الملف بأمان». في 4 ديسمبر 2025، نشرت <strong>Cursor</strong> تحديثًا لـ<strong>Cursor Codex Agent Arabic</strong> يتوافق مع <strong>GPT-5.1-Codex-Max</strong>: أسماء أدوات أقرب لأوامر الطرفية مثل <code>rg</code> لتحفيز استدعاء الأدوات بدل الحلول الخطرة؛ تعليمات تُفضّل التحرير الآمن؛ والأهم — الحفاظ على <strong>reasoning traces</strong> بين الاستدعاءات لأن حذفها أدى إلى انخفاض أداء يصل إلى 30% في تجارب Cursor. للمطورين العرب في الشركات الناشئة والمؤسسات: محرر واحد يستغل أحدث Codex مع تجربة عربية RTL في الواجهة وسير عمل مراجعة كود أسرع.</p>
      <p>المشكلة التي حلّتها: نماذج Codex مُدرَّبة على الطرفية تحتاج ضبط harness؛ فقدان التفكير يُربك الخطة؛ محاذاة الأدوات تُحسّن الأمان؛ الشراكة مع OpenAI تُسرّع دعم النماذج الجديدة؛ الفرق تختصر أيام ضبط يدوي.</p>
      <p>القدرات الأساسية: Codex Max؛ reasoning traces؛ أدوات shell-like؛ تعليمات أمان؛ Cursor Bench؛ تكامل Responses.</p>
      <p>للمبدعين العرب: خدمة «تمكين فرق التطوير على Cursor» — من يُسلّم دليل داخلي + قواعد مشروع + ورشة تبنّي بـ1150–9500 دولار + 288–1150 دولار/شهر لدعم التحديثات يخدم شركات تقنية ومراكز تطوير خارجية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Cursor Codex Agent Arabic؟</h3>
        <ul>
          <li><strong>إعداد Cursor Agent + قواعد مشروع + تدريب الفريق:</strong> 6–16 يومًا — 1150–9500 دولار/عميل.</li>
          <li><strong>مراجعة السجلات وتحديث القواعد مع كل نموذج جديد:</strong> — 288–1150 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 قواعد جاهزة (أمان، اختبارات، مراجعة):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «وكيل Cursor دون سكربتات خطرة»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Cursor</span>
        <span class="tag">Codex</span>
        <span class="tag">Agent</span>
        <span class="tag">IDE</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 04-12-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="04-12-2026 -- 04-PM.html">
          📰 4 ديسمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "04-12-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/04-12-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/04-12-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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