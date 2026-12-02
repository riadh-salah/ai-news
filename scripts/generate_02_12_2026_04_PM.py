#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 02-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "news" / "02-12-2026 -- 04-PM.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "OpenAI ChatGPT Dots Arabic · Amazon Ergo 1.0 Arabic · "
    "Ai2 DR Tulu 2 Arabic · AWS Assurance Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — OpenAI ChatGPT Dots Arabic، Amazon Ergo 1.0 Arabic، Ai2 DR Tulu 2 Arabic، AWS Assurance Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — 2 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية</span>
      <h1>من OpenAI ChatGPT Dots Arabic الذي يُصبح مساعدًا استباقيًا على خطط Plus في أوروبا والعالم مع محفظة شراء آمنة، إلى Amazon Ergo 1.0 Arabic الذي يُحرّر أوزانًا مفتوحة للاستدلال الوكيلي على Bedrock، ومن Ai2 DR Tulu 2 Arabic الذي يُجري بحثًا عميقًا مفتوحًا بأربعة مليارات معامل، إلى AWS Assurance Arabic الذي يُطابق أدلة الامتثال مع أكثر من أربعة آلاف ضابط ويُمسح وكلاء AgentCore — أربع قصص مسائية في 2 ديسمبر 2026 لمن يريد دخلًا من المساعدين الشخصيين والنماذج المفتوحة والبحث الآلي والحوكمة!</h1>
      <p class="hero-sub">مساء الاستباقية والشفافية والامتثال: مساعد يُنجز قبل أن تسأل، نموذج مفتوح للعمل الحقيقي، وكيل بحث يقرأ المصادر ويُجمّع الإجابات، ومنصة تُثبت أن الوكلاء يمرّون بضوابطك. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عنوان يشدّك وجسم يرافقك حتى آخر فقرة.</p>
      <div class="hero-meta">
        <span>📅 2 ديسمبر 2026</span>
        <span>🌇 04 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>OpenAI ChatGPT Dots Arabic: مساعدك يعمل قبل أن تفتح التطبيق — وPlus في أوروبا أخيرًا!</h2>
      <p class="article-lead">«أريد مساعدًا لا ينتظر سؤالي — يلاحظ التغيّر في بريدي ويتابع الطلب». في 2 ديسمبر 2026، أعلنت <strong>OpenAI</strong> توسيع <strong>OpenAI ChatGPT Dots Arabic</strong> عالميًا لخطط ChatGPT Plus وما فوق، بما في ذلك المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا: Dots مساعدين شخصيين استباقيين يتعلّمون أسلوب عملك، يُتابعون مهامًا مستمرة، ويتصلون بأكثر من عشرة آلاف إضافة وتكامل تشمل Slack وGmail وGoogle Drive وFigma وAtlassian، مع حاسوب سحابي افتراضي لتنفيذ المهام، وتسجيل دخول أكثر سلاسة عبر 1Password أو مدير كلمات المرور في ChatGPT، و<strong>ChatGPT Wallet</strong> لإتمام الشراء بعد موافقتك مع إخفاء بيانات البطاقة عن المساعد والتاجر — شراكة مع American Express وChase وMastercard وVisa، إضافة إلى لوحة لمتابعة ما يُنجَز في الخلفية وربط بريد وتقويم وملفات من Google أو Microsoft أو iCloud.</p>
      <p>المشكلة التي حلّتها: المساعدون السابقون ينتظرون الأوامر؛ Dots يُوازن بين المبادرة والموافقة؛ الوصول الأوسع يُتيح للعرب في أوروبا وبريطانيا نفس القدرات التي كانوا يفتقدونها؛ المحفظة تُقارب تجربة «وكيل تسوّق» دون التخلي عن التحكم.</p>
      <p>القدرات الأساسية: استباقية؛ أكثر من 10 آلاف تكامل؛ حاسوب سحابي؛ محفظة آمنة؛ توسع أوروبي.</p>
      <p>للمبدعين العرب: وكالة «تهيئة Dots» — من يُربط البريد والتقويم ويُصمّم مهام استباقية بالعربية بـ950–8800 دولار إعدادًا + 240–960 دولار/شهر للمتابعة يخدم مديرين ومستقلين في الشتات الأوروبي.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من OpenAI ChatGPT Dots Arabic؟</h3>
        <ul>
          <li><strong>تدقيق تكاملات + مهام استباقية + سياسة موافقات:</strong> 5–14 يومًا — 950–8800 دولار/عميل.</li>
          <li><strong>مراجعة المهام الجارية وتحديث التعليمات شهريًا:</strong> — 240–960 دولار/عميل/شهر.</li>
          <li><strong>حزمة 15 سيناريو جاهز (بريد، جدولة، متابعة):</strong> — 62–248 دولار/حزمة.</li>
          <li><strong>ورش «مساعد استباقي بالعربية»:</strong> — 44–176 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">OpenAI</span>
        <span class="tag">ChatGPT</span>
        <span class="tag">Dots</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Amazon Ergo 1.0 Arabic: أوزان مفتوحة — واستدلال وكيلي يُنافس نماذج السحابة!</h2>
      <p class="article-lead">«نريد نموذجًا نُشغّله محليًا — لكنه يفكّر كوكيل لا كدردشة». في 1 ديسمبر 2026، أطلقت <strong>Amazon</strong> <strong>Amazon Ergo 1.0 Arabic</strong> كنموذج أوزان مفتوحة بالكامل تحت رخصة Amazon Ergo Open-Weights: خليط خبراء بـ1.1 تريليون معامل و55 مليارًا نشطًا ونافذة سياق مليون رمز مُصمّم للاستدلال الوكيلي والعمل الحقيقي، يعمل مع Claude Code وCodex وOpenCode وKiro، ومتاح على Amazon Bedrock بـ1 دولار لكل مليون رمز إدخال و3 دولارات لكل مليون رمز إخراج، ومُدرج في حزمة AgentCore في اليوم نفسه — أداء يتقارب مع Kimi K3.1 Pro على معيار DeepSWE بحسب أرقام Amazon.</p>
      <p>المشكلة التي حلّتها: النماذج المغلقة تُقيّد التخصيص؛ Ergo يُتيح ضبطًا وفحصًا داخليًا؛ التكامل مع AgentCore يُسرّع نشر وكلاء الإنتاج؛ OpenRouter وVercel AI Gateway يوسّعان الوصول للمطورين العرب.</p>
      <p>القدرات الأساسية: أوزان مفتوحة؛ 1M سياق؛ استدلال وكيلي؛ Bedrock؛ AgentCore.</p>
      <p>للمبدعين العرب: مختبر «Ergo محلي + سحابي» — من يُضبط Ergo لفرق برمجة عربية ويُختبر على DeepSWE بـ1300–10900 دولار إعدادًا + 325–1300 دولار/شهر للضبط يبيع استقلالية عن مزوّد واحد.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Amazon Ergo 1.0 Arabic؟</h3>
        <ul>
          <li><strong>نشر Ergo محلي أو على Bedrock + اختبارات وكيل:</strong> 8–22 يومًا — 1300–10900 دولار/عميل.</li>
          <li><strong>مراقبة التكلفة وضبط السياسات شهريًا:</strong> — 325–1300 دولار/عميل/شهر.</li>
          <li><strong>حزمة قوالب مهام SWE بالعربية:</strong> — 70–280 دولار/حزمة.</li>
          <li><strong>ورش «من الأوزان المفتوحة إلى وكيل إنتاج»:</strong> — 50–200 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Amazon</span>
        <span class="tag">Ergo</span>
        <span class="tag">Open Weights</span>
        <span class="tag">Bedrock</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Ai2 DR Tulu 2 Arabic: بحث عميق مفتوح — يقرأ المصادر ويُجمّع الإجابة خطوة بخطوة!</h2>
      <p class="article-lead">«البحث على الإنترنت يكلف API كل مرة — ونريد وكيل بحث نملكه». في ديسمبر 2026، أطلق معهد <strong>Ai2</strong> <strong>Ai2 DR Tulu 2 Arabic</strong>: وكيل بحث عميق مفتوح بأربعة مليارات معامل يبحث في المصادر ويقرأ المستندات ويُجمّع إجابات موثّقة، مع إطار DR-Anything الذي يُدرّب الوكلاء في بيئات بحث مُحاكاة لتقليل تكلفة الاستعلام الحيّ، ونتائج تتفوّق في تسعة من عشرة معايير مفتوحة على نماذج أكبر بعشرة أضعاف بحسب تقارير Ai2 — مع إتاحة النموذج والبنية التحتية البحثية للمجتمع.</p>
      <p>المشكلة التي حلّتها: البحث العميق كان حكرًا على نماذج ضخمة مدفوعة؛ Tulu 2 يُقرّب البحث العميق للفرق العربية في إعلام وقانون وتعليم؛ التدريب المُحاكى يُخفّض الفواتير؛ الشفافية تُسهّل التدقيق على الاستشهادات.</p>
      <p>القدرات الأساسية: بحث عميق؛ 4B معامل؛ DR-Anything؛ مفتوح المصدر؛ استشهادات.</p>
      <p>للمبدعين العرب: خدمة «مكتب بحث آلي» — من يُخصّص DR Tulu 2 لمصادر عربية ويُبني قوالب تقارير بـ1150–9800 دولار إعدادًا + 290–1160 دولار/شهر للصيانة يخدم صحفيين وباحثين ومراكز دراسات.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Ai2 DR Tulu 2 Arabic؟</h3>
        <ul>
          <li><strong>تهيئة مصادر + قوالب تقرير + اختبار استشهادات:</strong> 7–18 يومًا — 1150–9800 دولار/عميل.</li>
          <li><strong>مراجعة جودة الإجابات وتحديث الفهارس شهريًا:</strong> — 290–1160 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 قوالب تقرير (إعلام، قانون، أعمال):</strong> — 66–264 دولار/حزمة.</li>
          <li><strong>ورش «بحث عميق مفتوح بالعربية»:</strong> — 48–192 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Ai2</span>
        <span class="tag">Tulu</span>
        <span class="tag">Deep Research</span>
        <span class="tag">Open Source</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>AWS Assurance Arabic: الامتثال يُمسح وكلاءك — وأكثر من أربعة آلاف ضابط في مكان واحد!</h2>
      <p class="article-lead">«المدقّق يريد دليلًا — والوكلاء الجدد يتكاثرون أسرع من الجداول». في 1 ديسمبر 2026، أصبحت <strong>AWS</strong> <strong>AWS Assurance Arabic</strong> متاحة عامة: منصة تُطابق الأدلة مع أكثر من خمس عشرة إطارًا امتثاليًا عبر أكثر من أربعة آلاف ضابط، وتُمسح أكثر من ستمائة مورد بما فيها وكلاء Amazon Bedrock AgentCore، مع خادم MCP للدمج في سير عمل الوكلاء، في خمس مناطق AWS — لتقريب «هل نحن جاهزون للتدقيق؟» من مسح تلقائي لا من جمع لقطات يدوية.</p>
      <p>المشكلة التي حلّتها: الامتثال يتخلف عن سرعة نشر الوكلاء؛ Assurance يُوحّد الأدلة والضوابط؛ مسح AgentCore يُغلق فجوة الحوكمة في الذكاء الاصطناعي؛ MCP يُتيح لمساعدين داخليين سؤال «ما حالة SOC2 على هذا الوكيل؟».</p>
      <p>القدرات الأساسية: 4000+ ضابط؛ 15+ إطارًا؛ مسح AgentCore؛ MCP؛ GA.</p>
      <p>للمبدعين العرب: استشارة «جاهزية امتثال الوكلاء» — من يُربط Assurance بحزمة الوكلاء ويُعدّ تقارير تنفيذية عربية بـ1600–13400 دولار إعدادًا + 400–1600 دولار/شهر للمتابعة يخدم بنوك وشركات تقنية وقطاعات منظّمة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من AWS Assurance Arabic؟</h3>
        <ul>
          <li><strong>ربط Assurance + خريطة وكلاء + تقرير امتثال:</strong> 10–24 يومًا — 1600–13400 دولار/عميل.</li>
          <li><strong>مسح دوري وإغلاق فجوات شهريًا:</strong> — 400–1600 دولار/عميل/شهر.</li>
          <li><strong>حزمة لوحة امتثال للمديرين بالعربية:</strong> — 78–312 دولار/حزمة.</li>
          <li><strong>ورش «حوكمة الوكلاء على AWS»:</strong> — 55–220 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">AWS</span>
        <span class="tag">Assurance</span>
        <span class="tag">Compliance</span>
        <span class="tag">AgentCore</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 02-12-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="02-12-2026 -- 04-PM.html">
          📰 2 ديسمبر 2026 — 04 مساءً (UTC)
          <br>
          <small style="color: var(--text-muted); font-weight: 400;">{TOPICS}</small>
        </a>
      </li>
"""


def update_index():
    content = INDEX.read_text(encoding="utf-8")
    marker = '    <ul class="edition-list">\n'
    if "02-12-2026 -- 04-PM.html" not in content:
        content = content.replace(marker, marker + INDEX_ENTRY)
        with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print(f"Updated: {INDEX}")
    else:
        print(f"Index already contains entry: {INDEX}")


def update_readme():
    new = "news/02-12-2026 -- 04-PM.html"
    content = README.read_text(encoding="utf-8")
    new_line = (
        f"- [`{new}`](news/02-12-2026%20--%2004-PM.html) — أحدث إصدار ({TOPICS_PLAIN}) "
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