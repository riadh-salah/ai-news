#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 355-18-12-2026 -- 12-AM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 355
FILE_STEM = f"{EDITION_NUM}-18-12-2026 -- 12-AM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Claude Code MCP Events Arabic · GitHub Copilot CLI Agent Plugins Arabic · "
    "OpenAI Skydive Arabic · Lumo Code Proton Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Claude Code MCP Events Arabic الذي يُوقِظ المحرر حين يُنبِّه خادم MCP "
    "عن حدث حقيقي دون أن تسأل، إلى GitHub Copilot CLI 1.0.128 مع Agent Plugins "
    "Arabic وملفات MCP ومهارات محمولة وصوت مرفق مع GPT-6.3 Astra، ومن OpenAI "
    "Skydive Arabic الذي يُحوّل كلامك إلى نقرات على سطح المكتب أسرع من عشر مرات "
    "مقارنةً باستخدام الحاسوب السابق في ChatGPT، إلى Lumo Code Proton Arabic "
    "وكيل طرفية مفتوح المصدر يُوقِّع جلساتك ويتحقق منها ويخدم نماذج Swiss وEU — "
    "أربع قصص ليلية في 18 ديسمبر 2026 لمن يريد أدوات عالمية ودخلًا يُضيء منتصف "
    "الليل!"
)

