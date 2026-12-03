#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 03-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "03-12-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "AWS Greenlight Arabic · Amazon Bedrock Gateway Arabic · "
    "Google Antigravity Literature Arabic · Gemini 4 Live Translate Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — AWS Greenlight Arabic، Amazon Bedrock Gateway Arabic، Google Antigravity Literature Arabic، Gemini 4 Live Translate Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 3 ديسمبر 2026 | 12 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية</span>
      <h1>من AWS Greenlight Arabic الذي يحوّل سياساتك إلى قواعد حتمية تُقيّد الوكلاء خارج النموذج، إلى Amazon Bedrock Gateway Arabic الذي يُسند الميزانيات لكل هوية ووكيل، ومن Google Antigravity Literature Arabic الذي يُستخرج الأرقام من آلاف الصفحات ويُدقّق الاستشهادات سطرًا بسطر، إلى Gemini 4 Live Translate Arabic الذي يُترجم أكثر من سبعين لغة بصوت طبيعي أسرع من جيل الأمس — أربع قصص ليلية في 3 ديسمبر 2026 لمن يريد دخلًا من الحوكمة والتكلفة والعلوم والترجمة الصوتية!</h1>
      <p class="hero-sub">منتصف الليل في عالم الوكلاء: حدود لا تُتجاوز، فواتير تُقرأ بالهوية، أدبيات علمية لا تهرب من المصدر، وترجمة حية تُرتديها في سماعاتك. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 3 ديسمبر 2026</span>
        <span>🕛 12 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>AWS Greenlight Arabic: وكيلك لا يتجاوز السياسة — حتى لو «أخطأ» في التفكير!</h2>
      <p class="article-lead">«أريد أن يُصدر الوكيل استردادًا — لكن لا يتجاوز السقف دون موافقة بشرية». في ديسمبر 2026، أعلنت <strong>AWS</strong> عن <strong>AWS Greenlight Arabic</strong> في معاينة عامة: خدمة استدلال آلية تُحوّل سياساتك وإجراءاتك إلى قواعد حتمية خارج الوكيل نفسه، تكتشف التعارضات والفجوات في الصلاحيات قبل التشغيل، وتفرض الموافقات حتى عندما يُصدر النموذج قرارًا خاطئًا — مثال خدمة العملاء: السماح بالاسترداد مع فحوصات إلزامية وسقف مالي مُعتمد. كلما نما نطاق الوكيل، تُحدَّث القواعد من سجل الأفعال وتوافق الإنسان عليها.</p>
      <p>المشكلة التي حلّتها: الاعتماد على «تعليمات النظام» وحده يترك ثغرات؛ Greenlight يُفصل بين الذكاء والسلطة؛ الاستدلال الآلي يُقلّل التفاعلات الخطيرة غير المقصودة؛ الهوية الرقمية لكل وكيل عبر AWS IAM for agents تُكمّل الطبقة نفسها بحيث تُطبَّق السياسة على الوكيل الصحيح.</p>
      <p>القدرات الأساسية: قواعد حتمية؛ كشف تعارض صلاحيات؛ فرض خارج النموذج؛ تحديث من سجل الأفعال؛ تكامل IAM للوكلاء.</p>
      <p>للمبدعين العرب: مكتب «سياسات وكلاء قابلة للتنفيذ» — من يُحوّل لوائح شركات عربية إلى حزم Greenlight مُختبرة بـ1400–11200 دولار إعدادًا + 350–1400 دولار/شهر لمراجعة القواعد يخدم قطاعًا ماليًا وتجارة إلكترونية ودعم عملاء.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS Greenlight Arabic؟</h3>
        <ul>
          <li><strong>ورشة سياسة + نمذجة قواعد + اختبار تجاوز:</strong> 8–21 يومًا — 1400–11200 دولار/عميل.</li>
          <li><strong>مراجعة سجل أفعال الوكلاء وتحديث القواعد شهريًا:</strong> — 350–1400 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 سيناريو جاهز (استرداد، خصم، إلغاء طلب):</strong> — 68–272 دولار/حزمة.</li>
          <li><strong>تدريب «حوكمة وكلاء بدون برمجة» للمديرين:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Greenlight</span>
        <span class="tag">Governance</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Amazon Bedrock Gateway Arabic: نماذج كثيرة — وفاتورة واحدة تُفصّل حسب الوكيل والهوية!</h2>
      <p class="article-lead">«عشرة فرق، عشرين نموذجًا، وفريق المالية لا يعرف من أكل الميزانية». في ديسمبر 2026، أطلقت <strong>Amazon</strong> <strong>Amazon Bedrock Gateway Arabic</strong> في معاينة محدودة مدمجة في Bedrock: بوابة تُربط AWS IAM أو موفر الهوية الحالي مثل Okta أو Microsoft Entra ID، تُحدّد صلاحيات الوصول للنماذج، وتُسند ميزانيات للمستخدمين والمجموعات، مع تحكّم دقيق يُظهر الإنفاق حسب النموذج والمزوّد ونوع الرمز والهوية — وللوكلاء المبنية على <strong>AgentCore</strong> تقدير تكلفة حسب الوكيل والجلسة. التوجيه الذكي يختار نموذجًا أرخص للمهام الروتينية ونموذجًا أقوى للتشخيص، مع وضع ظل لاختبار التوجيه على حركة الإنتاج قبل التفعيل.</p>
      <p>المشكلة التي حلّتها: الفوضى متعددة النماذج تُبطئ اعتماد الوكلاء؛ Gateway يُوحّد الهوية والميزانية؛ رؤية تكلفة الوكيل تُغلق حلقة المحاسبة؛ وضع الظل يُقلّل مخاطر تغيير التوجيه دفعة واحدة.</p>
      <p>القدرات الأساسية: IAM وSSO؛ ميزانيات؛ تفصيل تكلفة؛ AgentCore؛ توجيه ذكي.</p>
      <p>للمبدعين العرب: خدمة «مركزية نماذج المؤسسة» — من يُصمّم سياسات Gateway ولوحات عربية للمديرين بـ1250–10400 دولار إعدادًا + 310–1240 دولار/شهر لمراقبة الإنفاق يبيع انضباطًا ماليًا لفرق التقنية في الخليج وشمال أفريقيا.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Amazon Bedrock Gateway Arabic؟</h3>
        <ul>
          <li><strong>ربط SSO + سياسات نماذج + لوحة تكلفة:</strong> 9–20 يومًا — 1250–10400 دولار/عميل.</li>
          <li><strong>مراجعة ميزانيات وتنبيهات تجاوز شهريًا:</strong> — 310–1240 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب توجيه ذكي حسب نوع المهمة:</strong> — 64–256 دولار/حزمة.</li>
          <li><strong>ورش «FinOps للوكلاء على Bedrock»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Bedrock</span>
        <span class="tag">Gateway</span>
        <span class="tag">FinOps</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Google Antigravity Literature Arabic: من جداول البيانات إلى استشهادات مُدقَّقة — أسابيع تصبح ساعات!</h2>
      <p class="article-lead">«كل قياس مخفي في جملة أو شكل — والمراجع أحيانًا غير موجودة». في 1 ديسمبر 2026، عزّزت <strong>Google DeepMind</strong> <strong>Google Antigravity Literature Arabic</strong> ضمن منصة Antigravity العلمية: إضافتان في مكوّن الأدبيات العلمية — <strong>Dataset Curator</strong> لاستخراج بيانات كمية ونوعية عبر ملفات PDF وأشكال وملحقات مع ربط كل نقطة بمصدرها في الورقة، و<strong>Citation Checker</strong> لمراجعة المراجع مقابل قواعد بيانات موثوقة والتحقق من أن النص المستشهد به يدعم الادعاء في المخطوط؛ مع مهارة Paper Finder لجلب ملفات مفتوحة الوصول من مستودعات متعددة مع احترام حدود الطلب.</p>
      <p>المشكلة التي حلّتها: التلاعب بالمراجع و«الهلوسة العلمية» تُبطئ النشر؛ Curator يُختصر تجميع الجداول يدويًا؛ Checker يُعطي مراجعيين وأطباء رسالة أداة تدقيق موحّدة؛ الأثر الواضح يفتح أسواقًا للباحثين العرب في طب وبيئة وطاقة.</p>
      <p>القدرات الأساسية: استخراج بيانات؛ تتبع مصدر؛ تدقيق مراجع؛ Paper Finder؛ علم مفتوح.</p>
      <p>للمبدعين العرب: استوديو «تقارير أدبيات مؤسسية» — من يُبني قوالب Curator لمواضيع عربية ويُدرب فرق بحث على Checker بـ1180–9900 دولار إعدادًا + 295–1180 دولار/شهر لدعم المشاريع يخدم جامعات ومراكز أبحاث وشركات استشارات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Google Antigravity Literature Arabic؟</h3>
        <ul>
          <li><strong>تهيئة مجال بحث + قوالب استخراج + تدقيق مراجع:</strong> 7–19 يومًا — 1180–9900 دولار/عميل.</li>
          <li><strong>دعم دورات مراجعة أدبيات وتحديث الفهارس شهريًا:</strong> — 295–1180 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب مراجعة منهجية (SR/MA):</strong> — 72–288 دولار/حزمة.</li>
          <li><strong>ورش «من PDF إلى جدول مُوثَّق بالعربية»:</strong> — 52–208 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Antigravity</span>
        <span class="tag">Science</span>
        <span class="tag">Citations</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Gemini 4 Live Translate Arabic: ترجمة حية أسرع — وأكثر من ألفي صوت للمبدعين!</h2>
      <p class="article-lead">«المترجم الفوري يتأخر نصف ثانية — فينقطع الحوار». في 2 ديسمبر 2026، أعلنت <strong>Google</strong> عن <strong>Gemini 4 Live Translate Arabic</strong> إلى جانب Gemini 4 Live: جيل جديد يُقصّر زمن بدء الترجمة الحية إلى النصف تقريبًا عبر أكثر من سبعين لغة، مع دقة أعلى وخفض صدى تلقائي للسماعات والنظارات الذكية؛ بينما Gemini 4 Live يُسرّع أول صوت بأكثر من ثلاثة أضعاف مقارنة بالجيل 3.8، ويضيف فيديو استباقي وصوتًا مخصصًا للمطورين عبر Google AI Studio وGemini Live API، ويتدفق إلى Antigravity وتطبيق Gemini وSearch وTranslate وMeet — فرصة للعربية كلغة حية في سياحة وتجارة وقنوات تعليمية.</p>
      <p>المشكلة التي حلّتها: الترجمة الصوتية كانت «تقنية» لا «طبيعية»؛ Live Translate يُقرّب تجربة المؤتمرات والسفر؛ آلاف الأصوات الجاهزة تُسرّع بناء منتجات صوتية؛ تكامل Meet يفتح B2B للفرق العربية مع عملاء عالميين.</p>
      <p>القدرات الأساسية: 70+ لغة؛ زمن منخفض؛ 2000+ صوت؛ خفض صدى؛ Meet وTranslate.</p>
      <p>للمبدعين العرب: وكالة «ترجمة صوتية حية للعلامات» — من يُصمّم تجارب Meet وTranslate مخصصة للأسواق العربية بـ1050–9200 دولار إعدادًا + 260–1040 دولار/شهر للصيانة يخدم فعاليات ومنصات تعليم وسياحة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini 4 Live Translate Arabic؟</h3>
        <ul>
          <li><strong>تكامل Live API + اختبار جودة صوت عربي/إنجليزي:</strong> 6–17 يومًا — 1050–9200 دولار/عميل.</li>
          <li><strong>مراقبة زمن الاستجابة وضبط الأصوات شهريًا:</strong> — 260–1040 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 سيناريو حوار (مؤتمر، دعم، تسوق):</strong> — 58–232 دولار/حزمة.</li>
          <li><strong>ورش «بناء مترجم حي لتطبيقك»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini</span>
        <span class="tag">Live Translate</span>
        <span class="tag">Voice AI</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 03-12-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="03-12-2026 -- 12-AM.html">
          📰 3 ديسمبر 2026 — 12 صباحًا (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "03-12-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/03-12-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/03-12-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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