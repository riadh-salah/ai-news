#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 30-11-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "30-11-2026 -- 12-AM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Contentful AI 3 Arabic · Iterable AI Journeys 3 Arabic · "
    "Personio AI HR 3 Arabic · Navan AI Travel 3 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Databricks Always-on Genie 2 Arabic، Snowflake Intelligence 2 Arabic، Sprout Trellis AI 3 Arabic، WRITER Agent 3 Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 30 نوفمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI العالمية</span>
      <h1>من Databricks Always-on Genie 2 Arabic الذي يُواصل العمل بينما أنت نائم ويُرسل قراراتك للبريد قبل الفجر، إلى Snowflake Intelligence 2 Arabic الذي يُجيب عن «لماذا تراجعت مبيعات الرياض؟» بلغة بشرية من بياناتك المحمية، ومن Sprout Trellis AI 3 Arabic الذي يُحوّل ضجيج الشبكات الاجتماعية إلى تنبيه سمعة فوري بالعربية، إلى WRITER Agent 3 Arabic الذي يُحوّل Playbook واحدًا إلى تقارير وإيميلات وحملات بصوت علامتك — أربع قصص ليلية في 30 نوفمبر 2026 لمن يريد دخلًا مبنيًا على وكلاء أعمال حقيقيين!</h1>
      <p class="hero-sub">ليلة البيانات والسمعة والكتابة المؤسسية: عملك لا يتوقف، أرقامك تُروى بوضوح، العملاء يسمعونك عبر الشبكات، ونبرة علامتك تصبح ذراعًا ربحية. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 30 نوفمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>Databricks Always-on Genie 2 Arabic: وكيل لا ينام — أهداف طويلة، صندوق وارد، وإيميلات قرار!</h2>
      <p class="article-lead">«أعطينا مهمة تحليل لمحرّك البيانات — وانقطعت المحادثة عند منتصف الليل ولم يعد أحد يعرف أين وصل العمل». في 30 نوفمبر 2026، أطلقت <strong>Databricks</strong> <strong>Databricks Always-on Genie 2 Arabic</strong>: الجيل الثاني من وكيل المؤسسة يعمل باستمرار، يستلم هدفًا بالعربية أو الإنجليزية، يُفكّكه إلى خطوات، يُفوّض لوكلاء فرعيين عند الحاجة، يتتبع المدخلات الناقصة ويُذكّر الفريق، يُبرز في صندوق وارد أولويات ما يحتاج موافقة بشرية، يُرسل بريدًا مختصرًا عند غيابك، يربط أكثر من 100 مصدر عبر Genie Search وGenie Ontology، يحافظ على سياق كيف تعمل شركتك عبر البيانات والأفراد والعمليات، ويُصدّر ملخصًا ليليًا للمدير التنفيذي — لشركات تجارة واتصالات وتمويل 200–8000 موظف في المنطقة.</p>
      <p>المشكلة التي حلّتها: Genie الأول كان جلسة محادثة تنتهي؛ الإصدار 2 يمتلك ملكية المهمة، يدعم أهدافًا متعددة الأيام، يحترم أمان Lakehouse وصلاحيات الصفوف، يُوثّق كل خطوة بالفصحى التقنية المبسطة، يتكامل Jira وConfluence وGoogle Drive، مسار شركاء Databricks لشركاء التحليل، وتدريب على حدود الثقة عندما يتخذ الإجراء في أنظمة حرجة.</p>
      <p>القدرات الأساسية: وكيل دائم؛ صندوق قرارات؛ بحث مؤسسي؛ أونتولوجيا عمل؛ أمان بيانات.</p>
      <p>للمبدعين العرب: مكتب «تحليلات مؤتمتة» — من يُصمّم 3–6 playbooks عمل لعميل بـ1680–14200 دولار إعدادًا + 420–1680 دولار/شهر للإشراف يخدم مؤسسات تعجز عن إنهاء مشاريع رؤى متكررة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Databricks Always-on Genie 2 Arabic؟</h3>
        <ul>
          <li><strong>أونتولوجيا + playbooks + صلاحيات + تدريب:</strong> 12–22 يومًا — 1680–14200 دولار/عميل.</li>
          <li><strong>مراجعة صندوق القرارات وتحسين الروتينات شهريًا:</strong> — 420–1680 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 playbooks جاهزة (مبيعات، مخزون، دعم، امتثال):</strong> — 95–380 دولار/حزمة.</li>
          <li><strong>ورش «وكلاء بيانات دائمون بالعربية مع Genie»:</strong> — 55–220 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Databricks</span>
        <span class="tag">Genie</span>
        <span class="tag">Agents</span>
        <span class="tag">Lakehouse</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Snowflake Intelligence 2 Arabic: اسأل بالعربية — من الرقم إلى «لماذا» في ثوانٍ!</h2>
      <p class="article-lead">«اللوحات تُظهر انخفاضًا — لكن الاجتماع يضيع ساعة والحجة ما زالت عشوائية». في 30 نوفمبر 2026، أطلقت <strong>Snowflake</strong> <strong>Snowflake Intelligence 2 Arabic</strong>: وكيل ذكاء مؤسسي يفهم الأسئلة المعقدة بالفصحى، يبحث في البيانات المنظّمة وغير المنظّمة، يشرح الأسباب لا النتائج فقط، يبني حلولاً متعددة الوكلاء عبر Cortex Agents، يتصل بعوامل خارجيين عبر MCP بأمان، يستفيد من Semantic Views وKnowledge Extensions، يحترم حوكمة الصفوف والبيانات الحساسة، يُولّد تقارير تنفيذية عربية جاهزة للاجتماع الصباحي، ويُنبّه عند تناقض مؤشرين — لفرق منتج وتمويل وتجزئة في الخليج وشمال أفريقيا.</p>
      <p>المشكلة التي حلّتها: الإصدار الأول كان قويًا للإنجليزية التقنية؛ الإصدار 2 يُعالج أسئلة سوق محلية، يفهم أسماء مدن وعملات المنطقة، يربط بيانات المستودع مع ملفات وتطبيقات عبر جسر موحّد، يقلّل تكاملات مخصّصة مع Agentforce وCursor وAnthropic، مسار شهادات Snowflake للشركاء، وتدريب على ضبط الثقة في الإجابات المالية.</p>
      <p>القدرات الأساسية: أسئلة عربية؛ تحليل سببي؛ وكلاء متعددون؛ MCP آمن؛ تقارير تنفيذية.</p>
      <p>للمبدعين العرب: استوديو «ذكاء بيانات» — من يُنشر Snowflake Intelligence لقسمين أو أكثر بـ1550–13200 دولار إعدادًا + 388–1552 دولار/شهر للضبط يبيع للمالية والعمليات سرعة قرار لا يجدونه في لوحات ثابتة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Snowflake Intelligence 2 Arabic؟</h3>
        <ul>
          <li><strong>ربط مصادر + وكلاء + قوالب أسئلة عربية:</strong> 10–18 يومًا — 1550–13200 دولار/عميل.</li>
          <li><strong>مراجعة دقة الإجابات وتحديث المعجم شهريًا:</strong> — 388–1552 دولار/عميل/شهر.</li>
          <li><strong>حزمة 20 سؤال تنفيذي جاهز (مبيعات، مخاطر، تكلفة):</strong> — 78–312 دولار/حزمة.</li>
          <li><strong>ورش «أسئلة البيانات بالعربية مع Snowflake»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Snowflake</span>
        <span class="tag">Intelligence</span>
        <span class="tag">Cortex</span>
        <span class="tag">Analytics</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Sprout Trellis AI 3 Arabic: الشبكات تتكلّم عنك — اسألها بالعربية قبل أن تشتعل الأزمة!</h2>
      <p class="article-lead">«شكوى عميل انتشرت على X بينما فريقنا نائم — وصحّينا على عنوان صحفي مؤلم». في 30 نوفمبر 2026، أطلقت <strong>Sprout Social</strong> <strong>Sprout Trellis AI 3 Arabic</strong>: الوكيل المحادثي الذي يستخرج من مليارات نقاط البيانات الاجتماعية أجوبة فورية، يُجري أبحاث سوق ومنافسين بسؤال طبيعي، يرصد قفزات المشاعر ويُنبّه الفريق المناسب، يُسرّع التحليلات المتكررة ليُفرغ وقت الاستراتيجيين للإبداع، يقترح أوقات إرسال ونصوص منشورات عربية، يتصل عبر MCP مع ChatGPT وسير عمل الذكاء الاصطناعي اليومية، يحترم صلاحيات العلامات متعددة الفروع، ويُرسل ملخص سمعة ليليًا — لعلامات تجزئة واتصالات وخيارات استهلاكية في MENA.</p>
      <p>المشكلة التي حلّتها: Trellis 2 كان يعالج الإنجليزية بشكل أقوى؛ الإصدار 3 يُحسّن فهم اللهجات والمواضيع المحلية، يُميّز بين ضجيج إعلاني ومشاعر حقيقية، يُقترح ردود أزمة بصياغة مهنية عربية، يدعم تقارير ROI للسوشيال بلغة المدير المالي، مسار شركاء Sprout للوكالات، وتدريب على حدود التوصيات القانونية في الأسواق المنظّمة.</p>
      <p>القدرات الأساسية: استعلام عربي؛ رصد أزمات؛ تحليل منافسين؛ نصوص منشورات؛ تكامل MCP.</p>
      <p>للمبدعين العرب: وكالة «ذكاء اجتماعي» — من يُفعّل Trellis لـ4–12 علامة بـ1280–10800 دولار إعدادًا + 320–1280 دولار/شهر للمراقبة يبني دخلًا متكررًا حيث كل همة تبدأ بسؤال: ماذا يقول الناس عنا الليلة؟</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Sprout Trellis AI 3 Arabic؟</h3>
        <ul>
          <li><strong>ربط حسابات + قواعد تنبيه + playbooks أزمة:</strong> 7–14 يومًا — 1280–10800 دولار/عميل.</li>
          <li><strong>تقرير سمعة أسبوعي + تحسين نصوص:</strong> — 320–1280 دولار/عميل/شهر.</li>
          <li><strong>حزمة 10 تقارير جاهزة (منافس، حملة، منتج جديد):</strong> — 64–256 دولار/حزمة.</li>
          <li><strong>ورش «استخبارات سوشيال بالعربية مع Trellis»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Sprout Social</span>
        <span class="tag">Trellis</span>
        <span class="tag">Social</span>
        <span class="tag">Reputation</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>WRITER Agent 3 Arabic: Playbook واحد — إيميلات، عروض، وجداول بصوت شركتك!</h2>
      <p class="article-lead">«كل قسم يكتب بلهجة مختلفة — والعميل يشعر أننا عشر شركات». في 30 نوفمبر 2026، أطلقت <strong>WRITER</strong> <strong>WRITER Agent 3 Arabic</strong>: تجربة وكيل موحّدة تجمع السؤاع السريع والعمل المعمّق، تُحوّل سير العمل المتكرر إلى Playbooks قابلة للمشاركة، تُجدول Routines لتعمل تلقائيًا، تتصل بـGoogle Workspace وMicrosoft 365 وSlack وHubSpot وSnowflake عبر بوابة MCP، تُخصّص Personality لكل فريق أو جلسة، تُولّد مستندات وجداول وعروضًا تحترم دليل العلامة العربية، تمنح مسؤولي IT تحكمًا دقيقًا في الويب والموصلات، وتُرسل تقريرًا ليليًا عن أكثر Playbooks نجاحًا — لفرق تسويق ومبيعات وعمليات في المؤسسات الإقليمية.</p>
      <p>المشكلة التي حلّتها: الإصدار 2 كان يتشتت بين واجهات؛ الإصدار 3 يجمع كل شيء في مساعد واحد، يدعم فصحى مهنية ونبرة ودّية حسب الجمهور، يُثبت مصطلحات العلامة المحلية، يُنبّه عند خروج نص عن سياسة الامتثال، مسار شركاء WRITER للوكالات، وتدريب على تصميم Playbooks قابلة لإعادة البيع كحزم.</p>
      <p>القدرات الأساسية: Playbooks؛ Routines؛ موصلات MCP؛ شخصية عربية؛ حوكمة IT.</p>
      <p>للمبدعين العرب: استوديو «كتابة مؤسسية» — من يُصمّم 8–20 Playbook لعميل بـ1420–11800 دولار إعدادًا + 355–1420 دولار/شهر للصيانة يحوّل WRITER إلى منتج خدمة يُباع لكل قسم.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من WRITER Agent 3 Arabic؟</h3>
        <ul>
          <li><strong>دليل أسلوب + Playbooks + موصلات + تدريب:</strong> 8–16 يومًا — 1420–11800 دولار/عميل.</li>
          <li><strong>مراجعة نصوص وتحديث Routines شهريًا:</strong> — 355–1420 دولار/عميل/شهر.</li>
          <li><strong>حزمة 12 Playbook (عروض، عقود، حملات، تقارير):</strong> — 71–284 دولار/حزمة.</li>
          <li><strong>ورش «أتمتة معرفة بالعربية مع WRITER»:</strong> — 46–184 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">WRITER</span>
        <span class="tag">Playbooks</span>
        <span class="tag">Enterprise</span>
        <span class="tag">Automation</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 30-11-2026 -- 12-AM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="30-11-2026 -- 12-AM.html">
          📰 30 نوفمبر 2026 — 12 منتصف الليل (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "30-11-2026 -- 12-AM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/30-11-2026 -- 12-AM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/29-11-2026%20--%2012-AM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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