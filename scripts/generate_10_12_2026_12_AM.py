#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 331-10-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 331
FILE_STEM = f"{EDITION_NUM}-10-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Google Workspace Studio Arabic · Anthropic Skills Open Standard Arabic · "
    "Microsoft Copilot Business Arabic · Perplexity Comet Browser Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Google Workspace Studio Arabic الذي يضع بناء الوكلاء في يد كل موظّف داخل Gmail "
    "وCalendar وDrive بقوة Gemini 3 دون برمجة، إلى Anthropic Skills Open Standard Arabic "
    "المعيار المفتوح الذي ينقل مهارات Claude بين المنصات مع دليل مهارات من Notion وCanva "
    "وFigma، ومن Microsoft Copilot Business Arabic بسعر 21 دولارًا للشركات الصغيرة ووكلاء "
    "جاهزة للتنفيذ، إلى Perplexity Comet Browser Arabic المتصفّح المجاني مع مساعدين في "
    "الخلفية — أربع قصص ليلية في 10 ديسمبر 2026 لمن يريد دخلًا من أتمتة المكتب والمهارات "
    "القابلة للبيع لا من متابعة العناوين فقط!"
)

HERO_SUB = (
    "منتصف ليل الفرص: Google تمنح كل فريق أدوات وكيل داخل Workspace، وAnthropic تحوّل "
    "المهارات إلى أصول محمولة، وMicrosoft تفتح Copilot للشركات الصغيرة بعروض شركاء مغرية، "
    "وPerplexity تُطلق Comet للجميع مع أتمتة خلفية. أربع أخبار عالمية مع صندوق ذهبي لكل "
    "خبر — نثر عربي جذّاب وأفكار ربح قابلة للتنفيذ قبل الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": "Google Workspace Studio Arabic: وكلاء Gmail وCalendar في دقائق — بلا كود وبلا اعتماد على مطوّر وحيد!",
        "lead": (
            "«المطوّر مشغول والمدير يريد وكيلًا يفرز البريد غدًا». في 3 ديسمبر 2025، أعلنت "
            "<strong>Google</strong> عن الإتاحة العامة لـ <strong>Google Workspace Studio Arabic</strong>: "
            "المكان المركزي لتصميم وإدارة ومشاركة وكلاء الذكاء الاصطناعي داخل Workspace. "
            "مبنيًا على استدلال <strong>Gemini 3</strong> والفهم متعدد الوسائط، يمكن لأي موظّف "
            "بناء وكيل في دقائق لأتمتة العمل اليومي — من مهام بسيطة إلى سير عمل مركّب — "
            "دون برمجة أو صياغة تقنية معقّدة. الوكلاء متكاملة عميقًا مع التطبيقات التي "
            "تستخدمها يوميًا: البريد والتقويم والملفات والدردشة، بحيث يصبح الذكاء الاصطناعي "
            "جزءًا من سير العمل لا تبويبًا منفصلًا يُنسى."
        ),
        "why": (
            "لماذا يهمّك: إزالة عائق «انتظار فريق تقنية»؛ مشاركة الوكلاء بين الأقسام؛ "
            "تسعير داخل اشتراك Workspace المعتاد؛ نموذج SaaS يفضّله أصحاب المكاتب العربية؛ "
            "فرصة لبناء مكتبة وكلاء قطاعية (عقارات، تعليم، تجارة) وبيعها كحزم جاهزة."
        ),
        "caps": (
            "القدرات الأساسية: Workspace Studio GA؛ Gemini 3؛ بناء دون كود؛ مشاركة الفريق؛ "
            "تكامل Gmail/Calendar/Drive/Chat؛ سير عمل مركّب؛ وكلاء قابلة للنسخ؛ حوكمة مؤسسية."
        ),
        "creators": (
            "للمبدعين العرب: باقة «10 وكلاء مكتب لقطاعك» — ورشة تحديد مهام + بناء + تدريب "
            "المستخدمين بـ550–4400 دولار للمؤسسة + 140–560 دولار/شهر لصيانة المطالبات "
            "يخدم عيادات وشركات خدمات ومكاتب محاماة صغيرة."
        ),
        "money_title": "💡 كيف تربح من Google Workspace Studio Arabic؟",
        "money": [
            "<strong>ورشة مهام + 10 وكلاء + تدريب الفريق:</strong> 5–14 يومًا — 550–4400 دولار/عميل.",
            "<strong>صيانة مطالبات ووكلاء شهريًا:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>حزمة 6 وكلاء جاهزة (بريد، اجتماعات، متابعة ملفات):</strong> — 48–192 دولار/حزمة.",
            "<strong>ندوة «ابنِ وكيلك في Workspace دون مطوّر»:</strong> — 42–168 دولار/مقعد.",
        ],
        "tags": ["Google", "Workspace", "Gemini", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": "Anthropic Skills Open Standard Arabic: مهارات Claude تنتقل بين الأدوات — ودليل Notion وFigma جاهز!",
        "lead": (
            "«أعدّنا نفس التدريب على ثلاث منصات ذكاء مختلفة». في ديسمبر 2025، حوّلت "
            "<strong>Anthropic</strong> قدرة <strong>Skills</strong> إلى معيار مفتوح عبر "
            "<strong>Anthropic Skills Open Standard Arabic</strong> — على غرار ما فعلته "
            "مع بروتوكول MCP: المهارة نفسها تعمل سواء على Claude أو منصات أخرى. "
            "أطلقت أيضًا دليل مهارات جاهزة من شركات مثل <strong>Notion</strong> و"
            "<strong>Canva</strong> و<strong>Figma</strong> و<strong>Atlassian</strong>. "
            "يمكن لمسؤولي النظام توفير المهارات من لوحة التحكم، ويصبح إنشاء المهارات "
            "وتعديلها أسهل للفرق التي تريد تحويل خبرة الموظفين إلى سير عمل قابل لإعادة التشغيل."
        ),
        "why": (
            "لماذا يهمّك: أصول قابلة للتصدير لا سجناء منصة؛ بيع «حزم مهارات» لقطاعات؛ "
            "تسريع onboarding للعملاء؛ تكامل مع أدوات التصميم والإدارة الشائعة؛ "
            "فرصة للمستشارين العرب في توثيق وترخيص المهارات المحلية (امتثال، عقود، تسويق)."
        ),
        "caps": (
            "القدرات الأساسية: Skills open standard؛ دليل مهارات؛ Notion/Canva/Figma؛ "
            "توفير من الإدارة؛ قابلية النقل؛ MCP-like portability؛ سير عمل متكرر؛ Claude."
        ),
        "creators": (
            "للمبدعين العرب: منتج «مهارات قطاعية معتمدة» — تحليل عمل + كتابة 8 مهارات "
            "+ اختبار + دليل استخدام بـ480–3840 دولار + 120–480 دولار/شهر لتحديث "
            "المهارات يخدم وكالات تسويق ومحاسبة وموارد بشرية."
        ),
        "money_title": "💡 كيف تربح من Anthropic Skills Open Standard Arabic؟",
        "money": [
            "<strong>تحليل عمل + 8 مهارات + اختبار + دليل:</strong> 4–12 يومًا — 480–3840 دولار/عميل.",
            "<strong>تحديث مهارات ومراجعة أداء شهريًا:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>سوق حزم مهارات (تسويق، قانون، مبيعات):</strong> — 35–140 دولار/حزمة.",
            "<strong>ورشة «حوّل خبرة فريقك إلى Skills قابلة للبيع»:</strong> — 40–160 دولار/مقعد.",
        ],
        "tags": ["Anthropic", "Claude", "Skills", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": "Microsoft Copilot Business Arabic: 21 دولارًا للموظّف — وكلاء Word وExcel للشركات الصغيرة!",
        "lead": (
            "«الذكاء الاصطناعي المؤسسي باهظ لشركتنا المكوّنة من خمسة عشر شخصًا». في 2 ديسمبر 2025، "
            "أعلنت <strong>Microsoft</strong> الإتاحة العامة لـ <strong>Microsoft Copilot Business Arabic</strong> "
            "— حل ذكاء اصطناعي كامل الميزات مخصّص للشركات الصغيرة والمتوسطة بسعر "
            "<strong>21 دولارًا أمريكيًا</strong> للمستخدم شهريًا حتى 300 مستخدم. "
            "يُجلب Copilot إلى Word وExcel وPowerPoint وOutlook وTeams مع دردشة آمنة مرتبطة "
            "ببيانات العمل. يتجاوز الدردشة إلى <strong>وكلاء</strong> متخصّصة تُنجز سير عمل "
            "كاملًا: onboarding، مخزون، خدمة عملاء. مع <strong>Copilot Studio</strong> يمكن "
            "بناء وكلاء مخصّصة دون كود، وعروض الشركاء تشمل خصومات حتى يونيو 2026."
        ),
        "why": (
            "لماذا يهمّك: سعر دخول منخفض لسوق SMB العربي الضخم؛ حزم تراخيص + نشر للشركاء؛ "
            "وكلاء قابلة لإعادة البيع؛ مسار من مساعد شخصي إلى فريق بشري + وكلاء؛ "
            "عروض ترويجية للشركاء حتى مارس 2026 تسهّل إقناع العملاء عند التجديد."
        ),
        "caps": (
            "القدرات الأساسية: Copilot Business GA؛ 21 USD/user؛ حتى 300 مستخدم؛ "
            "M365 apps؛ Copilot Studio؛ وكلاء سير عمل؛ عروض شركاء؛ حزم Business Basic/Standard/Premium."
        ),
        "creators": (
            "للمبدعين العرب: عرض «نشر Copilot Business + 3 وكلاء قطاعية» — تقييم جاهزية "
            "+ ترخيص + تدريب + وكلاء جاهزة بـ620–4960 دولار + 155–620 دولار/شهر للدعم "
            "يخدم محلات تجزئة وشركات لوجستية ومراكز تدريب."
        ),
        "money_title": "💡 كيف تربح من Microsoft Copilot Business Arabic؟",
        "money": [
            "<strong>تقييم + نشر + تدريب + 3 وكلاء قطاعية:</strong> 6–16 يومًا — 620–4960 دولار/عميل.",
            "<strong>دعم وكالات وتحسين مطالبات شهريًا:</strong> — 155–620 دولار/عميل/شهر.",
            "<strong>حزمة عرض ترويجية للشركاء (خصومة التجديد):</strong> — 55–220 دولار/قالب.",
            "<strong>دورة «من مساعد Copilot إلى وكيل يُشغّل عملك»:</strong> — 44–176 دولار/مقعد.",
        ],
        "tags": ["Microsoft", "Copilot", "SMB", "Agents", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": "Perplexity Comet Browser Arabic: متصفّح ذكاء مجاني — ومساعدون في الخلفية يعملون وأنت نائم!",
        "lead": (
            "«أريد متصفحًا يُنجز المهام لا يُجيب على سؤال واحد فقط». في منتصف ديسمبر 2025، "
            "فتحت <strong>Perplexity</strong> متصفّح <strong>Perplexity Comet Browser Arabic</strong> "
            "للجميع — بعد أن كان مقتصرًا على مشتركي خطة Max البالغة 200 دولار شهريًا — "
            "دون قائمة انتظار. يُحمَّل المتصفّح مباشرة من Perplexity (وليس من متاجر التطبيقات "
            "بعد). تُجهّز نسخة جوّال، وتتوسّع أدوات الأتمتة مثل <strong>Background Assistants</strong>: "
            "وكلاء يعملون بشكل غير متزامن على قوائم المهام بينما تركّز على العمل الأهم. "
            "لمشتركي Max: مساعد بريد ومسارات عمل أوسع — إشارة إلى سوق أتمتة شخصية سريع النمو."
        ),
        "why": (
            "لماذا يهمّك: دخول مجاني يوسّع قاعدة المستخدمين؛ أتمتة خلفية = منتج استشاري جديد؛ "
            "تدريب على «سير عمل Comet» للمحترفين العرب؛ فرصة تسويق affiliate ودورات مدفوعة؛ "
            "منافسة مباشرة لامتدادات المتصفح التقليدية."
        ),
        "caps": (
            "القدرات الأساسية: Comet مجاني؛ Background Assistants؛ Email Assistant (Max)؛ "
            "بحث مدمج؛ أتمتة مهام؛ إصدار جوّال قادم؛ تنزيل مباشر؛ وكلاء غير متزامنة."
        ),
        "creators": (
            "للمبدعين العرب: باقة «إعداد Comet لفريق مبيعات» — تثبيت + 5 سيناريوهات أتمتة "
            "+ دليل أمني بـ380–3040 دولار + 95–380 دولار/شهر لمراجعة المهام الخلفية "
            "يخدم فرق مبيعات عن بُعد ومحتوى وتسويق رقمي."
        ),
        "money_title": "💡 كيف تربح من Perplexity Comet Browser Arabic؟",
        "money": [
            "<strong>تثبيت + 5 سيناريوهات أتمتة + دليل أمني:</strong> 3–10 أيام — 380–3040 دولار/عميل.",
            "<strong>مراجعة مهام Background Assistants شهريًا:</strong> — 95–380 دولار/عميل/شهر.",
            "<strong>دورة «أتمتة يومك بمتصفّح Comet»:</strong> — 32–128 دولار/مقعد.",
            "<strong>حزمة 12 قالب مهمة (بحث، بريد، متابعة عملاء):</strong> — 38–152 دولار/حزمة.",
        ],
        "tags": ["Perplexity", "Comet", "Browser", "Automation", "Arabic"],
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
        "أحدث أخبار الذكاء الاصطناعي العالمية بالعربية — Google Workspace Studio Arabic، "
        "Anthropic Skills Open Standard Arabic، Microsoft Copilot Business Arabic، "
        "Perplexity Comet Browser Arabic، وأفكار لتحقيق الدخل من AI"
    )
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{desc}">
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 10 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI لمنتصف الليل · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 10 ديسمبر 2026</span>
        <span>🌙 12 منتصف الليل (UTC)</span>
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
          📰 #{EDITION_NUM} — 10 ديسمبر 2026 — 12 منتصف الليل (UTC)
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