HERO_SUB = (
    "ليلة مطوري الوكلاء وروّاد الأعمال: اليوم الذكاء لا ينتظر سؤالك — يشترك "
    "بالأحداث، يحمل إضافاته في حقيبة واحدة، يقود macOS بصوتك، ويثبت جلسة "
    "البرمجة بتوقيع يمكن تدقيقه. أربع أخبار عالمية بأسلوب عربي جذّاب، مع صندوق "
    "ذهبي لكل خبر يُحوّل الإعلان التقني إلى عرض خدمة قبل الفجر."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Claude Code MCP Events Arabic: اشتراك اختياري بأحداث خوادم MCP — "
            "الوكيل يتحرك عندما يتحرك نظامك!"
        ),
        "lead": (
            "«انتظرت حتى أسأل: هل اكتمل البناء؟ — بينما Jenkins كان يصرخ منذ "
            "دقيقتين». في 16 ديسمبر 2026، أطلقت <strong>Anthropic</strong> "
            "<strong>Claude Code v2.1.349</strong> مع <strong>Claude Code MCP Events "
            "Arabic</strong>: اشتراكًا اختياريًا (beta) في <strong>أحداث خوادم "
            "MCP</strong> لمشتركي Pro وMax وUltra، بحيث لا يبقى المحرر أصمّ عن "
            "تغيّرات الأنظمة المربوطة. إلى جانب ذلك: إضافة <strong>Claude Platform</strong> "
            "كملحق مدمج يبحث في وثائق Claude API أثناء البرمجة، وتنبيه تسجيل دخول "
            "عندما يطلب خادم MCP أو موصل claude.ai مصادقة أثناء استدعاء أداة، "
            "وإصلاح فقدان كل أدوات خادم MCP إذا كانت أداة واحدة malformed على "
            "Bedrock وVertex. المعيار يكمّل موجة StackOne وMCP Events — لكن هنا "
            "داخل جلسة Claude Code التي يعرفها ملايين المطورين."
        ),
        "why": (
            "لماذا يهمّك: يقلّل الاستطلاع والضغط على الميزانية؛ يجعل on-call "
            "أذكى في المحرر؛ مناسب لفرق عربية تربط CI وJira وPagerDuty عبر MCP؛ "
            "فرصة تدريب «من أداة إلى حدث»؛ يفتح عقود تفعيل ومراقبة للاشتراكات."
        ),
        "caps": (
            "القدرات الأساسية: MCP events subscribe (opt-in beta)؛ Claude Platform "
            "plugin؛ prompt مصادقة عند tool call؛ إصلاحات بروتوكول MCP؛ Pro/Max/Ultra؛ "
            "16 ديسمبر 2026؛ توثيق code.claude.com/docs/en/mcp؛ تغذية راجعة على GitHub."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «Claude Code + أحداث CI» — اشتراك على فشل "
            "pipeline، قراءة سجل، ومسودة إصلاح — خلال 7–11 يومًا بـ560–4480 دولار "
            "لشركة SaaS أو تقنية مالية خليجية."
        ),
        "money_title": "💡 كيف تربح من Claude Code MCP Events Arabic؟",
        "money": [
            "<strong>تفعيل MCP events + سيناريو on-call في Claude Code:</strong> 7–11 يومًا — 560–4480 دولار/عميل.",
            "<strong>مراجعة شهرية: اشتراكات، أسرار OAuth، وسياسات beta:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>ورشة «لا تسأل الوكيل — دع الحدث يدعوه» لمطوري المنطقة:</strong> — 38–152 دولار/مقعد.",
            "<strong>قائمة تحقق عربية لخوادم MCP آمنة مع الأحداث:</strong> — 48–192 دولار.",
        ],
        "tags": ["Claude Code", "MCP Events", "Anthropic", "DevTools", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "GitHub Copilot CLI Agent Plugins Arabic: خطافات ومهارات وملفات MCP "
            "محمولة — وصوتك يصبح موجهًا مع GPT-6.3 Astra!"
        ),
        "lead": (
            "«كل مشروع يعيد اختراع hooks وMCP من الصفر». في 16 ديسمبر 2026، "
            "أصدر <strong>GitHub</strong> <strong>Copilot CLI 1.0.128</strong> مع "
            "<strong>GitHub Copilot CLI Agent Plugins Arabic</strong> ودعم "
            "<strong>Agent Plugins 1.1</strong>: خطافات (hooks) ومهارات (skills) "
            "قابلة للنقل، و<strong>ملفات تعريف MCP</strong> وامتدادات، لتجميع "
            "شخصية الوكيل في حزمة واحدة تنتقل بين المستودعات والفرق. يمكنك "
            "إرفاق تسجيلات WAV وMP3 وM4A وWebM وOgg بالموجه مع "
            "<strong>GPT-6.3 Astra</strong> — مفيد لشرح bug صوتيًا أو تعليمات "
            "ميدانية. المؤسسات تختار نموذجًا محفوظًا للمستخدم، والجلسات تنتقل "
            "لنموذج متاح عند تقاعد نموذجك، والجلسات البعيدة تتبع موافقات "
            "المضيف وسياسات الإضافات. الإصدار 1.0.125 (11 ديسمبر) شدّد أمان MCP "
            "وامتثل الموافقات على shell المعقّد."
        ),
        "why": (
            "لماذا يهمّك: يُوحّد تجربة الوكيل عبر المستودعات؛ يُسرّع onboarding "
            "لفرق عربية موزّعة؛ الصوت + Astra يفتح دعمًا ميدانيًا؛ مناسب لشركاء "
            "GitHub Enterprise في المنطقة؛ قصة «plugin لمكتبة داخلية» تبيع بسرعة."
        ),
        "caps": (
            "القدرات الأساسية: Agent Plugins 1.1؛ portable hooks/skills؛ MCP "
            "profiles؛ audio attachments؛ GPT-6.3 Astra؛ سياسات مؤسسة؛ remote "
            "sessions؛ أمان أسرار MCP؛ 16 ديسمبر 2026؛ إصلاحات 1.0.127."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «Copilot plugin للامتثال» — مهارات مراجعة، "
            "MCP للتذاكر، وhooks قبل merge — خلال 10–14 يومًا بـ800–6400 دولار "
            "لبنك تقني أو حكومة رقمية."
        ),
        "money_title": "💡 كيف تربح من GitHub Copilot CLI Agent Plugins Arabic؟",
        "money": [
            "<strong>بناء Agent Plugin مؤسسي (MCP + skills + hooks):</strong> 10–14 يومًا — 800–6400 دولار/عميل.",
            "<strong>صيانة شهرية: إصدارات CLI، تدوير أسرار، واختبار صوتي:</strong> — 200–800 دولار/عميل/شهر.",
            "<strong>ورشة «انشر plugin مرة — استخدمه في كل repo»:</strong> — 44–176 دولار/مقعد.",
            "<strong>قوالب plugins لثلاثة قطاعات (تجزئة، صحة، لوجستيك):</strong> — 58–232 دولار/حزمة.",
        ],
        "tags": ["GitHub Copilot", "Agent Plugins", "GPT-6.3", "MCP", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "OpenAI Skydive Arabic: واجهة macOS تنفّذ كلامك أسرع من عشر مرات — "
            "شاهد الشاشة، وجّه، وغيّر المسار لحظيًا!"
        ),
        "lead": (
            "«فكرت بالفكرة — وبقي تنفيذها يأكل الساعة». في 14 ديسمبر 2026، "
            "أعلنت <strong>OpenAI</strong> عن <strong>OpenAI Skydive Arabic</strong>: "
            "واجهة جديدة لحاسوب <strong>macOS</strong> داخل تطبيق ChatGPT "
            "للمكتبي تُحوّل الكلام أو الكتابة إلى نقر وكتابة وتنقّل بين "
            "التطبيقات <strong>بأكثر من عشرة أضعاف</strong> سرعة قدرات استخدام "
            "الحاسوب السابقة في ChatGPT. Skydive يرى شاشتك، ينفّذ أمامك، يقبل "
            "توجيهك الصوتي، ويمكنه رسم تعليقات فوق التطبيقات لشرح ما يفعله. "
            "التقنية مبنية على تقدم <strong>عائلة GPT-6</strong> في سرعة ودقة "
            "ومواءمة computer use. الإطلاق لمشتركي Pro خارج EEA والمملكة "
            "المتحدة وسويسرا، ولـBusiness Premium عالميًا؛ Windows والمناطق "
            "المتبقية قادمة."
        ),
        "why": (
            "لماذا يهمّك: يفتح خدمات «منفّذ رقمي» للمحترفين العرب؛ مناسب لتصميم، "
            "تسويق، ومحاسبة؛ يُقلّل العمل المتكرر على macOS؛ فرصة تدريب آمن "
            "وحدود مسؤولية؛ يكمّل GPT-6.3 Astra للمهام الطويلة."
        ),
        "caps": (
            "القدرات الأساسية: computer use سريع؛ صوت ونص؛ macOS ChatGPT desktop؛ "
            "overlay بصري؛ توجيه لحظي؛ GPT-6؛ Pro وBusiness Premium؛ 14 ديسمبر "
            "2026؛ استثناءات جغرافية مؤقتة."
        ),
        "creators": (
            "للمبدعين العرب: باقة «Skydive لفريق إبداع» — سيناريوهات آمنة لـ"
            "Figma وExcel ومتصفح — خلال 5–8 أيام بـ400–3200 دولار لوكالة محتوى "
            "أو استوديو."
        ),
        "money_title": "💡 كيف تربح من OpenAI Skydive Arabic؟",
        "money": [
            "<strong>تصميم playbook آمن + تدريب فريق على Skydive:</strong> 5–8 أيام — 400–3200 دولار/عميل.",
            "<strong>جلسات تنفيذ أسبوعية (مهام متكررة مؤتمتة):</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>ورشة «نفّذ الفكرة بصوتك» لروّاد الأعمال:</strong> — 35–140 دولار/مقعد.",
            "<strong>قائمة مهام جاهزة (تقارير، عروض، جداول) بالعربية:</strong> — 45–180 دولار.",
        ],
        "tags": ["OpenAI", "Skydive", "Computer Use", "macOS", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Lumo Code Proton Arabic: وكيل طرفية مفتوح المصدر — موافقات، diffs، "
            "وتوقيع جلسة يُثبت أن ما نُفّذ كان ماذا!"
        ),
        "lead": (
            "«أعطيت الوكيل صلاحية كاملة — ونسيت ماذا غيّر». في 11 ديسمبر 2026، "
            "أطلقت <strong>Proton</strong> <strong>Lumo Code Proton Arabic</strong>: "
            "وكيل برمجة <strong>مفتوح المصدر (GPL-3.0)</strong> للطرفية على macOS "
            "وWindows وLinux يقرأ المشروع، يعدّل الملفات، ويشغّل أوامر واختبارات داخل "
            "المجلد الذي تبدأ منه — مع <strong>Plan mode</strong> وموافقة لكل تغيير "
            "ومراجعة diff مع تعليقات سطرية. كل جلسة تحتفظ بسجل <strong>موقّع</strong> "
            "يتحقق منه <code>lumo verify</code>. الافتراضي نموذج "
            "<strong>Lumo 2.0 Max</strong> على خوادم Swiss وEU، أو Anthropic وOpenAI "
            "ومحلي عبر Ollama وLM Studio؛ يقرأ AGENTS.md أو CLAUDE.md، ويدعم MCP "
            "ومهارات وhooks، ويعمل كوكيل ACP في Zed. Proton أطلقت أيضًا "
            "<strong>Lumo API</strong> المتوافق مع OpenAI."
        ),
        "why": (
            "لماذا يهمّك: خصوصية وبيانات في أوروبا/الخليج الحساسة؛ توقيع الجلسة "
            "يبيع للامتثال؛ مفتوح المصدر يُسهّل تخصيص عربي؛ يكمّل Claude Code "
            "وCopilot CLI؛ فرصة استضافة مُدارة للشركات."
        ),
        "caps": (
            "القدرات الأساسية: GPL-3.0؛ Plan mode؛ per-change approval؛ lumo verify؛ "
            "Lumo 2.0 Max؛ MCP/skills/hooks؛ ACP في Zed؛ AGENTS.md؛ Lumo API؛ 11 "
            "ديسمبر 2026؛ Ollama وLM Studio."
        ),
        "creators": (
            "للمبدعين العرب: نشر «Lumo مُدار» على VPC خليجي — سياسات موافقة، "
            "تكامل MCP داخلي، وتدريب — خلال 12–18 يومًا بـ960–7680 دولار لجهة "
            "صحية أو قانونية."
        ),
        "money_title": "💡 كيف تربح من Lumo Code Proton Arabic؟",
        "money": [
            "<strong>نشر Lumo مُدار + lumo verify في CI:</strong> 12–18 يومًا — 960–7680 دولار/عميل.",
            "<strong>مراقبة شهرية: تحديثات، تدقيق جلسات، وتدوير مفاتيح API:</strong> — 240–960 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل طرفية بموافقات» للفرق الهندسية:</strong> — 42–168 دولار/مقعد.",
            "<strong>حزمة تكامل MCP لأدوات عربية (فوترة، CRM محلي):</strong> — 55–220 دولار.",
        ],
        "tags": ["Proton", "Lumo Code", "Open Source", "Privacy", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 18 ديسمبر 2026 | 12 منتصف الليل</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌙 نشرة AI الليلية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 18 ديسمبر 2026</span>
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
          📰 #{EDITION_NUM} — 18 ديسمبر 2026 — 12 منتصف الليل (UTC)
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