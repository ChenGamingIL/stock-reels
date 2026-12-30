"""The "מושג ב-30 שניות" series: one market idea per Reel, explained with an everyday picture.

Part of the 2027 format reset (Chen, 2026-12-30: "less flooding, professional, learn from similar profiles").
What the larger finance accounts do and this series borrows (approaches only, no material):
  - one idea per video, 20-35 seconds, the hook on screen in the first second;
  - an everyday analogy first, the market meaning second (the style that made the biggest faceless
    and face finance explainers grow), then one takeaway people save;
  - the same series name, cover and rhythm every time, so the grid reads as a channel.
Each entry is (topic, big, hook, picture, meaning, takeaway). `big` is the word the cover shows huge.
Keep every sentence short and spoken; keep it general education, never a recommendation.
"""
from . import cadence
from .script import DISCLAIMER, speak

NAME = "מושג ב-30 שניות"

CONCEPTS = [
    ("ריבית דריבית", "x2",
     "למה כסף שמחכה גדל מהר יותר?",
     "כמו כדור שלג שמתגלגל במורד. בהתחלה הוא קטן, וכל סיבוב הוא אוסף יותר שלג ממה שאסף בסיבוב הקודם.",
     "בהשקעות, הרווח של השנה מצטרף לקרן ומרוויח בעצמו בשנה הבאה. בתשואה של 7 אחוז בשנה, הסכום מוכפל בערך כל עשר שנים.",
     "הזמן הוא המנוע. מי שמתחיל מוקדם נותן לכדור יותר סיבובים."),
    ("מדד", "S&P",
     "מה זה בעצם מדד?",
     "במקום לקנות תפוח אחד ולקוות שהוא טוב, קונים סל פירות שלם. אם תפוח אחד רקוב, הסל עדיין בסדר.",
     "מדד כמו S&P 500 הוא סל של 500 חברות גדולות בארה\"ב. קרן מחקה מדד קונה את כל הסל בבת אחת.",
     "מדד לא מבטיח רווח, אבל הוא מפזר את הסיכון בין הרבה חברות."),
    ("פיזור", "5",
     "למה לא שמים את כל הביצים בסל אחד?",
     "אם כל הביצים בסל אחד והסל נופל, כולן נשברות. בחמישה סלים, נפילה אחת לא הורסת הכול.",
     "בתיק השקעות, פיזור בין חברות, ענפים ומדינות מקטין את הנזק כשאחת מהן נופלת.",
     "פיזור לא מונע ירידות, הוא מונע מירידה אחת להכריע את כל התיק."),
    ("אינפלציה", "100",
     "למה מאה שקל היום שווים פחות מחר?",
     "השקית שקניתם בסופר במאה שקל לפני כמה שנים, היום עולה יותר. השטר אותו שטר, הוא פשוט קונה פחות.",
     "אינפלציה היא עליית המחירים הכללית. כסף שעומד בלי תשואה מאבד כוח קנייה כל שנה.",
     "כשבודקים תשואה, משווים אותה לאינפלציה. רק מה שמעליה הוא רווח אמיתי."),
    ("דיבידנד", "DIV",
     "מה זה דיבידנד?",
     "כמו דירה שאתם מחזיקים ומשכירים. הדירה שלכם, ובנוסף כל חודש נכנס שכר דירה.",
     "דיבידנד הוא חלק מהרווח שחברה מחלקת לבעלי המניות במזומן, לרוב כל רבעון.",
     "לא כל חברה מחלקת, וחברה יכולה גם להקטין או לבטל את הדיבידנד."),
    ("מכפיל רווח", "P/E",
     "איך יודעים אם מניה יקרה?",
     "אם חנות מרוויחה מאה אלף בשנה ומבקשים עליה מיליון, אתם משלמים עשר שנים של רווח.",
     "מכפיל רווח הוא מחיר המניה חלקי הרווח למניה. מכפיל 30 אומר שמשלמים 30 שנות רווח של היום.",
     "מכפיל גבוה לא אומר בהכרח יקר. לפעמים השוק מצפה לצמיחה מהירה."),
    ("תנודתיות", "VIX",
     "למה יש מניות שקופצות כל יום?",
     "יש נסיעה ברכבת, ויש רכבת הרים. שתיהן יכולות להגיע לאותו מקום, אבל הדרך מרגישה אחרת לגמרי.",
     "תנודתיות מודדת כמה חזק המחיר זז למעלה ולמטה. מדד VIX מכונה מדד הפחד של וול סטריט.",
     "ככל שהתנודתיות גבוהה יותר, קל יותר לקבל החלטה בלחץ. כדאי לדעת מראש מה עושים."),
    ("נזילות", "24/7",
     "למה קל יותר למכור מניה מדירה?",
     "למכור דירה לוקח חודשים של קונים, עורכי דין ומשא ומתן. למכור מניה גדולה לוקח שניות.",
     "נזילות היא כמה מהר אפשר להפוך נכס לכסף, בלי להוריד הרבה במחיר.",
     "במניות קטנות עם מעט מסחר, גם המכירה יכולה להיות איטית ויקרה."),
]


# A picture under the "ובשוק ההון" slide (render.draw_visual), where one fits.
VISUALS = {"ריבית דריבית": "compound", "מדד": "index", "פיזור": "baskets", "מכפיל רווח": "pe", "תנודתיות": "trend"}


def concept(n):
    return CONCEPTS[(n - 1) % len(CONCEPTS)]


def script(n):
    topic, big, hook, picture, meaning, takeaway = concept(n)
    kicker = f"{NAME} · #{n}"
    slides = [
        {"kind": "question", "title": hook, "big": big, "sub": NAME, "head": {"kicker": kicker},
         "narration": hook},
        {"kind": "lesson", "title": "תדמיינו", "text": picture, "narration": picture},
        {"kind": "lesson", "title": "ובשוק ההון", "text": meaning, "narration": meaning,
         **({"visual": VISUALS[topic]} if topic in VISUALS else {})},
        {"kind": "lesson", "title": "השורה התחתונה", "text": takeaway, "narration": takeaway},
    ]
    when = cadence.next_label("concept") if "concept" in sum(cadence.LINEUP.values(), ()) else "בקרוב"
    slides.append({"kind": "outro", "title": "שמרו לפעם הבאה",
                   "narration": f"שמרו את הסרטון, ושלחו למי שמתחיל להשקיע. {when} מושג חדש."})
    for sl in slides:
        sl["narration"] = speak(sl["narration"])
    caption = (f"{topic} ב-30 שניות 👇\n"
               f"{picture}\n\n{meaning}\n\n✅ {takeaway}\n\n"
               f"{DISCLAIMER}\n\n#שוקההון #השקעות #מניות #למתחילים #חינוךפיננסי")
    return {"slides": slides, "caption": caption, "number": n, "big": big}
