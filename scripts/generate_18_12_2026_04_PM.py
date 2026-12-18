#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 357-18-12-2026 -- 04-PM.html with proper UTF-8 encoding."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
EDITION_NUM = 357
FILE_STEM = f"{EDITION_NUM}-18-12-2026 -- 04-PM"
OUTPUT = ROOT / "news" / f"{FILE_STEM}.html"
INDEX = ROOT / "news" / "index.html"
README = ROOT / "README.md"

TOPICS = (
    "Claude Duet Arabic · Google Gemini Workspace Minis Arabic · "
    "Inkling Interaction Arabic · Muse Realtime Voice Arabic"
)

TOPICS_PLAIN = TOPICS.replace("&amp;", "&")

HERO_TITLE = (
    "من Claude Duet Arabic الذي يراقب بريدك وتقويمك ويُنجز المهام قبل أن "
    "تسأل — دون قائمة انتظار، إلى Google Gemini Workspace Minis Arabic "
    "التي تُصبح زميلة بريدها agents@شركتك وتعمل على مشاريع الفريق بلا "
    "وصول لرسائلك الخاصة، ومن Inkling Interaction Arabic من Thinking "
    "Machines Lab التي تتحدث وتُشاهد وتتدخل لحظيًا دون انتظار دورك في "
    "الرد، إلى Muse Realtime Voice Arabic الذي يُحوّل وكيلك الحالي إلى "
    "محادثة صوتية فورية بأكثر من 200 صوت — أربع قصص مسائية في 18 ديسمبر "
    "2026 لمن يريد أدوات عالمية ودخلًا يُضيء ما بعد الظهر!"
)

HERO_SUB = (
    "مساء روّاد الأعمال ومهندسي الوكلاء: اليوم الذكاء لا ينتظر موعدًا في "
    "المحادثة — بل يُراجع يومك، ويُفوّض لزميل افتراضي مُعرّف، ويُحافظ على "
    "حوار حيّ مع صوتك وكاميرتك، ويُعلّق صوتًا على منطق وكيلك الحالي. أربع "
    "أخبار عالمية بأسلوب عربي جذّاب، مع صندوق ذهبي لكل خبر يُحوّل الإعلان "
    "التقني إلى عرض خدمة قبل العشاء."
)

