#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 395-31-12-2026 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 395
FILE_STEM = f"{EDITION_NUM}-31-12-2026 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "xAI Grok Business Arabic · OpenAI GPT-5.2-Codex Arabic · "
    "Google Gemini 3 Flash Arabic · Google A2UI Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من xAI Grok Business Arabic منصّة مؤسسية تربط Google Drive بصلاحيات حقيقية وتفتح Vault للبيانات الحسّاسة، "
    "إلى OpenAI GPT-5.2-Codex Arabic وكيل برمجة بسياق مضغوط وترحيلات ضخمة على Windows، "
    "ومن Google Gemini 3 Flash Arabic ذكاء حدودي سريع يتفوّق في الكود على Gemini 3 Pro، "
    "إلى Google A2UI Arabic مشروع مفتوح يجعل الوكيل يبني واجهة حجز مطعم أو نموذج طلب وهي تتحدّث معك — "
    "أربع قصص صباحية في 31 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء بداية اليوم!"
)

HERO_SUB = (
    "صباح المديرين التقنيين ووكالات الاستشارات وروّاد المنتجات: بيع Grok للفرق العربية، "
    "حزم Codex للمستودعات القديمة، استبدال سلاسل API البطيئة بـFlash، "
    "وتصميم واجهات وكلاء مخصّصة دون فريق Front-end كامل. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الخبر إلى خطة دخل واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "xAI Grok Business Arabic: ذكاء المؤسسة مع Google Drive "
            "— بياناتك لا تُدرَّب أبدًا وEnterprise Vault بمفاتيحك!"
        ),
        "lead": (
            "«الإدارة تريد ذكاءً اصطناعيًا لكن قسم المعلومات يقول: أين تذهب الملفات؟». "
            "في 30 ديسمبر 2026، أطلقت <strong>xAI</strong> "
            "<strong>xAI Grok Business Arabic</strong> و<strong>Grok Enterprise</strong> "
            "للفرق والمؤسسات: تسجيل ذاتي من بوابة <strong>xAI</strong>، "
            "<strong>30 دولارًا</strong> للمقعد شهريًا في طبقة الأعمال، "
            "حدود استخدام أعلى على أقوى النماذج، وتكامل <strong>Apps</strong> مع "
            "<strong>Google Drive</strong> يحترم صلاحيات الملفات الحالية — "
            "إن لم يُشارَك الملف معك في Drive لن تراه في Grok. كل إجابة تتضمن "
            "اقتباسات مع معاينة مقتطفات من المصدر. للمؤسسات الكبرى: "
            "<strong>SSO</strong> مخصّص، ومزامنة الدليل <strong>SCIM</strong>، "
            "و<strong>Enterprise Vault</strong> بمستوى تطبيق منفصل ومفاتيح تشفير "
            "تحت سيطرتك. لوكالات الشرق الأوسط: منتج جاهز لبيع «ذكاء آمن» للبنوك "
            "ومكاتب المحاماة دون حملة تسويق طويلة."
        ),
        "why": (
            "لماذا يهمّك: يُغلق فجوة الامتثال التي تعطّل عقود المؤسسات؛ "
            "يُسرّع اعتماد الموظفين بربط أدواتهم اليومية؛ Vault يفتح سوق "
            "القطاعات المنظّمة؛ يتطلّب إعداد سياسات داخلية؛ ليس بديلاً عن "
            "مراجعة قانونية للعقود الحسّاسة."
        ),
        "caps": (
            "القدرات الأساسية: Grok Business؛ Grok Enterprise؛ Vault؛ "
            "Google Drive؛ Collections API؛ SSO؛ SCIM؛ xAI Console؛ "
            "30 ديسمبر 2026؛ مؤسسات."
        ),
        "creators": (
            "للمبدعين العرب: باكيج «إعداد Grok Business لشركة 50 مقعدًا» — "
            "4–7 أيام بـ2800–12000 دولار."
        ),
        "money_title": "💡 كيف تربح من xAI Grok Business Arabic؟",
        "money": [
            "<strong>تركيب وتدريب Grok Business مع ربط Drive وسياسات استخدام:</strong> 4–7 أيام — 2800–12000 دولار/مشروع.",
            "<strong>اشتراك شهري: مراقبة الاستخدام وتحديث المهارات الداخلية:</strong> — 400–1600 دولار/شهر.",
            "<strong>قوالب Projects للغرف البيانات القانونية والمالية بالعربية:</strong> — 55–220 دولار.",
            "<strong>ورشة «ذكاء مؤسسي بلا تسريب بيانات» للمديرين:</strong> — 60–240 دولار/مقعد.",
        ],
        "tags": ["xAI", "Grok", "Enterprise", "Google Drive", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "OpenAI GPT-5.2-Codex Arabic: وكيل برمجة من الجيل التالي "
            "— ترحيلات ضخمة وسياق مضغوط وأمن سيبراني أقوى!"
        ),
        "lead": (
            "«الوكيل نجح في أول ملف ثم نسي الهدف في الملف العاشر». "
            "في 29 ديسمبر 2026، أطلقت <strong>OpenAI</strong> "
            "<strong>OpenAI GPT-5.2-Codex Arabic</strong> — إصدار "
            "<strong>GPT-5.2</strong> مُحسَّن لوكيل <strong>Codex</strong>: "
            "ضغط سياق أطول لمهام متعددة الساعات، أداء أقوى في "
            "<strong>إعادة الهيكلة والترحيلات الكبيرة</strong>، تحسينات على "
            "<strong>Windows</strong>، وقدرات أمن سيبراني أعلى. متاح عبر "
            "جميع واجهات Codex لمشتركي <strong>ChatGPT</strong> المدفوعين؛ "
            "الـ<strong>API</strong> قادم بعد تحسينات أمان إضافية. "
            "برنامج مدعوون فقط يمنح فرق الحماية نماذج أوسع صلاحية. "
            "لشركات البرمجيات العربية: وكيل واحد يُكمل مشروع ترحيل قاعدة بيانات "
            "أو إطار قديم دون إعادة شرح السياق كل ساعة."
        ),
        "why": (
            "لماذا يهمّك: يُقلّل تكلفة ساعات المطورين على المهام الروتينية "
            "الضخمة؛ يخدم فرق .NET وWindows بقدر Linux؛ يفتح خدمات ترحيل "
            "مدفوعة؛ يتطلّب مراجعة بشرية قبل الدمج للإنتاج؛ لا يُلغي "
            "اختبارات التكامل."
        ),
        "caps": (
            "القدرات الأساسية: GPT-5.2-Codex؛ Codex؛ ضغط سياق؛ ترحيلات؛ "
            "Windows؛ أمن سيبراني؛ ChatGPT؛ 29 ديسمبر 2026؛ وكلاء برمجة."
        ),
        "creators": (
            "للمبدعين العرب: عرض «ترحيل وحدات Legacy بـCodex 5.2 مع ضمان مراجعة» — "
            "أسبوعان بـ6000–24000 دولار."
        ),
        "money_title": "💡 كيف تربح من OpenAI GPT-5.2-Codex Arabic؟",
        "money": [
            "<strong>حزمة ترحيل كود Legacy (Java/PHP/.NET) بمراجعة جودة:</strong> 10–14 يومًا — 6000–24000 دولار.",
            "<strong>اشتراك شهري: سير عمل Codex + بوابة مراجعة للفريق:</strong> — 500–2000 دولار/شهر.",
            "<strong>دورة «وكيل برمجة بلا فوضى دمج» للفرق التقنية:</strong> — 75–300 دولار/مقعد.",
            "<strong>قائمة فحص أمان قبل تفعيل نماذج Codex الواسعة:</strong> — 80–320 دولار.",
        ],
        "tags": ["OpenAI", "Codex", "GPT-5.2", "Migration", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Google Gemini 3 Flash Arabic: ذكاء حدودي خفيف الوزن "
            "— أسهل في السعر ويتفوّق في البرمجة على Gemini 3 Pro!"
        ),
        "lead": (
            "«المنتج يريد إجابات ذكية لكن المحفظة تقول: Pro مكلف في كل نقر». "
            "في 28 ديسمبر 2026، أعلنت <strong>Google</strong> عن "
            "<strong>Google Gemini 3 Flash Arabic</strong>: أحدث نموذج حدودي "
            "مُصمَّم للسرعة بتكلفة رموز أقل، مثالي للتطوير التكراري ومسارات "
            "العمل عالية التكرار. يتفوّق على كل نماذج <strong>Gemini 2.5</strong> "
            "وعلى <strong>Gemini 3 Pro</strong> في قدرات البرمجة وفق "
            "<strong>SWE-bench Verified</strong>. قوي في الاستدلال، واستخدام "
            "الأدوات، والوسائط المتعددة — تحليل فيديو معقّد، واستخراج بيانات، "
            "وأسئلة بصرية، ومساعدات داخل الألعاب وتجارب A/B. للشركات الناشئة "
            "العربية: طبقة ذكاء «سريعة وكافية» قبل القفز إلى Pro في المهام "
            "الحرجة فقط."
        ),
        "why": (
            "لماذا يهمّك: يخفّض فاتورة API للمنتجات ذات الاستخدام الكثيف؛ "
            "يُسرّع حلقات التجربة؛ مناسب للدعم الآلي والمسح البصري؛ "
            "يحتاج اختبار جودة على العربية في مجالك؛ ليس بديل Pro لكل المهام "
            "القانونية أو الطبية."
        ),
        "caps": (
            "القدرات الأساسية: Gemini 3 Flash؛ SWE-bench؛ استدلال سريع؛ "
            "فيديو؛ أدوات؛ Google AI؛ 28 ديسمبر 2026؛ تكلفة رموز."
        ),
        "creators": (
            "للمبدعين العرب: بناء «طبقة Flash» لتطبيق SaaS عربي مع مقاييس تكلفة — "
            "5–8 أيام بـ2200–8800 دولار."
        ),
        "money_title": "💡 كيف تربح من Google Gemini 3 Flash Arabic؟",
        "money": [
            "<strong>استبدال سلسلة نماذج ببنية Flash + Pro ذكية حسب المهمة:</strong> 5–8 أيام — 2200–8800 دولار.",
            "<strong>اشتراك شهري: مراقبة التكلفة والجودة وتقارير الاستخدام:</strong> — 350–1400 دولار/شهر.",
            "<strong>قوالب مطالبات عربية لتحليل فيديو تسويقي واستخراج بيانات:</strong> — 40–160 دولار.",
            "<strong>ورشة «API رخيص دون إجابات سطحية» لفرق المنتج:</strong> — 50–200 دولار/مقعد.",
        ],
        "tags": ["Google", "Gemini", "Flash", "Coding", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Google A2UI Arabic: واجهات يبنيها الوكيل لحظيًا "
            "— من حوار حجز مطعم إلى نموذج حقول دون برمجة واجهة يدوية!"
        ),
        "lead": (
            "«المستخدم تعب من عشر رسائل لتحديد التاريخ وعدد الأشخاص». "
            "في 27 ديسمبر 2026، أعلنت <strong>Google</strong> عن مشروع "
            "<strong>Google A2UI Arabic</strong> — أداة <strong>مفتوحة المصدر</strong> "
            "تجعل النماذج اللغوية تُركّب واجهات من كتالوج عناصر "
            "<strong>widgets</strong> حسب سياق المحادثة: وكيل حجز مطاعم يولّد "
            "حقول عدد الضيوف والتاريخ والقيود الغذائية؛ وكيل موارد بشرية يولّد "
            "نموذج طلب إجازة. الهدف: تقليل ذهاب وإياب النص ورفع التحويل في "
            "التطبيقات التفاعلية. لفرق المنتج العربية: جسر بين «دردشة ذكية» "
            "و«تطبيق حقيقي» دون إعادة بناء الواجهة لكل سيناريو."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع نماذج أولية للوكلاء التجارية؛ يقلّل تكلفة "
            "تصميم واجهات متغيرة؛ مفتوح المصدر يسهل التخصيص؛ يتطلّب هندسة "
            "منتج لاختيار العناصر المناسبة؛ لا يُلغي الحاجة لتصميم تجربة مستخدم "
            "للواجهة الرئيسية للعلامة."
        ),
        "caps": (
            "القدرات الأساسية: A2UI؛ وكلاء؛ واجهات ديناميكية؛ widgets؛ "
            "مفتوح المصدر؛ Google؛ 27 ديسمبر 2026؛ Agentic UI."
        ),
        "creators": (
            "للمبدعين العرب: نموذج أولي «وكيل حجز + A2UI» لقطاع الضيافة — "
            "6–10 أيام بـ3200–12800 دولار."
        ),
        "money_title": "💡 كيف تربح من Google A2UI Arabic؟",
        "money": [
            "<strong>نموذج أولي وكيل مع واجهات A2UI لقطاع واحد (ضيافة/عقارات/تعليم):</strong> 6–10 أيام — 3200–12800 دولار.",
            "<strong>اشتراك شهري: صيانة كتالوج عناصر ومطابقة مع هوية العميل:</strong> — 380–1520 دولار/شهر.",
            "<strong>مكتبة عناصر عربية (اتجاه RTL وحقول محلية):</strong> — 90–360 دولار.",
            "<strong>ورشة «من الشات إلى واجهة في يوم واحد» للمصممين والمطورين:</strong> — 65–260 دولار/مقعد.",
        ],
        "tags": ["Google", "A2UI", "Agents", "Open Source", "Arabic"],
    },
]


