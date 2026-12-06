#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 321-06-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 321
FILE_STEM = f"{EDITION_NUM}-06-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "ChatGPT Dots Arabic · Gemini 4 Live Arabic · "
    "Gemini Tasks Arabic · Claude Managed Agents Bedrock Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HTML = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — ChatGPT Dots Arabic، Gemini 4 Live Arabic، Gemini Tasks Arabic، Claude Managed Agents Bedrock Arabic، وأفكار لتحقيق الدخل من AI">
  <title>أخبار الذكاء الاصطناعي — #321 | 6 ديسمبر 2026 | 4 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI العالمية · #321</span>
      <h1>من ChatGPT Dots Arabic الذي يجعل الوكيل الاستباقي جزءًا من اشتراك Plus حول العالم، إلى Gemini 4 Live Arabic الذي يُجيب بصوتك خلال 0.39 ثانية، ومن Gemini Tasks Arabic الذي يُشغّل خمس عشرة مهمة وكيل في الخلفية مجانًا في 190 دولة، إلى Claude Managed Agents Bedrock Arabic الذي يُنشئ وكلاء مُدارة تحت حوكمة AWS التي تعرفها شركتك — أربع قصص مسائية في 6 ديسمبر 2026 لمن يريد دخلًا من التفويض الذكي والصوت الفوري والمهام المستمرة والامتثال المؤسسي!</h1>
      <p class="hero-sub">مساء الوكلاء التي تعمل قبل أن تسأل: OpenAI تُوسّع النقاط الاستباقية، وGoogle تُسارع الصوت والمهام الخلفية، وAnthropic تُثبت Claude على Amazon Bedrock بوكلاء جاهزين للإنتاج. أربع أخبار عالمية مع صندوق ذهبي لكل خبر — عناوين تُشعل الفضول وفقرات تُبقيك ممسكًا بالخيط حتى النهاية.</p>
      <div class="hero-meta">
        <span>📅 6 ديسمبر 2026</span>
        <span>🌇 4 مساءً (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
        <span>🔢 الإصدار 321</span>
      </div>
    </header>

    <!-- المقال الأول -->
    <article class="article" id="article-1">
      <div class="article-number">الخبر الأول</div>
      <h2>ChatGPT Dots Arabic: وكيل استباقي داخل Plus عالميًا — يتعلم أسلوبك وينجز قبل أن تطلب!</h2>
      <p class="article-lead">«أريد مساعدًا يتابع الأسعار ويُذكّرني بالعقود ولا ينتظر رسالة كل ساعة». في 2 ديسمبر 2026، أعلنت <strong>OpenAI</strong> توسيع <strong>ChatGPT Dots Arabic</strong> إلى مشتركي <strong>ChatGPT Plus</strong> حول العالم، بما في ذلك المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا بعد فترة حظر جغرافي. <strong>Dots</strong> ليست محادثة عابرة: وكيل شخصي يتعلم ما يهمّك، يُكمل المهام بطريقتك، ويقترح مساعدة قبل أن تفكر في السؤال. يمكنك رؤية ما يعمل عليه عبر ChatGPT وSlack والرسائل، تسجيل الدخول بموافقتك عبر مدير كلمات المرور، وحتى إتمام شراء بموافقة يدوية عبر محفظة ChatGPT في الولايات المتحدة. للمؤسسين العرب: وفّر ساعات المتابعة اليدوية وابنِ خدمات «مدير مشاريع نقاط» للعملاء المحليين.</p>
      <p>لماذا يهمّك: الوكلاء الاستباقية تنتقل من باقة باهظة إلى اشتراك 20 دولارًا — وهذا يغيّر اقتصاد الخدمات؛ المهام التي تبدأ في Codex أو Work تُحتسب ضمن حصتك فاستثمرها بذكاء؛ التوسع الأوروبي يعني سوقًا عربيًا في أوروبا جاهزًا للأتمتة؛ خطط Enterprise تحصل على تجربة مجانية حتى 13 يناير 2027.</p>
      <p>القدرات الأساسية: تعلم تفضيلات العمل؛ مهام مستمرة في الخلفية؛ تكامل Slack وiMessage للمؤهلين؛ تسجيل دخول وموافقة شراء؛ لوحة تقدم مهام؛ توسيع جغرافي واسع.</p>
      <p>للمبدعين العرب: استوديو «ضبط نقطة لعلامتك» — من يُسلّم 12 سيناريو متابعة (مناقصات، اشتراكات، تقارير أسبوعية) + دليل موافقات + تدريب فريق بـ1020–8410 دولار إعدادًا + 255–1020 دولار/شهر للتحديث يخدم شركات استشارية وعيادات ومتاجر إلكترونية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من ChatGPT Dots Arabic؟</h3>
        <ul>
          <li><strong>حزمة إعداد نقطة + 10 مهام دورية موثقة:</strong> 6–14 يومًا — 1020–8410 دولار/عميل.</li>
          <li><strong>مراجعة حصة الاستخدام وتحسين المهام شهريًا:</strong> — 255–1020 دولار/عميل/شهر.</li>
          <li><strong>كتالوج 8 قوالب متابعة قطاعية (عقارات، تعليم، لوجستيك):</strong> — 54–216 دولار/حزمة.</li>
          <li><strong>ورش «أول وكيل استباقي لشركتك في يوم واحد»:</strong> — 40–160 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">OpenAI</span>
        <span class="tag">Dots</span>
        <span class="tag">Agents</span>
        <span class="tag">Plus</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثاني -->
    <article class="article" id="article-2">
      <div class="article-number">الخبر الثاني</div>
      <h2>Gemini 4 Live Arabic: صوت فوري بزمن 0.39 ثانية — حوار طبيعي يُشغّل منتجاتك ودعمك!</h2>
      <p class="article-lead">«العميل يُغلق الخط قبل أن يبدأ البوت بالرد». أطلقت <strong>Google</strong> في 2 ديسمبر 2026 نموذج <strong>Gemini 4 Live Arabic</strong> للصوت الفوري: يُقصّر زمن أول صوت إلى نحو <strong>0.39 ثانية</strong> مقابل أكثر من ثانية في الجيل السابق، ويرتفع أداؤه على معيار Tau Voice v2 إلى 79.6% في وضع التفكير العالي. ستجده في تطبيق Gemini بأصوات محلية جديدة، وفي <strong>Search Live</strong> بإجابات مرئية على الشاشة، وفي وضع الصوت لـ<strong>Antigravity</strong> للبرمجة hands-free، وفي نظارات Android XR الأسبوع المقبل. <strong>Gemini 4 Live Translate</strong> يُسرّع الترجمة الحية لأكثر من 70 لغة — فرصة ذهبية لمراكز الاتصال والسياحة والتعليم العربي.</p>
      <p>لماذا يهمّك: زمن الاستجابة يُحوّل الصوت من «لعبة» إلى قناة مبيعات؛ الترجمة الفورية تفتح أسواق خليجية ومغاربية بلا حاجز لغة؛ دمج البحث المرئي يُغني تجربة الدعم؛ المطورون يستطيعون بناء وكلاء صوت أقل تكلفة وأعلى جودة.</p>
      <p>القدرات الأساسية: زمن أول صوت منخفض؛ أصوات محلية؛ Search Live مرئي؛ Antigravity Voice؛ ترجمة حية؛ معايير صوت متقدمة.</p>
      <p>للمبدعين العرب: مكتب «قناة صوت ذكية» — من يُبني بوت دعم ثنائي اللغة + تكامل CRM + اختبار A/B للنبرة بـ1080–8880 دولار + 270–1080 دولار/شهر للصيانة يخدم فنادق ومستشفيات ومنصات تعليمية.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini 4 Live Arabic؟</h3>
        <ul>
          <li><strong>بوت دعم صوتي + تكامل واتساب/موقع:</strong> 8–18 يومًا — 1080–8880 دولار/عميل.</li>
          <li><strong>ضبط أصوات وقواعد ترجمة شهرية:</strong> — 270–1080 دولار/عميل/شهر.</li>
          <li><strong>حزمة 6 سيناريوهات صوت (حجز، شكوى، ترقية):</strong> — 56–224 دولار/حزمة.</li>
          <li><strong>ورش «أول مكالمة ذكية في 45 دقيقة»:</strong> — 43–172 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini 4 Live</span>
        <span class="tag">Voice</span>
        <span class="tag">Translate</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الثالث -->
    <article class="article" id="article-3">
      <div class="article-number">الخبر الثالث</div>
      <h2>Gemini Tasks Arabic: خمس عشرة مهمة وكيل مجانية — راقب الأسعار ونظّف بريدك وأنت نائم!</h2>
      <p class="article-lead">«أحتاج موظفًا يُشغّل خمسين تبويبًا لمتابعة الرحلات والنشرات». في 2 ديسمبر 2026، جعلت <strong>Google</strong> <strong>Gemini Tasks Arabic</strong> مجانية في <strong>190 دولة وإقليم</strong>: زر «Task» بجانب «Chat» في صندوق Gemini يُشغّل سير عمل وكيل في الخلفية — تنظيف نشرات، مراقبة أسعار طيران، تجميع تقارير، أو أي تكرار رقمي تُعرّفه بلغة طبيعية. يمكن تشغيل حتى <strong>15 مهمة</strong> معًا، ما يجعلها إجابة Google المجانية المباشرة على الوكلاء الاستباقية المدفوعة. للمستقلين العرب: بِع حزم مهام جاهزة للأسر والشركات الصغيرة بدل بيع «ساعات تنظيف بريد».</p>
      <p>لماذا يهمّك: الأتمتة الخلفية المجانية تُخفض تكلفة تجربة المنتج؛ 15 مهمة متوازية تكفي معظم عيادات ومكاتب عقار صغيرة؛ السوق العربي يحتاج قوالب مهام بالعامية المهنية؛ يمكنك تكديس Tasks مع Live للتنبيهات الصوتية.</p>
      <p>القدرات الأساسية: مهام خلفية؛ حتى 15 مهمة متزامنة؛ وصف بلغة طبيعية؛ تغطية 190 دولة؛ تكامل تطبيق Gemini؛ سير عمل وكيلي.</p>
      <p>للمبدعين العرب: وكالة «مهام جاهزة» — من يُسلّم 20 قالب مهمة (تجارة، محتوى، مالية شخصية) + فيديو تدريبي قصير + صيانة شهرية بـ960–7920 دولار + 240–960 دولار/شهر يخدم رواد أعمال ومؤثرين وإدارات موارد بشرية خفيفة.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Gemini Tasks Arabic؟</h3>
        <ul>
          <li><strong>مكتبة 20 مهمة + تدريب فريق + لوحة متابعة:</strong> 5–12 يومًا — 960–7920 دولار/عميل.</li>
          <li><strong>إضافة مهام موسمية وضبط تنبيهات شهريًا:</strong> — 240–960 دولار/عميل/شهر.</li>
          <li><strong>حزمة 5 مهام لقطاع واحد (مطاعم، عقار):</strong> — 48–192 دولار/حزمة.</li>
          <li><strong>ورش «أتمتة بريدك وميزانيتك في ساعة»:</strong> — 35–140 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Google</span>
        <span class="tag">Gemini Tasks</span>
        <span class="tag">Automation</span>
        <span class="tag">Agents</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <!-- المقال الرابع -->
    <article class="article" id="article-4">
      <div class="article-number">الخبر الرابع</div>
      <h2>Claude Managed Agents Bedrock Arabic: وكلاء Claude مُدارة على AWS — حوكمة مؤسسية بلا بناء من الصفر!</h2>
      <p class="article-lead">«الإدارة تريد وكيل ذكاء اصطناعي لكن قسم الأمن يقول: أين السجلات وحدود الصلاحيات؟». في 1 ديسمبر 2026، أتاحت <strong>Anthropic</strong> معاينة عامة لـ<strong>Claude Managed Agents Bedrock Arabic</strong> على <strong>Amazon Bedrock</strong>: تبني وكلاء مبنيين على Claude تحت ضوابط الحوكمة التي تستخدمها بالفعل في AWS — سياسات IAM، تدقيق، عزل حسابات، وتوسيع بما يتوافق مع معايير المؤسسة. هذا يُسرّع المشاريع الحكومية والبنوك والاتصالات في الخليج التي لا تقبل «وكيل SaaS عشوائي». بالتوازي، تُدمج منتجات مثل <strong>Claude Design</strong> داخل Claude، ويصل Claude إلى Apple Watch — لكن Bedrock Managed Agents هو الخط الأقوى للإيرادات B2B.</p>
      <p>لماذا يهمّك: الوكلاء المُدارة تُقلّل مخاطر الامتثال؛ Bedrock معروف لدى فرق السحابة العربية؛ المعاينة العامة تعني عقود إثبات مفهوم الآن؛ الدمج مع Sales وسير CRM يُسرّع عائد الاستثمار.</p>
      <p>القدرات الأساسية: وكلاء Claude على Bedrock؛ حوكمة AWS؛ معاينة عامة؛ تكامل مؤسسي؛ مهام طويلة؛ ضوابط مسؤول.</p>
      <p>للمبدعين العرب: شركة «PoC وكيل مُلتزم» — من يُسلّم نموذج أولي في قطاع منظم (مالية، صحة) + وثائق أمن + خطة توسع بـ1200–9840 دولار + 300–1200 دولار/شهر للمراقبة يخدم حاضنات تقنية وشركاء AWS.</p>

      <div class="money-box">
        <h3>💡 كيف تربح من Claude Managed Agents Bedrock Arabic؟</h3>
        <ul>
          <li><strong>PoC وكيل + تقييم أمن + خطة إنتاج:</strong> 10–22 يومًا — 1200–9840 دولار/عميل.</li>
          <li><strong>مراجعة سجلات وتحديث سياسات أدوات شهريًا:</strong> — 300–1200 دولار/عميل/شهر.</li>
          <li><strong>حزمة 8 قوالب وكيل (دعم، امتثال، تقارير):</strong> — 60–240 دولار/حزمة.</li>
          <li><strong>ورش «وكيل مؤسسي آمن على Bedrock»:</strong> — 45–180 دولار/مقعد.</li>
        </ul>
      </div>

      <div class="tags">
        <span class="tag">Anthropic</span>
        <span class="tag">Bedrock</span>
        <span class="tag">Managed Agents</span>
        <span class="tag">Enterprise</span>
        <span class="tag">Arabic</span>
      </div>
    </article>

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار 321-06-12-2026 -- 04-PM</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""

INDEX_ENTRY = f"""      <li>
        <a href="{FILE_STEM}.html">
          📰 #{EDITION_NUM} — 6 ديسمبر 2026 — 4 مساءً (UTC)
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