ARTICLES = [
    {
        "num": "الخبر الأول",
        "h2": (
            "Claude Duet Arabic: وكيل استباقي من Anthropic يفهم يومك — بلا "
            "قائمة انتظار لكل مشتركي Pro وMax وUltra وTeam!"
        ),
        "lead": (
            "«كنتُ أنتظر إشارة لأبدأ — والمهام كانت تتراكم في البريد». في 17 "
            "ديسمبر 2026، أخرجت <strong>Anthropic</strong> "
            "<strong>Claude Duet Arabic</strong> من المعاينة البحثية وألغت "
            "قائمة الانتظار: وكيل <strong>استباقي</strong> يراجع الأدوات "
            "المتصلة مثل البريد والتقويم ويُلتقط المهام دون أن تطلب ذلك في "
            "كل مرة. متاح على <strong>iOS</strong> و<strong>Android</strong> "
            "و<strong>Mac</strong> والويب لجميع مشتركي <strong>Pro</strong> "
            "و<strong>Max</strong> و<strong>Ultra</strong> و<strong>Team</strong> "
            "(باستثناء المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا). "
            "على خطط <strong>Team</strong> يُفعَّل افتراضيًا في 17 ديسمبر، "
            "ويمكن للمالك تفعيله مبكرًا أو إبقاؤه مغلقًا. الإصدار الجديد "
            "يُكمل عملًا أكثر، يُقاطع أقل، يتكامل أعمق مع منتجات Claude "
            "ويُظهر ما يفعله بوضوح أكبر؛ يستأذنك قبل الإرسال أو الشراء، "
            "لكن ليس دائمًا على المهام المجدولة."
        ),
        "why": (
            "لماذا يهمّك: يفتح سوق «مساعد تنفيذي عربي» فوق Claude؛ يُدرّب "
            "فرقك على حدود الاستباقية والموافقة؛ مناسب لمستقلين ووكالات "
            "تخدم عملاء دوليين؛ يكمّل Duet مع Workspace Minis من Google "
            "لقصة مقارنة عادلة بين المنصّات."
        ),
        "caps": (
            "القدرات الأساسية: استباقية؛ بريد وتقويم؛ iOS/Android/Mac/web؛ "
            "Pro/Max/Ultra/Team؛ بلا waitlist؛ تكامل أعمق مع Claude؛ موافقة "
            "قبل إجراءات حساسة؛ مهام مجدولة؛ 17 ديسمبر 2026؛ Team toggle "
            "للمالك."
        ),
        "creators": (
            "للمبدعين العرب: باقة «تشغيل آمن لـClaude Duet» — سيناريوهات "
            "متابعة فواتير واجتماعات وتذكيرات — خلال 5–8 أيام بـ400–3200 "
            "دولار لمحترف أو شركة ناشئة تستخدم Claude Team."
        ),
        "money_title": "💡 كيف تربح من Claude Duet Arabic؟",
        "money": [
            "<strong>Playbook تفعيل + تدريب فريق على الحدود الاستباقية:</strong> 5–8 أيام — 400–3200 دولار/عميل.",
            "<strong>مراجعة شهرية: أذونات الأدوات وسياسات المهام المجدولة:</strong> — 100–400 دولار/عميل/شهر.",
            "<strong>ورشة «من ردّ فعل إلى استباقية» للمستقلين العرب:</strong> — 35–140 دولار/مقعد.",
            "<strong>قوالب موافقة ومهام مجدولة بالعربية لـClaude:</strong> — 45–180 دولار.",
        ],
        "tags": ["Anthropic", "Claude Duet", "Proactive Agent", "Team", "Arabic"],
    },
    {
        "num": "الخبر الثاني",
        "h2": (
            "Google Gemini Workspace Minis Arabic: زميل وكيل ببريد شركتك — "
            "مشاريع مشتركة بلا وصول لبريدك الخاص!"
        ),
        "lead": (
            "«أردنا وكيلًا يعمل مع الفريق دون أن يقرأ رسائلي الشخصية». من 9 "
            "ديسمبر 2026، تُوسّع <strong>Google</strong> وصول "
            "<strong>Google Gemini Workspace Minis Arabic</strong> عالميًا "
            "ضمن مساحة العمل الوكيلية في <strong>Google Workspace</strong>: "
            "وكيل <strong>Gemini</strong> عام يُعطى أهدافًا لا خطوات "
            "يدوية، ومُحسَّن لـ<strong>Gemini 4 Neon</strong>، مع "
            "<strong>minis</strong> متخصصة بصيغتين. "
            "<strong>Personal minis</strong> امتداد لك وحدك بصلاحياتك؛ "
            "<strong>Team minis</strong> زميل بريد مثل "
            "<strong>name@agents.yourcompany.com</strong> وحساب Workspace "
            "ومساحة Drive وتقويم — يبدأ بلا وصول لبياناتك الخاصة حتى "
            "تشاركه مجلدات ومساحات Chat صراحةً. شارة وكيل مرئية، مالك بشري، "
            "سجل في <strong>agent registry</strong>، أقل صلاحية، ونقاط موافقة "
            "قبل الإجراءات الحساسة؛ المعاينة تُطرح تدريجيًا خلال عشرة أيام."
        ),
        "why": (
            "لماذا يهمّك: نموذج جاهز لتقديم خدمات «تأهيل mini للفريق» "
            "لشركات خليجية على Workspace؛ يُبسّط حوكمة الوكلاء من لوحة واحدة؛ "
            "يفتح محتوى تعليمي عن الهوية المؤسسية للوكلاء؛ فرصة شريك تنفيذ "
            "مع موزّعي Google في المنطقة."
        ),
        "caps": (
            "القدرات الأساسية: أهداف لا تعليمات؛ Gemini 4 Neon؛ personal/team "
            "minis؛ بريد agents@؛ حوكمة موحّدة؛ سجل وكلاء؛ موافقة بشرية؛ "
            "Workspace Business+؛ معاينة ديسمبر 2026؛ تدريج عشرة أيام؛ تدقيق "
            "كامل للإجراءات."
        ),
        "creators": (
            "للمبدعين العرب: مشروع «أول Team mini لقسم المبيعات» — صلاحيات، "
            "مجلدات مشتركة، وتدريب Chat — خلال 10–14 يومًا بـ800–6400 دولار "
            "لشركة متوسطة على Workspace."
        ),
        "money_title": "💡 كيف تربح من Google Gemini Workspace Minis Arabic؟",
        "money": [
            "<strong>تصميم Team mini + هوية agents@ + حوكمة IT:</strong> 10–14 يومًا — 800–6400 دولار/عميل.",
            "<strong>امتثال شهري: سجل الوكلاء ومراجعة المجلدات المشتركة:</strong> — 200–800 دولار/عميل/شهر.",
            "<strong>ورشة «زميل وكيل بلا تسريب بريد» لمديري Workspace:</strong> — 42–168 دولار/مقعد.",
            "<strong>قوالب مهارات minis لثلاثة أقسام (مبيعات، دعم، مشاريع):</strong> — 55–220 دولار/حزمة.",
        ],
        "tags": ["Google", "Workspace", "Gemini Minis", "Enterprise", "Arabic"],
    },
    {
        "num": "الخبر الثالث",
        "h2": (
            "Inkling Interaction Arabic: تفاعل متعدد الوسائط لحظي من Thinking "
            "Machines — يتكلم ويشاهد ويُفرع مهامًا دون إنهاء الحوار!"
        ),
        "lead": (
            "«الحوار الصوتي كان ينتظر دوري بعد كل جملة — وفاتتني لحظة "
            "القرار». في 17 ديسمبر 2026، أطلقت <strong>Thinking Machines "
            "Lab</strong> <strong>Inkling Interaction Arabic</strong>: نموذج "
            "تفاعل <strong>متعدد الوسائط</strong> في الزمن الحقيقي "
            "(410B إجمالي / 11.6B نشط) يتعاون عبر الصوت والفيديو والنص بشكل "
            "مستمر لا على أساس دورات سؤال وجواب. يبقى <strong>دائم التشغيل</strong> "
            "ليُلمح أو يصمت حسب ما تقوله وتفعله وتُريه الكاميرا، ويُنشئ "
            "<strong>تفرعات متوازية</strong> لمهام وكيلية بينما يستمر الحوار. "
            "معاينة مجانية في playground.thinkingmachines.ai للمستخدمين في "
            "الولايات المتحدة من عمر 18+، مع قائمة انتظار لـ"
            "<strong>Interaction API</strong> للمطورين."
        ),
        "why": (
            "لماذا يهمّك: يمهّد تجارب «مستشار مباشر» للتعليم والبيع بالفيديو؛ "
            "يفتح عقود بناء واجهات تفاعل لحظية؛ مناسب لشركات تستضيف نماذج "
            "مفتوحة لاحقًا؛ قصة تسويقية قوية مقارنة بالدردشة التقليدية."
        ),
        "caps": (
            "القدرات الأساسية: صوت+فيديو+نص؛ دائم التشغيل؛ تفرعات وكيلية؛ "
            "410B MoE؛ playground أمريكي؛ Interaction API waitlist؛ 17 ديسمبر "
            "2026؛ تدخل ذكي دون مقاطعة دائمة."
        ),
        "creators": (
            "للمبدعين العرب: نموذج «جلسة Inkling للبيع المباشر» — سيناريو "
            "عرض منتج بالكاميرا مع تفرعة وكيل للمخزون — خلال 7–11 يومًا "
            "بـ560–4480 دولار لمتجر إلكتروني أو أكاديمية تدريب."
        ),
        "money_title": "💡 كيف تربح من Inkling Interaction Arabic؟",
        "money": [
            "<strong>تصميم تجربة تفاعل حي + تكامل منتجك لاحقًا عبر API:</strong> 7–11 يومًا — 560–4480 دولار/عميل.",
            "<strong>صيانة شهرية: ضبط تفرعات الوكيل واختبار زمن الاستجابة:</strong> — 140–560 دولار/عميل/شهر.",
            "<strong>ورشة «حوار حيّ لا بوت متقطع» لفرق المنتج:</strong> — 38–152 دولار/مقعد.",
            "<strong>سكربتات عربية لثلاثة قطاعات (تعليم، عقارات، صحة):</strong> — 48–192 دولار/حزمة.",
        ],
        "tags": ["Thinking Machines", "Inkling", "Realtime", "Multimodal", "Arabic"],
    },
    {
        "num": "الخبر الرابع",
        "h2": (
            "Muse Realtime Voice Arabic: صوت فوري لـMeta Model API — أكثر من "
            "200 صوتًا وربط بأدوات وكيلك الحالي!"
        ),
        "lead": (
            "«العميل يريد التحدث، لا الكتابة — ووكيلنا لا يزال نصّيًا». في 17 "
            "ديسمبر 2026، فتحت <strong>Meta</strong> "
            "<strong>Muse Realtime Voice Arabic</strong> للمطورين عبر "
            "<strong>Meta Model API</strong>: نموذج <strong>كلام إلى كلام</strong> "
            "منخفض التأخير يُقرن بمنطق وكيلك الحالي وسياساته وأدواته (أو "
            "بخلفية نموذج Muse). يدعم أكثر من <strong>200 صوتًا</strong> عبر "
            "<strong>11 لغة</strong>؛ التسعير <strong>0.02 دولار/دقيقة</strong> "
            "اتصال (يُقاس بالثانية) بالإضافة إلى رموز التفكير من استدعاءات "
            "الوكيل المُفوَّضة. مناسب لمراكز اتصال رقمية، تطبيقات مالية "
            "صوتية، ومساعدين ميدانيين دون إعادة بناء المنطق من الصفر."
        ),
        "why": (
            "لماذا يهمّك: يُسرّع إطلاق وكلاء صوت عربية فوق stack موجود؛ "
            "تسعير بالدقيقة يُسهّل عرض SaaS؛ يكمّل LiveKit وCopilot الصوتي؛ "
            "فرصة وكالات تُضيف طبقة صوت لعملاء Meta Ads."
        ),
        "caps": (
            "القدرات الأساسية: speech-to-speech؛ 200+ صوت؛ 11 لغة؛ 0.02 "
            "دولار/دقيقة؛ أدوات الوكيل الحالي؛ Meta Model API؛ 17 ديسمبر "
            "2026؛ قياس بالثانية؛ تفويض منطق الوكيل."
        ),
        "creators": (
            "للمبدعين العرب: حزمة «صوت Muse فوق وكيلك» — ربط API، اختبار "
            "تأخير، ولوحة تكلفة — خلال 6–9 أيام بـ480–3840 دولار لشركة "
            "خدمات أو بنك رقمي."
        ),
        "money_title": "💡 كيف تربح من Muse Realtime Voice Arabic؟",
        "money": [
            "<strong>دمج Muse Realtime Voice مع وكيلك + اختبار 50 مكالمة:</strong> 6–9 أيام — 480–3840 دولار/عميل.",
            "<strong>مراقبة شهرية: تكلفة الدقيقة وجودة الصوت العربي:</strong> — 120–480 دولار/عميل/شهر.",
            "<strong>ورشة «وكيل صوتي بلا إعادة بناء» للمطورين:</strong> — 36–144 دولار/مقعد.",
            "<strong>قائمة أصوات مُقترحة لثلاثة use cases (دعم، حجز، تعليم):</strong> — 40–160 دولار.",
        ],
        "tags": ["Meta", "Muse Voice", "Realtime", "Developers", "Arabic"],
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
  <title>أخبار الذكاء الاصطناعي — #{EDITION_NUM} | 18 ديسمبر 2026 | 04 مساءً</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>

  <div class="container">

    <header class="hero">
      <span class="hero-badge">🌆 نشرة AI المسائية · #{EDITION_NUM}</span>
      <h1>{HERO_TITLE}</h1>
      <p class="hero-sub">{HERO_SUB}</p>
      <div class="hero-meta">
        <span>📅 18 ديسمبر 2026</span>
        <span>🌆 04 مساءً (UTC)</span>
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
          📰 #{EDITION_NUM} — 18 ديسمبر 2026 — 04 مساءً (UTC)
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