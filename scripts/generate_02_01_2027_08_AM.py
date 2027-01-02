#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 401-02-01-2027 -- 08-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 401
FILE_STEM = f"{EDITION_NUM}-02-01-2027 -- 08-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Appbox MCP Arabic · Arcee Taskling Arabic · Videoo Agentic Editor Arabic · "
    "Higgsfield MCP 3.0 Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Appbox MCP Arabic الذي يُدير السيرفر والتطبيقات والنسخ الاحتياطية "
    "عبر Claude وCursor بصلاحيات تُوافق عليها أنت، "
    "إلى Arcee Taskling Arabic الذي يُشغّل أربعة وكلاء برمجة متوازيين "
    "كلٌّ في worktree معزول ونماذج مختلفة، "
    "ومن Videoo Agentic Editor Arabic الذي يُحوّل وصفًا شفهيًا إلى مونتاج "
    "مع جدول زمني تحت سيطرتك، "
    "إلى Higgsfield MCP 3.0 Arabic الذي يُطلق أوامر إبداعية داخل Claude "
    "لأنيمي وثلاثي الأبعاد وروبلكس والصوت — "
    "أربع قصص صباحية في ٢ يناير ٢٠٢٧ لمن يريد أدوات عالمية ودخلًا يُضيء الأسبوع!"
)