def article_html(a, idx):
    items = "\n".join(f"          <li>{m}</li>" for m in a["money"])
    tags = "\n".join(f'        <span class="tag">{t}</span>' for t in a["tags"])
    return f"""
    <article class="article" id="article-{idx}">
      <div class="article-number">{a["num"]}</div>
      <h2>{a["h2"]}</h2>
      <p class="article-lead">{a["lead"]}</p>
      <p>{a["why"]}</p>
      <p>{a["caps"]}</p>
      <p>{a["creators"]}</p>

      <div class="money-box">
        <h3>{a["money_title"]}</h3>
        <ul>
{items}
        </ul>
      </div>

      <div class="tags">
{tags}
      </div>
    </article>"""


def build_html():
    body = "".join(article_html(a, i) for i, a in enumerate(ARTICLES, 1))
    desc = (
        f"أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — {TOPICS_PLAIN}، "
        "وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 31 ديسمبر 2026 | 8 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 31 ديسمبر 2026</span>
        <span>☀️ 8 صباحًا (UTC)</span>
        <span>📰 4 أخبار عالمية</span>
        <span>🔢 الإصدار {EDITION_NUM}</span>
      </div>
    </header>
{body}

    <footer class="site-footer">
      <p>نشرة أخبار الذكاء الاصطناعي العالمية — إصدار {FILE_STEM}</p>
      <p style="margin-top: 0.5rem;"><a href="index.html">← جميع الإصدارات</a></p>
    </footer>

  </div>

</body>
</html>
"""


HTML = build_html()

INDEX_ENTRY = f"""      <li>
        <a href="{FILE_STEM}.html">
          📰 #{EDITION_NUM} — 31 ديسمبر 2026 — 8 صباحًا (UTC)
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
    if len(data) > 1 and data[1:2] == b"\x00":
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