HERO_SUB = (
    "صباح من يريد بيع التكامل والوكلاء لا العناوين فقط: Appbox لأصحاب الاستضافة "
    "والوكالات التقنية، Taskling لفرق التطوير، Videoo لصنّاع المحتوى، "
    "وHiggsfield للاستوديوهات الإبداعية. "
    "أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر "
    "يُحوّل الخبر إلى خطة ربح واضحة."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Appbox MCP Arabic: مساعدك يُدير الاستضافة "
            "— تثبيت تطبيقات ودومينات ونسخ احتياطية عبر MCP!"
        ),
        "lead": (
            "«أريد Jellyfin الليلة لكن لا أريد فتح لوحة التحكم». "
            "في ١ يناير ٢٠٢٧، أطلقت <strong>Appbox</strong> في ختام أسبوع الإطلاق "
            "الثاني خادم <strong>Model Context Protocol</strong> على "
            "<strong>https://mcp.appbox.co/mcp</strong> ضمن "
            "<strong>Appbox MCP Arabic</strong>: يتصل <strong>Claude</strong> و"
            "<strong>ChatGPT</strong> و<strong>Grok Build</strong> و"
            "<strong>VS Code</strong> بحسابك بعد تسجيل دخول بالمتصفح بلا تمرير "
            "مفتاح API خام للمساعد. تطلب الصلاحيات صراحةً — التثبيت والنسخ "
            "الاحتياطي والاستعادة تصنّف «مخاطر أعلى» وتبقى تحت موافقتك. "
            "يمكنك أيضًا أتمتة نفس العمليات عبر <strong>Developer API</strong> "
            "واختيار تطبيقات ومجلدات محددة للنسخ بدل النسخ الكامل. "
            "لوكالة في دبي تدير عشرات عملاء Appbox: باقة «صباح مراقبة بالمساعد» "
            "تُقلّل تذاكر «ثبّت لي WordPress»."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوق managed hosting مدعومًا بالذكاء الاصطناعي؛ "
            "يُبرر عقود صلاحيات ومراجعة؛ يقلّل أخطاء الإعداد اليدوي؛ يتطلّب "
            "حوكمة واضحة لما يُسمح للوكيل بحذفه؛ لا يُلغي مراجعة الفواتير "
            "والأمان البشري."
        ),
        "caps": (
            "القدرات الأساسية: Appbox؛ MCP؛ Claude؛ ChatGPT؛ Grok Build؛ "
            "تثبيت تطبيقات؛ دومينات؛ نسخ احتياطي؛ API؛ صلاحيات؛ يناير ٢٠٢٧."
        ),
        "creators": (
            "للمبدعين العرب: تشغيل Appbox MCP لعميل مع سياسة صلاحيات وقوالب أوامر "
            "عربية — 5–8 أيام بـ3200–12800 دولار لـ10–25 موقعًا."
        ),
        "money_title": "💡 كيف تربح من Appbox MCP Arabic؟",
        "money": [
            "<strong>إعداد MCP وصلاحيات وقوالب أوامر آمنة لكل عميل:</strong> 5–8 أيام — 3200–12800 دولار.",
            "<strong>مراقبة شهرية للأوامر والنسخ والتطبيقات:</strong> — 400–1600 دولار/عميل/شهر.",
            "<strong>ورشة «استضافة تُدار بالمحادثة بأمان» لأصحاب المواقع:</strong> — 72–288 دولار/مقعد.",
            "<strong>مكتبة أوامر عربية جاهزة لتثبيت التطبيقات الشائعة:</strong> — 48–192 دولار.",
        ],
        "tags": ["Appbox", "MCP", "Hosting", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Arcee Taskling Arabic: أربعة وكلاء برمجة في آنٍ واحد "
            "— worktrees معزولة وصندوق وارد موحّد!"
        ),
        "lead": (
            "«فرّق المهام بين النماذج بدل انتظار وكيل واحد». "
            "في ٣١ ديسمبر ٢٠٢٦، أطلقت <strong>Arcee AI</strong> معاينة "
            "<strong>Taskling</strong> ضمن <strong>Arcee Taskling Arabic</strong>: "
            "تطبيق سطح مكتب أصلي لـ<strong>Apple Silicon</strong> و<strong>Ubuntu</strong> "
            "يُشغّل عدة وكلاء برمجة بالتوازي، كل وكيل في "
            "<strong>Git worktree</strong> وفرع مستقل لتعديل نفس المستودع دون "
            "تصادم. يدعم <strong>Codex</strong> عبر اشتراك ChatGPT وGrok ونماذج "
            "مفتوحة عبر Arcee أو استضافة ذاتية، مع <strong>MCP</strong> ومهارات "
            "قابلة لإعادة الاستخدام. <strong>Inbox</strong> يجمع الأسئلة والموافقات "
            "من كل المشاريع؛ أوضاع الموافقة Manual وApprove for me وFull auto. "
            "اختبارات صحافة يناير ٢٠٢٧ أظهرت أربعة وكلاء ينهون أربع ميزات في دقائق "
            "مع دمج يدوي أو بمساعدة الوكيل. لاستوديو في الرياض: بيع «أسبوع Taskling» "
            "قبل موعد إطلاق ضيق."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع فرق المنتج؛ يفتح تدريبًا على دمج worktrees؛ "
            "يقلّل bottleneck الوكيل الواحد؛ يحتاج ضبط سياسات الموافقة؛ "
            "لا يُلغي مراجعة الدمج في الإنتاج."
        ),
        "caps": (
            "القدرات الأساسية: Arcee؛ Taskling؛ worktrees؛ وكلاء متوازية؛ Inbox؛ "
            "MCP؛ جدولة؛ ديسمبر ٢٠٢٦؛ معاينة؛ برمجة."
        ),
        "creators": (
            "للمبدعين العرب: ورشة تفعيل Taskling مع قوالب موافقة عربية "
            "— 6–10 أيام بـ4500–18000 دولار لفريق 5–15 مطوّرًا."
        ),
        "money_title": "💡 كيف تربح من Arcee Taskling Arabic؟",
        "money": [
            "<strong>تفعيل Taskling وسياسات موافقة وقوالب مهام للفريق:</strong> 6–10 أيام — 4500–18000 دولار.",
            "<strong>مرافقة شهرية لدمج الفروع وتقليل تعارضات الوكلاء:</strong> — 520–2080 دولار/عميل/شهر.",
            "<strong>دورة «وكلاء متوازية بلا فوضى في Git»:</strong> — 84–336 دولار/مقعد.",
            "<strong>قوالب عربية لمهام فرعية ومراجع مشاريع:</strong> — 55–220 دولار.",
        ],
        "tags": ["Arcee", "Taskling", "Git", "Coding Agents", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Videoo Agentic Editor Arabic: محرّر فيديو بوكيل ذكي "
            "— من البحث البصري إلى المونتاج مع موافقة كل خطوة!"
        ),
        "lead": (
            "«لديّ ساعات لقطات — وأريد مقطعًا في دقائق». "
            "في ١ يناير ٢٠٢٧، فتحت <strong>Videoo</strong> التسجيل العام "
            "للمحرّر الوكيلي على <strong>Mac</strong> و<strong>Windows</strong> "
            "ضمن <strong>Videoo Agentic Editor Arabic</strong> بعد إغلاق البيتا "
            "الخاصة. الوكيل يبحث في المقاطع بوصف بصري، يخطّط المونتاج، يقصّ، "
            "يوازن الصوت ويزامن الترجمة، بينما يبقى <strong>الجدول الزمني</strong> "
            "تحت يدك. وضع <strong>Planning</strong> يطلب موافقة عند كل خطوة؛ "
            "وضع <strong>Autonomous</strong> ينفّذ من البداية للنهاية. التفريغ "
            "والتوليد وجلسات الوكيل تستهلك <strong>رصيدًا</strong> حسب الاستخدام. "
            "لمنشئ محتوى في القاهرة يصوّر يوميًا: باقة «قالب مونتاج شورتس أسبوعي» "
            "تربط Videoo بسير عمل TikTok وReels."
        ),
        "why": (
            "لماذا يهمّك: يفتح خدمات مونتاج مدعومة بالذكاء الاصطناعي؛ "
            "يُناسب صنّاع المحتوى العرب؛ يقلّل وقت القصّ الروتيني؛ "
            "يتطلّب مراقبة الذوق البصري؛ لا يستبدل المخرج في المشاريع الكبرى."
        ),
        "caps": (
            "القدرات الأساسية: Videoo؛ محرّر وكيلي؛ مونتاج؛ ترجمة؛ صوت؛ "
            "Planning؛ Autonomous؛ رصيد؛ يناير ٢٠٢٧؛ فيديو."
        ),
        "creators": (
            "للمبدعين العرب: حزمة إعداد Videoo مع قوالب شورتس عربية "
            "— 4–7 أيام بـ2800–11200 دولار لقناة أو وكالة محتوى."
        ),
        "money_title": "💡 كيف تربح من Videoo Agentic Editor Arabic؟",
        "money": [
            "<strong>إعداد Videoo وقوالب مونتاج وخط أنابيب موافقات للعميل:</strong> 4–7 أيام — 2800–11200 دولار.",
            "<strong>اشتراك شهري لإنتاج مقاطع جاهزة من لقطات العميل:</strong> — 600–2400 دولار/عميل/شهر.",
            "<strong>ورشة «مونتاج بالوكيل دون فقدان هوية العلامة»:</strong> — 68–272 دولار/مقعد.",
            "<strong>حزمة أوامر عربية لأنماط مونتاج قصيرة:</strong> — 42–168 دولار.",
        ],
        "tags": ["Videoo", "Video", "Editing", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Higgsfield MCP 3.0 Arabic: أوامر إبداعية داخل Claude "
            "— أنيمي وثلاثي الأبعاد وروبلكس وموسيقى!"
        ),
        "lead": (
            "«أريد استوديو كامل داخل نافذة المحادثة». "
            "في ٢٧ ديسمبر ٢٠٢٦، أطلقت <strong>Higgsfield</strong> "
            "<strong>MCP 3.0</strong> ضمن <strong>Higgsfield MCP 3.0 Arabic</strong>: "
            "خادم <strong>MCP</strong> يُشغّل أدواتها الإبداعية داخل "
            "<strong>Claude</strong> بأوامر مائلة مثل <strong>/anime</strong> "
            "لتحويل السيناريو إلى أنيمي طويل، و<strong>/3d</strong> لنماذج "
            "ثلاثية الأبعاد من الصور، و<strong>/use-roblox</strong> لبناء ألعاب "
            "روبلكس، و<strong>/music</strong> و<strong>/sfx</strong> للصوت. "
            "الإعداد عبر موصل مخصّص في Claude مع تسجيل دخول حساب Higgsfield "
            "بلا مفتاح API منفصل. للاستوديوهات في عمّان وبيروت: منتج "
            "«باقة أوامر عربية + هوية بصرية» لعملاء التسويق والألعاب."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع إنتاج المحتوى المرئي؛ يفتح خدمات لصنّاع المحتوى "
            "والوكالات؛ يقلّل التنقل بين أدوات منفصلة؛ يتطلّب اشتراك Higgsfield "
            "ورقابة حقوق؛ لا يضمن جودة بثّ دون مراجعة فنية."
        ),
        "caps": (
            "القدرات الأساسية: Higgsfield؛ MCP 3.0؛ Claude؛ أنيمي؛ ثلاثي الأبعاد؛ "
            "روبلكس؛ موسيقى؛ مؤثرات؛ ديسمبر ٢٠٢٦؛ إبداع."
        ),
        "creators": (
            "للمبدعين العرب: إعداد Higgsfield MCP مع دليل أوامر عربي للفريق "
            "— 5–9 أيام بـ3500–14000 دولار لوكالة إبداع."
        ),
        "money_title": "💡 كيف تربح من Higgsfield MCP 3.0 Arabic؟",
        "money": [
            "<strong>ربط Higgsfield MCP مع Claude وقوالب أوامر للعلامة:</strong> 5–9 أيام — 3500–14000 دولار.",
            "<strong>إنتاج شهري لحزم فيديو وصور وأصوات عبر الأوامر:</strong> — 700–2800 دولار/عميل/شهر.",
            "<strong>ورشة «أوامر MCP الإبداعية من الفكرة إلى الملف»:</strong> — 78–312 دولار/مقعد.",
            "<strong>دليل عربي لحقوق الاستخدام في مخرجات Higgsfield:</strong> — 50–200 دولار.",
        ],
        "tags": ["Higgsfield", "MCP", "Creative AI", "Claude", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 2 يناير 2027 | 08 صباحًا</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">☀️ نشرة AI الصباحية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 2 يناير 2027</span>
        <span>☀️ 08 صباحًا (UTC)</span>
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
          📰 #{EDITION_NUM} — 2 يناير 2027 — 08 صباحًا (UTC)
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