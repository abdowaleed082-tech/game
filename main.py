"""
DRIFT X8 - Developed by ABDLRHMAN WALEED
the game made for |ABDO|
التشغيل:
    pip install pygame
    python DRIFT_X8.py

التحكم:
    ← → أو A D   : تحريك السيارة (وفي شاشة الاختيار: تغيير السائق / نوع السيارة)
    ↑ أو W       : تسريع       ↓ أو S : فرامل (وفي شاشة الاختيار: تغيير اللون)
    SPACE        : نيترو
    التنقل: الرئيسية (PLAY / GARAGE / SETTINGS / QUIT) -> اختيار الطور -> اختيار الليفل -> START
    ↑ ↓ ← → أو WASD أو الماوس (حرّك/اضغط/عجلة)   ENTER : اختيار     ESC أو Backspace أو كليك يمين : رجوع
    1 2 3 4 5 : دخول طور مباشرة (كلاسيك / مطاردة الشرطة / سباق ضد الـ AI / الهروب من الأشباح / سباق ضد الوقت)
    في شاشة الليفل: ← → أو Q E تبدّل الطور بدون رجوع   G : الجراج (السائق + السيارة + اللون)
    الليفل الجديد بيتفتح لما تخلّص اللي قبله
    P / ESC      : إيقاف مؤقت
    O            : الإعدادات (جرافيك + تغيير مفاتيح التحكم) من القائمة أو من شاشة الإيقاف
    F11 أو F     : تبديل ملء الشاشة / نافذة
    L            : تبديل اللغة (English / العربية) من القوائم، أو من SETTINGS > Language (أول صف)
    M            : كتم / تشغيل الصوت        SETTINGS > AUDIO : مستوى كل قناة (عام / موسيقى / مؤثرات / محرك / أجواء / قوائم)

الصوت (جديد): نظام صوت كامل مولّد بالكود (من غير ملفات): محرك متعدد الطبقات حسب اللفّات + تيربو + جير،
    كاوتش/فرامل/سور/رياح/مطر/رعد، سرينة وهيلوكوبتر، همس وقلب الأشباح، نيترو، التقاط عناصر، تصادمات بدرجات،
    أصوات قوائم كاملة، وموسيقى تتغيّر مع الحماس لكل طور. الأصوات بتتبني في الخلفية وتتحفظ في مجلد بيانات اللعبة (audio_cache).

جديد في الإصدار ده:
    عربيات: تاكسي (لمبة سقف + شطرنج)، بيك أب بحمولة متغيّرة، أتوبيس بتكييفات، 3 أنواع تريلات (صندوق / كونتينر / تانكر)
    موتوسيكلات: موتور وشكمان كروم، عدّادات، مرايات، خوذة بفيزور، وبعضها دليفري بصندوق
    تفاصيل العربيات: ماسحات، لوحات أرقام، كشافات ضباب، فتحة سقف، ديفروست، حزوز كاوتش
    عناصر جديدة: علبة نيترو (+45%)، x2 نقط لمدة 8 ثواني  |  عائق جديد: حفرة في الطريق
    ضرر العربية: خدوش وزجاج مشروخ ودخان من الكبوت (وشرر لما تفضل روح واحدة) + كاليبر الفرامل بيحمّر + لهب نيترو مزدوج
    الطريق: عواكس كل 20م، لوحات كيلومتر، إشارات سرعة، ولافتات عملاقة فوق الطريق كل 1000م
    السواقين بيزمّروا (BEEP!) لو لزقت فيهم من ورا
    واجهة سينمائية: أشرطة letterbox، تدرّج لوني، فينييت وحبيبات فيلم، عناوين واسعة المسافات،
    ولمعة أفقية على الكشافات (تتقفل من SETTINGS > Cinematic look)

ضبط الصعوبة (كل الأرقام في قسم "مستويات الصعوبة" فوق، وكل مستوى ليه شرح جنبه):
    الشرطة / الأشباح: سرعة المطارِد متناسبة مع سرعة عربيتك أنت (أقل سرعة + نسبة من سرعتك + لحاق لو استخدمت نيترو)،
                      فنفس الضبط بيشتغل على أي عربية. الصعوبة جاية من العدد وسرعة القبض والاندفاعات مش من سرعة خرافية.
    سباق الوقت:      الوقت بيتضرب في (سرعة Racer ÷ سرعة عربيتك)، فكل عربية محتاجة نفس متوسط السرعة النسبي:
                      Easy ~0.9x | Normal ~1.1x | Hard ~1.25x من سرعتها العادية.

REALISM UPDATE (الإصدار ده):
    فيزياء: عزم محرك + 6 جيرات + قطع عزم وقت التعشيق + عدّاد لفّات وجير في العدّاد
            توجيه ناعم بيقل مع السرعة + ارتداد من السور + احتكاك بيبطّأك لو لزقت فيه
            الطريق المبلول والتلج بيقلّلوا الجريب ويطوّلوا مسافة الفرملة
    درفت:   دوس نيترو (SPACE) + اتجاه يمين/شمال وانت سريع = درفت ناعم بيديك نقط (DRIFT)
    سحب:    اتبع أي عربية من قريب = SLIPSTREAM (سرعة زيادة + نيترو) في كل الأطوار
    تصادم:  احتكاك جانبي (شرار + خدش) / لمسة خفيفة / خبطة قوية (العربية بتلف) / حادث كبير
            الضرر بيتراكم (شريط تحت القلوب) ولما يمتلي بتخسر روح
    تحكم:   ← أو → وانت سريع = العربية بتدرفت، ومع ↓ = درفت قوي بنقط ونيترو / ↑ تسريع / ↓ فرامل / SPACE نيترو
"""
import json
import math
import os
import random
import re
import sys
import time as _time

# تكبير ناعم للشاشة (بدل بكسلات مربعة) - لازم يتحدد قبل ما pygame يفتح الشاشة
os.environ.setdefault("SDL_RENDER_SCALE_QUALITY", "1")
os.environ.setdefault("SDL_HINT_RENDER_SCALE_QUALITY", "1")
# موبايل: شاشة عرضية (أفقي) + اللمس بيتحوّل لضغطات ماوس في القوائم
os.environ.setdefault("SDL_IOS_ORIENTATIONS", "LandscapeLeft LandscapeRight")
os.environ.setdefault("SDL_ORIENTATIONS", "LandscapeLeft LandscapeRight")
# IS_MOBILE: أندرويد / آيفون. للتجربة على الكمبيوتر: DRIFT_TOUCH=1 (الماوس بيتعامل كلمس)
IS_MOBILE = bool(sys.platform in ("android", "ios") or os.environ.get("ANDROID_ARGUMENT") or os.environ.get("ANDROID_ROOT"))
FORCE_TOUCH = os.environ.get("DRIFT_TOUCH") == "1"

import pygame

# ============================================================ الإعدادات
WIDTH, HEIGHT = 560, 720
FPS = 60
LOW_FX = True   # True = smoothest performance; disables heavy effects
ROAD_X, ROAD_W = 80, 400
LANES = 4
LANE_W = ROAD_W // LANES
HUD_L, HUD_R = 10, WIDTH - 10

# ============================================================ الجيرات
GEAR_LIMS = (0.14, 0.27, 0.40, 0.54, 0.72, 1.0)   # حدود السرعة لكل جير (نسبة من أقصى سرعة)


# ============================================================ الأطوار (Modes)
MODES = ["classic", "police", "race", "ghost", "trial"]
MODE_NAMES = {"classic": "CLASSIC", "police": "POLICE CHASE", "race": "RACE vs AI", "ghost": "GHOST ESCAPE",
              "trial": "TIME TRIAL"}
MODE_DESC = {"classic": "Dodge traffic and go the distance",
             "police": "Cops, chopper, roadblocks - don't get BUSTED!",
             "race": "Beat 3 rivals: boost pads, drafting, checkpoints",
             "ghost": "Haunted road. The ghosts lunge from the dark",
             "trial": "Beat the clock! Checkpoints add time"}
BEST_KEY = {"classic": "highscore", "police": "hs_police", "race": "hs_race", "ghost": "hs_ghost", "trial": "hs_trial"}
MODE_COLORS = {"classic": (250, 210, 40), "police": (80, 140, 255), "race": (90, 210, 120),
               "ghost": (80, 255, 170), "trial": (255, 140, 0)}   # لون مميز لكل طور في القوائم
UI_RANK = {"welcome": 0, "menu": 1, "modes": 2, "levels": 3,
           "driver": 4, "select": 4, "settings": 4}   # ترتيب الشاشات (لاتجاه الانزلاق)
FOOT_H = 30                    # ارتفاع شريط الاختصارات السفلي
PX_PER_M = 1 / 0.0926          # كام بكسل في المتر (نفس معادلة المسافة)
LAT_K = 1.0                    # معامل سرعة التحرك يمين/شمال (1.0 = الأصلي)
WORLD_K = 1.0                  # معامل سرعة حركة العالم (الطريق/العربيات/المسافة). ارفعه لو عايز أسرع
RACE_LEN = 2400                # طول السباق بالمتر
GHOST_ESCAPE_M = 2000          # تهرب من الأشباح لو وصلت للمسافة دي
TRIAL_LEN = RACE_LEN           # طول سباق الوقت بالمتر (نفس خط النهاية)
TRIAL_START_S = 17             # الوقت اللي بتبدأ بيه (ثواني) - لعربية المرجع
TRIAL_CP_S = 5.5               # الوقت اللي كل نقطة تفتيش بتزوّده (ثواني)
TRIAL_CRASH_S = 3              # الوقت اللي بيتخصم لما تخبط (ثواني)
# سباق الوقت: الأوقات اللي فوق متظبوطة على عربية المرجع، وباقي العربيات بيتضرب وقتها في (سرعة المرجع ÷ سرعتها).
# المطلوب: Easy ~0.9x و Normal ~1.1x و Hard ~1.25x من سرعة العربية العادية (الدعس بدون نيترو = 1.25x، ومعاه 1.45x)
TRIAL_REF_SPEED = 1.46         # سرعة عربية المرجع (Racer)
TRIAL_CPS = (400, 800, 1200, 1600, 2000)   # أماكن نقط التفتيش

# ============================================================ مستويات الصعوبة (3 لكل طور)
DIFFS = ["easy", "normal", "hard"]
DIFF_NAMES = {"easy": "EASY", "normal": "NORMAL", "hard": "HARD"}
DIFF_COLORS = {"easy": (90, 210, 120), "normal": (250, 210, 40), "hard": (235, 70, 70)}
# إعدادات مشتركة: speed = السرعة الأساسية، gap = مسافة بين موجات العربيات (أكبر = أسهل)،
# p2 = احتمال عربيتين في الموجة، fuel = استهلاك الوقود، lives = زيادة/نقص الأرواح
DIFF_COMMON = {
    "easy":   {"speed": 5.6, "gap": 1.30, "p2": 0.30, "fuel": 0.70, "lives": 1},
    "normal": {"speed": 6.0, "gap": 1.00, "p2": 0.45, "fuel": 1.00, "lives": 0},
    "hard":   {"speed": 6.5, "gap": 0.80, "p2": 0.60, "fuel": 1.35, "lives": -1},
}
# إعدادات خاصة بكل طور (بتتضاف فوق المشتركة). السرعة ثابتة 6.0 في الأطوار غير الكلاسيك
DIFF_MODE = {
    "classic": {"easy": {}, "normal": {}, "hard": {}},
    # الشرطة: count = عدد العربيات، bust = سرعة امتلاء شريط القبض، rb/surge = فترة الحواجز/الاندفاع (أكبر = أبطأ)
    #   سرعة الشرطة متناسبة مع سرعة عربيتك: floor = أقل سرعة (نسبة من سرعتك)، follow = نسبة سرعتهم لسرعتك،
    #   stalk = المسافة اللي بيفضلوا فيها ورا ضهرك، catch = قوة اللحاق لما تبعد/تستخدم نيترو، creep = ضغط مستمر
    "police": {
        "easy":   {"speed": 6.0, "count": 2, "bust": 0.55, "rb": 1.80, "surge": 1.80,
                   "floor": 0.80, "follow": 0.970, "stalk": 190, "catch": 0.30, "creep": 0.025},
        "normal": {"speed": 6.0, "count": 4, "bust": 0.75, "rb": 1.40, "surge": 1.40,
                   "floor": 0.84, "follow": 0.985, "stalk": 170, "catch": 0.35, "creep": 0.030},
        "hard":   {"speed": 6.0, "count": 5, "bust": 1.00, "rb": 1.10, "surge": 1.10,
                   "floor": 0.88, "follow": 1.000, "stalk": 150, "catch": 0.42, "creep": 0.035},
    },
    # سباق الـ AI: skill = زيادة/نقص مهارة المنافسين، pad = فترة ظهور لوحات النيترو (أقل = أكتر)
    "race": {
        "easy":   {"speed": 6.0, "skill": -0.11, "pad": 0.70},
        "normal": {"speed": 6.0, "skill": 0.00, "pad": 1.00},
        "hard":   {"speed": 6.0, "skill": 0.08, "pad": 1.40},
    },
    # الأشباح: ghost_len = مسافة الهروب، grab = سرعة الإمساك، lunge_cd = فترة الاندفاعة (أكبر = أندر)، lunge_v = قوة الاندفاعة
    #   floor/follow/stalk/catch/creep: نفس معنى الشرطة (سرعة الشبح متناسبة مع سرعة عربيتك)
    "ghost": {
        "easy":   {"speed": 6.0, "ghost_len": 1500, "grab": 0.50, "lunge_cd": 1.80, "lunge_v": 1.8,
                   "floor": 0.82, "follow": 0.970, "stalk": 210, "catch": 0.30, "creep": 0.022},
        "normal": {"speed": 6.0, "ghost_len": GHOST_ESCAPE_M, "grab": 0.70, "lunge_cd": 1.40, "lunge_v": 2.4,
                   "floor": 0.86, "follow": 0.985, "stalk": 190, "catch": 0.35, "creep": 0.026},
        "hard":   {"speed": 6.0, "ghost_len": 2500, "grab": 0.95, "lunge_cd": 1.10, "lunge_v": 3.0,
                   "floor": 0.90, "follow": 1.000, "stalk": 170, "catch": 0.42, "creep": 0.030},
    },
    # سباق الوقت (لعربية المرجع): t_start = الوقت الأول، t_cp = وقت نقطة التفتيش، t_crash = خصم الخبطة (ثواني)
    "trial": {
        "easy":   {"speed": 6.0, "t_start": 22, "t_cp": 6.5, "t_crash": 2},
        "normal": {"speed": 6.0, "t_start": TRIAL_START_S, "t_cp": TRIAL_CP_S, "t_crash": TRIAL_CRASH_S},
        "hard":   {"speed": 6.0, "t_start": 17, "t_cp": 4.5, "t_crash": 4},
    },
}


def diff_params(mode, d):
    p = dict(DIFF_COMMON[d])
    p.update(DIFF_MODE[mode][d])
    return p


def best_key_for(mode, d):
    k = BEST_KEY[mode]
    return k if d == "normal" else f"{k}_{d}"


def time_key_for(d):
    return "best_time" if d == "normal" else f"best_time_{d}"


# هدف كل ليفل في الطورين المفتوحين (كلاسيك / شرطة): وصّل للمسافة دي (بالمتر) يتفتح الليفل اللي بعده واللعب يكمّل عادي.
# باقي الأطوار: Race = خلّص في أول مركزين، Ghost = اهرب من الأشباح، Trial = خلّص قبل ما الوقت يخلص.
LEVEL_GOALS = {"classic": (1500, 2200, 3000), "police": (1200, 1800, 2400)}
LEVEL_HINTS = {"race": "FINISH IN THE TOP 2", "ghost": "ESCAPE THE GHOSTS", "trial": "FINISH BEFORE TIME UP"}

# ---- التحكم القابل للتغيير: كل فعل له مفتاحين (أساسي + بديل)
ACTIONS = [("left", "STEER LEFT"), ("right", "STEER RIGHT"), ("up", "ACCELERATE"),
           ("down", "BRAKE"), ("nitro", "NITRO"), ("pause", "PAUSE")]
DEFAULT_KEYS = {"left": [pygame.K_LEFT, pygame.K_a], "right": [pygame.K_RIGHT, pygame.K_d],
                "up": [pygame.K_UP, pygame.K_w], "down": [pygame.K_DOWN, pygame.K_s],
                "nitro": [pygame.K_SPACE, None], "pause": [pygame.K_p, None]}
# مفاتيح محجوزة للقوائم والاختصارات (مينفعش تتعيّن للتحكم)
KEY_MOVES = {pygame.K_UP: (0, -1), pygame.K_w: (0, -1), pygame.K_DOWN: (0, 1), pygame.K_s: (0, 1),
             pygame.K_LEFT: (-1, 0), pygame.K_a: (-1, 0), pygame.K_RIGHT: (1, 0), pygame.K_d: (1, 0)}
NUM_KEYS = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5]
RESERVED_KEYS = {pygame.K_ESCAPE, pygame.K_F11, pygame.K_f, pygame.K_t, pygame.K_y, pygame.K_l, pygame.K_o, pygame.K_m,
                 pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_TAB, pygame.K_BACKSPACE, pygame.K_DELETE}
KEY_SYMBOLS = {pygame.K_LEFT: "←", pygame.K_RIGHT: "→", pygame.K_UP: "↑", pygame.K_DOWN: "↓", pygame.K_SPACE: "SPACE"}
GFX_HELP = ["Game language: English / العربية  (also L in the menu)",
            "Switch between fullscreen and a window",
            "LOW = smoothest.  HIGH = glow, haze, color grading, speed blur",
            "Morning / Sunset / Evening  (also T in game)",
            "Auto follows the theme.  On / Off forces it  (also Y)",
            "Camera shake on crashes  (HIGH effects only)",
            "Show the frames-per-second counter",
            "Cinematic look: letterbox, film grain, color grade, wide-tracked titles"]


AUD_HELP = ["Master switch for all game sound  (also M anywhere)",
            "Overall volume - affects everything",
            "Menu-theme and in-race music (it gets more intense as you speed up)",
            "Crashes, pickups, nitro, horns, warnings and results",
            "Engine, turbo, gear shifts and nitro roar",
            "Wind, road, rain, tires, sirens, helicopter and ghosts",
            "Clicks and swishes in menus",
            "Press ENTER to hear a quick sample of the current mix"]


def key_label(k):
    if k is None:
        return "---"
    if k in KEY_SYMBOLS:
        return KEY_SYMBOLS[k]
    return (pygame.key.name(k) or "?").upper()[:10]
# (الاسم، اللون، شكل السيارة، مستوى المهارة)
RACERS = [("RAZOR", (225, 55, 55), "sport", 1.22),
          ("VIPER", (70, 200, 95), "muscle", 1.28),
          ("NOVA", (155, 95, 235), "super", 1.34)]
CAR_PAD = 7
# الصوت: كل إعداداته في قسم "الصوت (Audio System)" (AUDIO_ENABLED / BUS_DEFAULT ...) وكمان من SETTINGS > AUDIO داخل اللعبة
SHOW_POPUPS = False             # الكتابة الطايرة جوا اللعبة (NEAR MISS / PIT / DRIFT ...). غيّرها لـ True لو عايزها ترجع
# مستويات الكومبو: (الاسم، اللون، بونص نقط) - بتدّي نيترو وسلو-موشن خفيف عند الوصول
COMBO_TIERS = {3: ("NICE", (255, 220, 90), 30), 6: ("GREAT", (255, 160, 60), 80),
               10: ("INSANE", (255, 90, 90), 200), 15: ("LEGENDARY", (200, 120, 255), 400),
               20: ("UNSTOPPABLE", (120, 255, 220), 800)}
# نصايح بتتبدّل في شاشة الترحيب والقائمة الرئيسية
TIPS = ("Hold SPACE while steering at speed to drift and chain your combo",
        "Slipstream behind traffic to charge your nitro for free",
        "Oil and cones slow the cops - lead them through your obstacles",
        "A cop that backs off beside you is about to PIT - steer away",
        "Ghosts predict your steering - change lane early, not late",
        "A shield wrecks cops and repels the ghost car",
        "Pull out of a rival's slipstream for a SLINGSHOT pass",
        "Finish side missions back to back to build a reward chain",
        "Near misses at high speed build your combo multiplier",
        "Rain cuts grip - brake earlier and steer gently")
# مهام جانبية: (الإحصائية، النص، الهدف الأساسي، الأطوار المسموحة، نوع العدّاد add/max)
MISSION_POOL = [
    ("near", "NEAR MISS x{}", 5, None, "add"),
    ("drift", "DRIFT {} TIMES", 2, None, "add"),
    ("coins", "COLLECT {} COINS", 8, None, "add"),
    ("combo", "REACH COMBO x{}", 5, None, "max"),
    ("passes", "PASS {} CARS", 12, None, "add"),
    ("npass", "NITRO PASS x{}", 3, None, "add"),
    ("cops", "WRECK {} COPS", 2, ("police",), "add"),
    ("pit", "DODGE {} PIT MOVES", 2, ("police",), "add"),
    ("close", "ESCAPE {} CLOSE CALL", 1, ("police", "ghost"), "add"),
    ("lunge", "SURVIVE {} LUNGES", 2, ("ghost",), "add"),
    ("sling", "SLINGSHOT PASS x{}", 1, ("race",), "add"),
    ("over", "OVERTAKE {} RIVALS", 2, ("race",), "add"),
]
BASE_DIR = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))
VERSION = "1.0.0"
APP_ID = "DriftX8"


def _user_data_dir():
    """مجلد بيانات المستخدم (بيشتغل حتى لو اللعبة متثبتة في مكان للقراءة فقط زي Program Files)."""
    if os.environ.get("ANDROID_PRIVATE"):
        base = os.environ["ANDROID_PRIVATE"]
    elif sys.platform.startswith("win"):
        base = os.environ.get("APPDATA") or os.path.expanduser("~")
    elif sys.platform == "darwin":
        base = os.path.expanduser("~/Library/Application Support")
    else:
        base = os.environ.get("XDG_DATA_HOME") or os.path.expanduser("~/.local/share")
    path = os.path.join(base, APP_ID)
    try:
        os.makedirs(path, exist_ok=True)
        probe = os.path.join(path, ".w")
        with open(probe, "w") as f:
            f.write("1")
        os.remove(probe)
        return path
    except OSError:
        return BASE_DIR


_USER_DIR = _user_data_dir()
SAVE_FILE = os.path.join(_USER_DIR, "drift_x8_save.json")
if not os.path.exists(SAVE_FILE):
    # نقل أي حفظ قديم (من أسماء اللعبة السابقة) مرة واحدة عشان اللاعب ما يخسرش تقدّمه
    for _old in (os.path.join(os.path.dirname(_USER_DIR), "TurboRacer3", "turbo_save.json"),
                 os.path.join(BASE_DIR, "turbo_save.json")):
        if os.path.exists(_old):
            try:
                import shutil
                shutil.copy2(_old, SAVE_FILE)
                break
            except OSError:
                pass
DEVELOPER = "ABDLRHMAN WALEED"

# ============================================================ اللغة (English / العربية)
# pygame مبيعرفش يشكّل الحروف العربية ولا يكتب من اليمين للشمال، فالمحرك ده بيعمل الاتنين بنفسه من غير مكتبات خارجية:
#   ar_text(s): بيترجم النص (لو اللغة عربي) ثم بيوصّل الحروف ويرتّبها للعرض.
LANG = "en"
LANGS = ("en", "ar")

_AR_FORMS = {   # (منفصل، آخر، أول، وسط)
    "ء": ("\uFE80", None, None, None), "آ": ("\uFE81", "\uFE82", None, None), "أ": ("\uFE83", "\uFE84", None, None),
    "ؤ": ("\uFE85", "\uFE86", None, None), "إ": ("\uFE87", "\uFE88", None, None),
    "ئ": ("\uFE89", "\uFE8A", "\uFE8B", "\uFE8C"), "ا": ("\uFE8D", "\uFE8E", None, None),
    "ب": ("\uFE8F", "\uFE90", "\uFE91", "\uFE92"), "ة": ("\uFE93", "\uFE94", None, None),
    "ت": ("\uFE95", "\uFE96", "\uFE97", "\uFE98"), "ث": ("\uFE99", "\uFE9A", "\uFE9B", "\uFE9C"),
    "ج": ("\uFE9D", "\uFE9E", "\uFE9F", "\uFEA0"), "ح": ("\uFEA1", "\uFEA2", "\uFEA3", "\uFEA4"),
    "خ": ("\uFEA5", "\uFEA6", "\uFEA7", "\uFEA8"), "د": ("\uFEA9", "\uFEAA", None, None),
    "ذ": ("\uFEAB", "\uFEAC", None, None), "ر": ("\uFEAD", "\uFEAE", None, None), "ز": ("\uFEAF", "\uFEB0", None, None),
    "س": ("\uFEB1", "\uFEB2", "\uFEB3", "\uFEB4"), "ش": ("\uFEB5", "\uFEB6", "\uFEB7", "\uFEB8"),
    "ص": ("\uFEB9", "\uFEBA", "\uFEBB", "\uFEBC"), "ض": ("\uFEBD", "\uFEBE", "\uFEBF", "\uFEC0"),
    "ط": ("\uFEC1", "\uFEC2", "\uFEC3", "\uFEC4"), "ظ": ("\uFEC5", "\uFEC6", "\uFEC7", "\uFEC8"),
    "ع": ("\uFEC9", "\uFECA", "\uFECB", "\uFECC"), "غ": ("\uFECD", "\uFECE", "\uFECF", "\uFED0"),
    "ف": ("\uFED1", "\uFED2", "\uFED3", "\uFED4"), "ق": ("\uFED5", "\uFED6", "\uFED7", "\uFED8"),
    "ك": ("\uFED9", "\uFEDA", "\uFEDB", "\uFEDC"), "ل": ("\uFEDD", "\uFEDE", "\uFEDF", "\uFEE0"),
    "م": ("\uFEE1", "\uFEE2", "\uFEE3", "\uFEE4"), "ن": ("\uFEE5", "\uFEE6", "\uFEE7", "\uFEE8"),
    "ه": ("\uFEE9", "\uFEEA", "\uFEEB", "\uFEEC"), "و": ("\uFEED", "\uFEEE", None, None),
    "ى": ("\uFEEF", "\uFEF0", None, None), "ي": ("\uFEF1", "\uFEF2", "\uFEF3", "\uFEF4"),
}
_LAM_ALEF = {"آ": ("\uFEF5", "\uFEF6"), "أ": ("\uFEF7", "\uFEF8"), "إ": ("\uFEF9", "\uFEFA"), "ا": ("\uFEFB", "\uFEFC")}
_MIRROR = str.maketrans("()[]{}<>‹›«»", ")(][}{><›‹»«")


def _is_ar(ch):
    return "\u0600" <= ch <= "\u06FF" or "\uFB50" <= ch <= "\uFEFF"


def has_arabic(s):
    return any(_is_ar(c) for c in s)


def _ar_shape(run):
    """بيوصّل الحروف (أول/وسط/آخر/منفصل) + لام-ألف. الإدخال بالترتيب المنطقي."""
    out, n, i = [], len(run), 0
    while i < n:
        c = run[i]
        f = _AR_FORMS.get(c)
        if f is None:
            out.append(c)
            i += 1
            continue
        pf = _AR_FORMS.get(run[i - 1]) if i > 0 else None
        joined_prev = pf is not None and pf[2] is not None
        if c == "ل" and i + 1 < n and run[i + 1] in _LAM_ALEF:
            iso, fin = _LAM_ALEF[run[i + 1]]
            out.append(fin if joined_prev else iso)
            i += 2
            continue
        nf = _AR_FORMS.get(run[i + 1]) if i + 1 < n else None
        joined_next = f[2] is not None and nf is not None and nf[1] is not None
        if joined_prev and joined_next and f[3]:
            out.append(f[3])
        elif joined_prev and f[1]:
            out.append(f[1])
        elif joined_next and f[2]:
            out.append(f[2])
        else:
            out.append(f[0])
        i += 1
    return "".join(out)


_TOK = re.compile(r"[+\-x×]?\d+(?:[.,:/]\d+)*%?|[A-Za-z][A-Za-z0-9._']*|[\u0600-\u06FF]+")


def _ar_visual(s):
    """ترتيب العرض (RTL) للنص المختلط: عربي + أرقام + إنجليزي."""
    forced = s.startswith("\u200f")      # علامة RLM = إجبار اتجاه الفقرة يمين-شمال
    if forced:
        s = s[1:]
    toks, pos = [], 0
    for m in _TOK.finditer(s):
        if m.start() > pos:
            toks.append(["N", s[pos:m.start()]])
        t = m.group(0)
        toks.append(["R" if _is_ar(t[0]) else "L", t])
        pos = m.end()
    if pos < len(s):
        toks.append(["N", s[pos:]])
    base = "R" if forced else "L"
    for c, t in ([] if forced else toks):  # أول حرف قوي (حرف مش رقم) بيحدد اتجاه الفقرة
        if c == "R" or (c == "L" and t[0].isalpha()):
            base = c
            break
    for i, tk in enumerate(toks):          # المحايد بياخد اتجاه اللي حواليه لو متفقين وإلا اتجاه الفقرة
        if tk[0] == "N":
            p = next((toks[j][0] for j in range(i - 1, -1, -1) if toks[j][0] != "N"), None)
            q = next((toks[j][0] for j in range(i + 1, len(toks)) if toks[j][0] != "N"), None)
            if p == q and p == "R":
                tk[0] = "R"
            elif p == q and p == "L" and re.fullmatch(r"[ /,.:\-]{1,3}", tk[1]) and "  " not in tk[1]:
                tk[0] = "L"                # فاصل بسيط بين رقمين/كلمتين إنجليزي (1 / 3) بيفضل مع بعضه
            else:
                tk[0] = base
    runs = []
    for c, t in toks:
        if runs and runs[-1][0] == c:
            runs[-1][1] += t
        else:
            runs.append([c, t])
    if base == "R":
        runs.reverse()
    out = []
    for c, t in runs:
        out.append(_ar_shape(t)[::-1].translate(_MIRROR) if c == "R" else t)
    return "".join(out)


AR_TEXT = {
    # ---- الأطوار
    "CLASSIC": "كلاسيك", "POLICE CHASE": "مطاردة الشرطة", "RACE vs AI": "سباق ضد الكمبيوتر",
    "GHOST ESCAPE": "الهروب من الأشباح", "TIME TRIAL": "سباق ضد الوقت",
    "Dodge traffic and go the distance": "تجنب السيارات واقطع أطول مسافة ممكنة",
    "Cops, chopper, roadblocks - don't get BUSTED!": "شرطة وطائرة وحواجز طرق - لا تدعهم يقبضون عليك!",
    "Beat 3 rivals: boost pads, drafting, checkpoints": "تغلب على 3 منافسين: منصات نيترو وسحب هوائي ونقاط تفتيش",
    "Haunted road. The ghosts lunge from the dark": "طريق مسكون. الأشباح تهاجمك من الظلام",
    "Beat the clock! Checkpoints add time": "اسبق الوقت! كل نقطة تفتيش تمنحك وقتا إضافيا",
    "EASY": "سهل", "NORMAL": "عادي", "HARD": "صعب",
    "FINISH IN THE TOP 2": "أكمل السباق في أول مركزين",
    "ESCAPE THE GHOSTS": "اهرب من الأشباح", "FINISH BEFORE TIME UP": "أكمل السباق قبل انتهاء الوقت",
    # ---- التحكم والإعدادات
    "STEER LEFT": "انعطاف يسارا", "STEER RIGHT": "انعطاف يمينا", "ACCELERATE": "تسريع", "BRAKE": "فرامل",
    "NITRO": "نيترو", "PAUSE": "إيقاف مؤقت", "PAUSED": "إيقاف مؤقت",
    "Switch between fullscreen and a window": "التبديل بين ملء الشاشة والنافذة",
    "LOW = smoothest.  HIGH = glow, haze, color grading, speed blur": "منخفض = أنعم أداء.  عالي = توهج وضباب وتدرج لوني وتمويه السرعة",
    "Morning / Sunset / Evening  (also T in game)": "صباح / غروب / مساء  (أو T أثناء اللعب)",
    "Auto follows the theme.  On / Off forces it  (also Y)": "تلقائي حسب الأجواء.  تشغيل / إيقاف للفرض  (أو Y)",
    "Camera shake on crashes  (HIGH effects only)": "اهتزاز الكاميرا عند التصادم  (مع المؤثرات العالية فقط)",
    "Show the frames-per-second counter": "إظهار عداد الإطارات في الثانية",
    "Cinematic look: letterbox, film grain, color grade, wide-tracked titles": "المظهر السينمائي: أشرطة سوداء وحبيبات فيلم وتدرج لوني وعناوين متباعدة",
    "Display": "نمط العرض", "FULLSCREEN": "ملء الشاشة", "WINDOWED": "نافذة", "Effects": "المؤثرات",
    "LOW (smooth)": "منخفض (سلس)", "HIGH (full)": "عالي (كامل)", "Time of day": "وقت اليوم",
    "MORNING": "صباح", "SUNSET": "غروب", "EVENING": "مساء", "Rain": "المطر", "RAIN": "المطر",
    "AUTO": "تلقائي", "ON": "تشغيل", "OFF": "إيقاف", "Screen shake": "اهتزاز الشاشة",
    "Show FPS": "عرض معدل الإطارات", "Cinematic look": "المظهر السينمائي", "GRAPHICS": "الرسومات", "CONTROLS": "التحكم",
    "That key is reserved - pick another": "هذا المفتاح محجوز - اختر مفتاحا آخر",
    "That key is the main key of another action": "هذا المفتاح هو المفتاح الأساسي لإجراء آخر",
    "Controls reset to defaults": "تمت إعادة التحكم إلى الإعدادات الافتراضية",
    "PRESS A KEY": "اضغط على مفتاح", "RESET TO DEFAULTS": "استعادة الإعدادات الافتراضية",
    "1st column = main key, 2nd = alternative": "العمود الأول = المفتاح الأساسي، والثاني = البديل",
    "SETTINGS": "الإعدادات", "CHANGE": "تغيير", "REBIND": "تعيين مفتاح", "CLEAR ALT": "مسح البديل",
    "No Arabic font found on this system": "لا يوجد خط عربي على هذا الجهاز",
    # ---- القوائم
    "PLAY": "ابدأ اللعب", "GARAGE": "الجراج", "QUIT": "خروج", "PRESS AGAIN TO QUIT": "اضغط مرة أخرى للخروج",
    "MENU": "القائمة", "SELECT MODE": "اختيار الطور", "LAST PLAYED": "آخر طور", "NEW": "جديد",
    "LEVELS OPEN": "مستويات مفتوحة", "QUICK": "سريع", "BACK": "رجوع", "‹  BACK": "‹  رجوع",
    "Progress and best scores are saved separately for each mode": "يتم حفظ التقدم وأفضل النتائج لكل طور على حدة",
    "TOTAL CLEARED": "إجمالي المستويات المجتازة", "CURRENT:": "الحالي:", "CLEARED": "تم الاجتياز", "LOCKED": "مغلق",
    "UNLOCKS LEVEL": "يفتح المستوى", "FINAL LEVEL:": "المستوى الأخير:", "IN LEVEL": "في المستوى",
    "START RACE": "ابدأ السباق", "START": "ابدأ", "MODE": "الطور", "LEVEL": "المستوى", "DRIVER": "السائق",
    "CAR": "السيارة", "CAR TAB": "السيارة", "NEXT": "التالي", "SAVE & BACK": "حفظ ورجوع",
    "NEXT:  CHOOSE CAR  ›": "التالي: اختيار السيارة  ›", "Click a portrait   •   ← → to browse": "انقر على صورة   •   ← → للتصفح",
    "← → switch mode      G open garage": "← → تغيير الطور      G فتح الجراج",
    "OWNED": "مملوكة", "PRICE": "السعر", "PAINT": "اللون", "PAINT:": "اللون:", "BUY": "شراء", "EQUIP": "تجهيز",
    "EQUIP  &  BACK": "تجهيز ورجوع", "BUY  -": "شراء  -", "Speed": "السرعة", "Handling": "الثبات", "Economy": "الاقتصاد",
    "Armor": "الدرع", "MOVE": "تنقل", "SELECT": "تحديد", "COINS": "العملات",
    "WELCOME TO THE GAME OF": "أهلا بك في لعبة",
    "WELCOME, NEW DRIVER!": "أهلا بالسائق الجديد!", "PRESS ENTER OR CLICK": "اضغط ENTER أو انقر للبدء",
    "← →  STEER     ↑  GAS     ↓  BRAKE     SPACE  NITRO": "← →  توجيه     ↑  تسريع     ↓  فرامل     SPACE  نيترو",
    "Dodge traffic, collect coins and unlock new levels": "تجنب السيارات واجمع العملات وافتح مستويات جديدة",
    "GOOD MORNING": "صباح الخير", "GOOD AFTERNOON": "طاب يومك", "GOOD EVENING": "مساء الخير", "NIGHT DRIVE": "قيادة ليلية",
    "DEVELOPED BY": "تطوير", "TIP:": "نصيحة:", "CARS": "السيارات", "MISSIONS": "المهام",
    "DRIFT X8": "DRIFT X8",
    "ABDLRHMAN WALEED  PRESENTS": "\u200fABDLRHMAN WALEED  يقدم لكم",
    # ---- نصايح
    "Hold SPACE while steering at speed to drift and chain your combo": "اضغط SPACE أثناء الانعطاف بسرعة لتنفيذ درفت وزيادة الكومبو",
    "Slipstream behind traffic to charge your nitro for free": "اتبع السيارات من قريب لتشحن النيترو مجانا",
    "Oil and cones slow the cops - lead them through your obstacles": "الزيت والأقماع تبطئ الشرطة - اجذبهم نحوها",
    "A cop that backs off beside you is about to PIT - steer away": "شرطي يبتعد عنك من الجانب يوشك على صدمك - ابتعد فورا",
    "Ghosts predict your steering - change lane early, not late": "الأشباح تتوقع اتجاهك - غير المسار مبكرا وليس متأخرا",
    "A shield wrecks cops and repels the ghost car": "الدرع يحطم سيارات الشرطة ويصد سيارة الأشباح",
    "Pull out of a rival's slipstream for a SLINGSHOT pass": "اخرج من سحب المنافس لتتجاوزه بالمقلاع",
    "Finish side missions back to back to build a reward chain": "أنجز المهام الجانبية تباعا لبناء سلسلة مكافآت",
    "Near misses at high speed build your combo multiplier": "النجاة بالشعرة بسرعة عالية ترفع مضاعف الكومبو",
    "Rain cuts grip - brake earlier and steer gently": "المطر يقلل التماسك - افرمل مبكرا وقد بهدوء",
    # ---- الليفلات
    "Light traffic, +1 life, saves fuel": "حركة مرور خفيفة، +1 روح، استهلاك وقود أقل",
    "Standard traffic and fuel": "حركة مرور واستهلاك وقود عاديان",
    "Dense traffic, -1 life, thirsty engine": "حركة مرور كثيفة، -1 روح، استهلاك وقود أعلى",
    "Slower rivals, more boost pads": "منافسون أبطأ ومنصات نيترو أكثر",
    "Standard rivals and boost pads": "منافسون ومنصات نيترو بمستوى عادي",
    "Sharper rivals, fewer boost pads": "منافسون أقوى ومنصات نيترو أقل",
    "very slow ghosts": "أشباح بطيئة جدا", "slow ghosts": "أشباح بطيئة", "standard ghosts": "أشباح عادية",
    "very slow BUSTED meter": "عداد القبض بطيء جدا", "slow BUSTED meter": "عداد القبض بطيء", "standard chase": "مطاردة عادية",
    "BEST TIME": "أفضل وقت", "BEST": "الأفضل", "Best:": "الأفضل:", "NO BEST TIME YET": "لا يوجد أفضل وقت بعد",
    "CAR ALREADY OWNED": "السيارة مملوكة بالفعل", "LOCKED - BUY WITH COINS": "مغلقة - اشترها بالعملات",
    "LOCKED - PRESS B OR CLICK BUY": "مغلقة - اضغط B أو انقر على شراء",
    "CLEAR CLASSIC LEVEL 1": "أكمل المستوى 1 في الكلاسيك", "FINISH TOP 2 IN A RACE": "احتل أحد أول مركزين في سباق",
    "FINISH A TIME TRIAL": "أكمل سباق ضد الوقت",
    # ---- السيارات والسواقين والألوان
    "Street": "ستريت", "City": "المدينة", "Racer": "ريسر", "Muscle": "ماسل", "Explorer": "إكسبلورر", "Hyper": "هايبر",
    "Rally X": "رالي X", "Drift GT": "درفت GT", "Phantom": "فانتوم", "Volt GT": "فولت GT",
    "Balanced all-rounder": "متوازنة الأداء", "Agile and very efficient": "رشيقة وموفرة للوقود",
    "Fast and nimble coupe": "كوبيه سريعة وسهلة المناورة", "Raw power, heavy steering": "قوة خام وتوجيه ثقيل",
    "Tough: starts with 4 lives": "متينة: تبدأ بأربعة أرواح", "Insanely fast, but fragile": "سريعة للغاية لكنها هشة",
    "All-terrain rally car": "سيارة رالي لجميع التضاريس", "Precision drift machine": "آلة درفت دقيقة",
    "Night hunter built for escape": "صائد ليلي مصمم للهروب", "Electric boost and sharp handling": "دفعة كهربائية وتحكم دقيق",
    "Nova": "نوفا", "Beta": "بيتا", "Ghost": "جوست", "Abdo": "عبده", "Venom": "فينوم",
    "Fearless drift queen": "ملكة الدرفت الجريئة", "Wild rookie who loves nitro": "مبتدئ جامح يعشق النيترو",
    "Calm and steady veteran": "محترف هادئ وثابت", "Living road legend": "أسطورة الطريق الحية",
    "Cool-headed street racer": "متسابق شوارع هادئ الأعصاب", "Ruthless and fearless": "لا يعرف الرحمة ولا الخوف",
    "Red": "أحمر", "Blue": "أزرق", "Yellow": "أصفر", "Green": "أخضر", "Orange": "برتقالي", "White": "أبيض",
    "Black": "أسود", "Purple": "بنفسجي", "Cyan": "سماوي", "Pink": "وردي", "SEDAN": "سيدان", "SPORT": "سبورت",
    "SUPER": "سوبر", "RALLY": "رالي", "DRIFT": "درفت", "STEALTH": "شبحية", "ELECTRIC": "كهربائية", "GT": "GT",
    "TOURING": "سياحية", "FORMULA": "فورمولا", "STOCK": "ستوك", "BAJA": "باجا", "LMP": "LMP", "WRC": "WRC",
    "DRIFTER": "درفتر", "FORMULA E": "فورمولا إي",
    # ---- أثناء اللعب (HUD)
    "SCORE": "النقاط", "COMBO": "كومبو", "LOW FUEL!": "الوقود منخفض!", "FUEL": "الوقود", "km/h": "كم/س",
    "MISSION COMPLETE!": "اكتملت المهمة!", "CHAIN": "سلسلة", "SLIPSTREAM": "سحب هوائي", "BUSTED": "القبض",
    "BUSTED!": "تم القبض عليك!", "COP ON YOU!": "الشرطة خلفك مباشرة!", "COPS DOWN!": "تم تحطيم الشرطة!",
    "THE GHOSTS": "الأشباح", "THEY GOT YOU!": "أمسكوا بك!", "TIME LEFT": "الوقت المتبقي", "POSITION": "المركز",
    "LEVEL CLEARED": "تم اجتياز المستوى", "LEVEL CLEARED!": "تم اجتياز المستوى!",
    "KEEP GOING FOR A HIGH SCORE": "واصل لتحطيم رقمك القياسي", "GO!": "انطلق!",
    "GHOST CAR": "سيارة الأشباح", "GRAB": "الإمساك", "COPS WRECKED": "سيارات شرطة محطمة",
    "WANTED LV": "مستوى المطلوب", "CHECKPOINT": "نقطة تفتيش", "FINAL STRETCH!": "الجولة الأخيرة!",
    "NEAR MISS": "نجاة بالشعرة", "NEAR MISSES": "مرات النجاة بالشعرة", "BEST COMBO": "أفضل كومبو",
    "RUN DETAILS": "تفاصيل الجولة", "LIVES": "الأرواح", "SEC": "ث", "RESUME": "استئناف",
    "RESTART": "إعادة التشغيل", "QUIT TO MENU": "الخروج إلى القائمة", "NEXT LEVEL": "المستوى التالي",
    "ICY ROAD - LESS GRIP!": "طريق جليدي - تماسك أقل!", "WET ROAD - LESS GRIP!": "طريق مبلل - تماسك أقل!",
    "GRIP BACK": "عاد التماسك", "ESCAPE THE POLICE!": "اهرب من الشرطة!",
    # ---- مؤثرات وبانرات
    "PIT!": "صدمة جانبية!", "SPUN OUT!": "فقدت السيطرة!", "PIT DODGED!": "تجنبت الصدمة الجانبية!",
    "CLOSE CALL": "موقف حرج", "LUNGE SURVIVED!": "نجوت من الهجمة!", "GHOSTS REPELLED!": "تم صد الأشباح!",
    "SOUL SAVED": "نجت الروح", "ESCAPED!": "نجوت!", "You outran the ghosts - sunrise is coming": "تفوقت على الأشباح - الشروق قادم",
    "TAKEN!": "تم الإمساك بك!", "The ghosts dragged you into their car...": "سحبتك الأشباح إلى سيارتها...",
    "OVERTAKE!": "تجاوز!", "OVERTAKE": "تجاوز", "SLINGSHOT!": "مقلاع!", "SLINGSHOT": "مقلاع", "TIME UP!": "انتهى الوقت!",
    "FINISHED!": "أنهيت السباق!", "YOU WON!": "فزت!", "2ND PLACE": "المركز الثاني", "3RD PLACE": "المركز الثالث",
    "4TH PLACE": "المركز الرابع", "GAME OVER": "انتهت اللعبة", "WRECKED!": "تحطمت السيارة!",
    "SCRAPE!": "احتكاك!", "BUMP!": "اصطدام خفيف!", "CRASH!": "حادث!", "SLIP!": "انزلاق!", "BOOST!": "دفعة!",
    "SHIELD!": "درع!", "MAGNET!": "مغناطيس!", "+FUEL": "+وقود", "+NITRO": "+نيترو", "x2 POINTS!": "نقاط x2!",
    "+1 LIFE": "+1 روح", "+LIFE": "+روح", "DRIFT!": "درفت!", "BEEP!": "بيب!", "PIP PIP!": "بيب بيب!",
    "CAIRO": "القاهرة", "ALEXANDRIA": "الإسكندرية", "AIRPORT": "المطار", "SUEZ": "السويس", "GIZA": "الجيزة",
    "ASWAN": "أسوان", "PORT SAID": "بورسعيد", "CHAIN LOST": "انقطعت السلسلة",
    "ROOKIE": "مبتدئ", "STREET RACER": "متسابق شوارع", "PRO DRIVER": "سائق محترف", "ELITE": "نخبة السباق",
    "LEGEND": "أسطورة", "LEVELS": "المستويات", "ENGINE ON.  LIMITS OFF.": "شغل المحرك.  اكسر الحدود.",
    "PRESS ENTER OR CLICK TO START": "اضغط ENTER أو انقر للبدء", "YOUR LEGEND STARTS NOW": "تبدأ أسطورتك الآن",
    "ENG. ABDLRHMAN WALEED  PRESENTS": "المهندس ABDLRHMAN WALEED  يقدم لكم",
    "FINISH": "النهاية", "NICE": "جميل", "GREAT": "رائع", "INSANE": "جنوني", "LEGENDARY": "أسطوري",
    "UNSTOPPABLE": "لا يمكن إيقافه", "+100 bonus": "+100 مكافأة",
    # ---- نهاية الجولة
    "Score:": "النقاط:", "NEW RECORD!": "رقم قياسي جديد!", "Distance:": "المسافة:", "Level:": "المستوى:",
    "Near misses:": "نجاة بالشعرة:", "Cops wrecked:": "سيارات شرطة محطمة:", "Time:": "الوقت:",
    "NEW BEST TIME!": "أفضل وقت جديد!", "Position:": "المركز:", "Progress:": "التقدم:", "Missions:": "المهام:",
    "Best chain:": "أفضل سلسلة:", "Coins earned:": "العملات المكتسبة:", "Time": "الوقت",
    # ---- المهام (عبارات مساعدة)
    "REACH COMBO": "حقق كومبو", "NITRO PASS": "تجاوز بالنيترو", "SLINGSHOT PASS": "تجاوز بالمقلاع",
}


def _pl(n, one, two, few, many):
    n = int(n)
    return one if n == 1 else two if n == 2 else few if 3 <= n <= 10 else many


def _cnt(word, forms):
    return lambda m: f"{word} {m.group(1)} " + _pl(m.group(1), *forms)


# قواعد بالتعبيرات النمطية للنصوص المتغيّرة (بتتطبّق قبل القاموس) - فيها مطابقة العدد مع المعدود (مرة / مرتين / مرات)
_AR_RULES = [
    (r"DRIFT (\d+) TIMES", _cnt("درفت", ("مرة", "مرتين", "مرات", "مرة"))),
    (r"COLLECT (\d+) COINS", _cnt("اجمع", ("عملة", "عملتين", "عملات", "عملة"))),
    (r"PASS (\d+) CARS", _cnt("تجاوز", ("سيارة", "سيارتين", "سيارات", "سيارة"))),
    (r"WRECK (\d+) COPS", _cnt("حطم", ("سيارة شرطة", "سيارتي شرطة", "سيارات شرطة", "سيارة شرطة"))),
    (r"DODGE (\d+) PIT MOVES", _cnt("تجنب", ("صدمة جانبية", "صدمتين جانبيتين", "صدمات جانبية", "صدمة جانبية"))),
    (r"ESCAPE (\d+) CLOSE CALL", _cnt("انج من", ("موقف حرج", "موقفين حرجين", "مواقف حرجة", "موقف حرج"))),
    (r"SURVIVE (\d+) LUNGES", _cnt("اصمد أمام", ("هجمة", "هجمتين", "هجمات", "هجمة"))),
    (r"OVERTAKE (\d+) RIVALS", _cnt("تجاوز", ("منافس", "منافسين", "منافسين", "منافس"))),
    (r"CLEAR IN (\d+) m", r"المتبقي: \1 م"), (r"COP (\d+) m BEHIND", r"الشرطي خلفك بمسافة \1 م"),
    (r"GHOST CAR (\d+) m BEHIND", r"سيارة الأشباح خلفك بمسافة \1 م"),
    (r"ESCAPE IN (\d+) m", r"المتبقي للهروب: \1 م"), (r"(\d+) m TO GO", r"متبقي \1 م"),
    (r"FIRST TO (\d+) m WINS", r"أول من يصل إلى \1 م يفوز"),
    (r"SURVIVE (\d+) m - DON'T GET TAKEN!", r"اصمد \1 م - لا تدعهم يمسكون بك!"),
    (r"REACH (\d+) m BEFORE TIME RUNS OUT", r"الوصول إلى \1 م قبل انتهاء الوقت"),
    (r"REACH (\d+) m", r"الوصول إلى \1 م"),
    (r"^([\d.]+) s start, \+([\d.]+) s per checkpoint, -([\d.]+) s per crash \(scaled to your car\)$",
     r"البداية \1 ث، +\2 ث لكل نقطة تفتيش، -\3 ث لكل حادث (حسب سرعة سيارتك)"),
    (r"You reached (\d+) m of (\d+) m", r"وصلت إلى \1 م من \2 م"),
    (r"Time (\S+)   \|   ([\d.]+) s to spare", r"الوقت \1   |   متبقي \2 ث"),
    (r"(\d+) cops - ", r"سيارات الشرطة: \1 - "), (r"Escape (\d+) m - ", r"الهروب لمسافة \1 م - "),
    (r"NEED (\d+) MORE COINS", r"تحتاج إلى \1 عملة إضافية"),
    (r"LEVEL (\d+) UNLOCKED!?", r"تم فتح المستوى \1"),
    (r"CAR (\d+) / (\d+)", r"السيارة \1 / \2"), (r"DRIVER (\d+) / (\d+)", r"السائق \1 / \2"),
    (r"(\d+) / (\d+) LEVELS OPEN", r"\1 / \2 مستويات مفتوحة"),
    (r"LEVEL (\d+) LOCKED - (.*) IN LEVEL (\d+)", r"المستوى \1 مغلق - \2 في المستوى \3 لفتحه"),
    (r"CHECKPOINT (\d+)/(\d+)", r"نقطة تفتيش \1/\2"),
    (r"OVERTAKE! P(\d+)", r"تجاوز! المركز \1"), (r"COP DOWN \+(\d+)", r"تحطيم شرطي +\1"),
    (r"^WELCOME BACK, (.*)$", r"أهلا بعودتك يا \1"), (r"^WELCOME, ([A-Z .]+)!$", r"أهلا بك يا \1!"),
    (r"\(total (\d+)\)", r"(المجموع: \1)"), (r"UNLOCKS LEVEL (\d+): ", r"يفتح المستوى \1: "),
    (r"([A-Z][A-Z .]+) PURCHASED!", r"تم شراء \1!"),
]
_AR_RULES = [(re.compile(p), r) for p, r in _AR_RULES]
AR_TEXT.update({"AVG": "متوسط", "TOP": "أقصى", "TRIP": "الرحلة", "Top speed": "أقصى سرعة",
                "Avg speed": "متوسط السرعة", "Drive time": "وقت القيادة"})
for _k, _v in {"RANK": "الرتبة", "MAX RANK": "أعلى رتبة", "CAR STATS": "مواصفات السيارة",
               "TIME": "الوقت", "CLEARED": "تم اجتيازه"}.items():
    AR_TEXT.setdefault(_k, _v)
for _k, _v in {"AUDIO": "الصوت", "Sound": "الصوت", "Master volume": "مستوى الصوت العام", "Music": "الموسيقى",
               "Sound effects": "المؤثرات الصوتية", "Engine": "المحرك", "Ambience": "الأجواء", "Menu sounds": "أصوات القوائم",
               "Sound test": "اختبار الصوت", "PRESS ENTER": "اضغط ENTER", "SOUND ON": "الصوت شغّال", "SOUND OFF": "الصوت مكتوم",
               "VOLUME": "الصوت", "MUTE": "كتم",
               "Master switch for all game sound  (also M anywhere)": "مفتاح الصوت الرئيسي للعبة كلها  (وكمان M من أي شاشة)",
               "Overall volume - affects everything": "المستوى العام - بيأثر على كل حاجة",
               "Menu-theme and in-race music (it gets more intense as you speed up)": "موسيقى القوائم والسباق (بتحمّس كل ما تسرّع)",
               "Crashes, pickups, nitro, horns, warnings and results": "التصادمات والعناصر والنيترو والكلاكسات والتنبيهات والنتائج",
               "Engine, turbo, gear shifts and nitro roar": "المحرك والتيربو وتغيير الجيرات وزئير النيترو",
               "Wind, road, rain, tires, sirens, helicopter and ghosts": "الرياح والطريق والمطر والكاوتش والسرينة والهيلوكوبتر والأشباح",
               "Clicks and swishes in menus": "نقرات وأصوات التنقل في القوائم",
               "Press ENTER to hear a quick sample of the current mix": "اضغط ENTER تسمع عينة سريعة من الميكس الحالي"}.items():
    AR_TEXT.setdefault(_k, _v)
AR_TEXT.update({"TAP TO START": "المس الشاشة للبدء"})
_AR_MAP = dict(AR_TEXT)
for _k, _v in AR_TEXT.items():
    if _k.upper() != _k and len(_k) <= 24:
        _AR_MAP.setdefault(_k.upper(), _v)
_AR_RE = re.compile("|".join(
    ("(?<![A-Za-z])" if k[0].isalnum() else "") + re.escape(k) + ("(?![A-Za-z])" if k[-1].isalnum() else "")
    for k in sorted(_AR_MAP, key=len, reverse=True)))
_AR_CACHE = {}


def ar_text(s):
    """النص النهائي اللي بيتعرض: ترجمة (لو العربي مفعّل) + تشكيل واتجاه لأي نص فيه حروف عربية."""
    hit = _AR_CACHE.get((LANG, s))
    if hit is not None:
        return hit
    out = s
    if LANG == "ar" and not has_arabic(s):
        if s in _AR_MAP:
            out = _AR_MAP[s]
        else:
            for rx, rep in _AR_RULES:
                out = rx.sub(rep, out)
            out = _AR_RE.sub(lambda m: _AR_MAP[m.group(0)], out)
            out = re.sub(r"(?<=\d) ?km(?![A-Za-z/])", " كم", out)
            out = re.sub(r"(?<=\d) ?m(?![A-Za-z])", " م", out)
            out = re.sub(r"(?<=\d) ?s(?![A-Za-z])", " ث", out)
    if any("\u0600" <= c <= "\u06FF" for c in out):
        out = _ar_visual(out)
    if len(_AR_CACHE) > 4000:
        _AR_CACHE.clear()
    _AR_CACHE[(LANG, s)] = out
    return out


_AR_FONT_PATH = []


def _find_ar_font():
    if _AR_FONT_PATH:
        return _AR_FONT_PATH[0] or None
    found = ""
    for name in ("tahoma", "arial", "segoeui", "calibri", "dejavusans", "notosansarabic", "notosansarabicui",
                 "notonaskharabic", "geezapro", "arialunicodems", "freesans", "lateef"):
        try:
            p = pygame.font.match_font(name, bold=True)
            if p:
                mt = pygame.font.Font(p, 20).metrics("\uFEE1\uFE8D\uFEDD")
                if mt and all(x is not None for x in mt):
                    found = p
                    break
        except Exception:
            continue
    if not found:
        for p in ("/system/fonts/NotoSansArabic-Regular.ttf", "/system/fonts/NotoSansArabicUI-Regular.ttf",
                  "/system/fonts/NotoNaskhArabic-Regular.ttf", "/system/fonts/DroidSansArabic.ttf",
                  "/system/fonts/Roboto-Regular.ttf"):
            try:
                if os.path.exists(p):
                    mt = pygame.font.Font(p, 20).metrics("\uFEE1\uFE8D\uFEDD")
                    if mt and all(x is not None for x in mt):
                        found = p
                        break
            except Exception:
                continue
    _AR_FONT_PATH.append(found)
    return found or None


def set_lang(code):
    """بيبدّل اللغة ويعيد بناء الخطوط. بيرجّع False لو مفيش خط عربي في الجهاز."""
    global LANG
    path = _find_ar_font() if code == "ar" else None
    if code == "ar" and not path:
        return False
    LANG = code
    _AR_CACHE.clear()
    bump = {"tiny": 2, "small": 2, "font": 1} if path else {}
    for key, size in (("tiny", 14), ("small", 16), ("font", 22), ("mid", 30), ("big", 54), ("huge", 68), ("title", 44)):
        if path:
            FONTS[key] = pygame.font.Font(path, size + bump.get(key, 0))
        else:
            FONTS[key] = pygame.font.SysFont("arial", size, bold=True)
    return True


WHITE = (240, 240, 240)
YELLOW = (250, 210, 40)
RED = (220, 40, 40)
GREEN = (60, 200, 90)
ORANGE = (255, 140, 0)
BLACK = (15, 15, 15)
GRAY = (150, 152, 165)
ASPHALT = (50, 50, 55)

# ألوان الطلاء المتاحة للاعب
PAINTS = [("Red", (205, 35, 45)), ("Blue", (40, 100, 225)), ("Yellow", (245, 196, 35)),
          ("Green", (45, 165, 85)), ("Orange", (245, 120, 28)), ("White", (232, 234, 240)),
          ("Black", (38, 38, 44)), ("Purple", (125, 65, 200)), ("Cyan", (35, 185, 210)),
          ("Pink", (238, 100, 170))]
TRAFFIC_COLORS = [p[1] for p in PAINTS] + [(120, 125, 135), (170, 150, 110)]

# أنواع سيارات اللاعب
PLAYER_CARS = [
    {"name": "Street", "kind": "gt", "speed": 1.30, "handling": 1.00, "fuel": 1.00, "lives": 3,
     "desc": "Balanced all-rounder", "price": 80},
    {"name": "City", "kind": "touring", "speed": 1.23, "handling": 1.15, "fuel": 0.60, "lives": 3,
     "desc": "Agile and very efficient", "price": 100},
    {"name": "Racer", "kind": "formula", "speed": 1.46, "handling": 1.25, "fuel": 1.10, "lives": 3,
     "desc": "Fast and nimble coupe", "price": 0},
    {"name": "Muscle", "kind": "stock", "speed": 1.53, "handling": 0.90, "fuel": 1.30, "lives": 3,
     "desc": "Raw power, heavy steering", "price": 140},
    {"name": "Explorer", "kind": "baja", "speed": 1.23, "handling": 0.90, "fuel": 0.85, "lives": 4,
     "desc": "Tough: starts with 4 lives", "price": 160},
    {"name": "Hyper", "kind": "lmp", "speed": 1.69, "handling": 1.30, "fuel": 1.40, "lives": 2,
     "desc": "Insanely fast, but fragile", "price": 0},
    {"name": "Rally X", "kind": "wrc", "speed": 1.40, "handling": 1.12, "fuel": 1.04, "lives": 4,
     "desc": "All-terrain rally car", "unlock": ("classic", 0), "unlock_text": "CLEAR CLASSIC LEVEL 1", "price": 110},
    {"name": "Drift GT", "kind": "drifter", "speed": 1.51, "handling": 1.42, "fuel": 1.16, "lives": 3,
     "desc": "Precision drift machine", "unlock": ("race", None), "unlock_text": "FINISH TOP 2 IN A RACE", "price": 180},
    {"name": "Phantom", "kind": "stealth", "speed": 1.56, "handling": 1.24, "fuel": 1.28, "lives": 2,
     "desc": "Night hunter built for escape", "unlock": ("ghost", None), "unlock_text": "ESCAPE THE GHOSTS", "price": 250},
    {"name": "Volt GT", "kind": "formula_e", "speed": 1.46, "handling": 1.24, "fuel": 0.68, "lives": 3,
     "desc": "Electric boost and sharp handling", "unlock": ("trial", None), "unlock_text": "FINISH A TIME TRIAL", "price": 220},
]

# شخصيات السائقين (شكل فقط)
DRIVERS = [
    {"name": "Nova", "desc": "Fearless drift queen", "skin": (240, 200, 165), "hair": (92, 56, 34),
     "suit": (125, 65, 200), "helm": (35, 185, 210), "hair_style": "long", "facial": "none", "gear": "goggles",
     "eye": (70, 130, 170), "brow": 0.15, "jaw": 0.92, "blush": True},
    {"name": "Beta", "desc": "Wild rookie who loves nitro", "skin": (246, 214, 184), "hair": (222, 180, 70),
     "suit": (245, 120, 28), "helm": (245, 196, 35), "hair_style": "messy", "facial": "none", "gear": "goggles",
     "eye": (80, 150, 90), "brow": 0.0, "jaw": 0.95},
    {"name": "Ghost", "desc": "Calm and steady veteran", "skin": (214, 170, 135), "hair": (150, 150, 156),
     "suit": (40, 100, 225), "helm": (30, 60, 140), "hair_style": "short", "facial": "beard", "gear": "none",
     "eye": (110, 125, 140), "brow": 0.1, "jaw": 1.05},
    {"name": "Phantom", "desc": "Living road legend", "skin": (116, 74, 46), "hair": (15, 15, 18),
     "suit": (58, 60, 70), "helm": (236, 236, 242), "hair_style": "bald", "facial": "stubble", "gear": "shades",
     "eye": (60, 40, 25), "brow": 0.2, "jaw": 1.08},
    {"name": "Abdo", "desc": "Cool-headed street racer", "skin": (204, 152, 108), "hair": (25, 22, 22),
     "suit": (205, 35, 45), "helm": (235, 235, 240), "hair_style": "slick", "facial": "stubble", "gear": "none",
     "eye": (70, 45, 28), "brow": 0.25, "jaw": 1.02},
    {"name": "Venom", "desc": "Ruthless and fearless", "skin": (186, 144, 118), "hair": (20, 20, 22),
     "suit": (24, 28, 26), "helm": (18, 20, 20), "accent": (70, 230, 100), "helm_accent": (70, 230, 100),
     "hair_style": "short", "facial": "none", "gear": "mask", "mask": (22, 24, 26),
     "eye": (80, 235, 115), "brow": 0.5, "jaw": 1.0, "scar": True},
]

# البيئات: مدينة / صحراء / ثلج / ليل ممطر (تتغير كل مستويين)
GROUNDS = [(46, 132, 52), (214, 184, 120), (225, 235, 245), (34, 112, 44)]
THEME_NAMES = ["City", "Desert", "Snow", "Night Rain"]
# أوقات اليوم (بتتغير بحرف T): صبح -> غروب الشمس -> ليل
TIME_MODES = ("morning", "sunset", "evening")


def body_outline(fi, fy, sy1, sy2, ry, ri):
    """محيط هيكل السيارة (إحداثيات من 0 إلى 1، المقدمة للأعلى)."""
    return [(fi + 0.07, 0.0), (1 - fi - 0.07, 0.0), (1 - fi, 0.02), (1.0, fy), (1.0, sy1), (1.0, sy2),
            (1.0, 1 - ry), (1 - ri, 0.98), (1 - ri - 0.07, 1.0), (ri + 0.07, 1.0), (ri, 0.98),
            (0.0, 1 - ry), (0.0, sy2), (0.0, sy1), (0.0, fy), (fi, 0.02)]


# glass = (بداية الزجاج الأمامي، بداية السقف، نهاية السقف، نهاية الزجاج الخلفي)
# gi    = تضييق الزجاج عند كل حافة
MODELS = {
    "sedan": dict(size=(42, 78), shape=(0.05, 0.10, 0.25, 0.78, 0.12, 0.04), glass=(0.27, 0.40, 0.62, 0.74),
                  gi=(0.10, 0.19, 0.19, 0.12), wheels=(0.18, 0.80), head="round", tail="pair", feats=()),
    "hatch": dict(size=(38, 64), shape=(0.06, 0.12, 0.25, 0.82, 0.08, 0.03), glass=(0.27, 0.41, 0.68, 0.82),
                  gi=(0.10, 0.19, 0.19, 0.12), wheels=(0.20, 0.78), head="round", tail="pair", feats=()),
    "sport": dict(size=(40, 76), shape=(0.12, 0.16, 0.34, 0.74, 0.14, 0.07), glass=(0.31, 0.43, 0.60, 0.72),
                  gi=(0.14, 0.22, 0.22, 0.15), wheels=(0.20, 0.78), head="slit", tail="bar",
                  feats=("vents", "stripe", "spoiler")),
    "muscle": dict(size=(44, 80), shape=(0.03, 0.07, 0.20, 0.80, 0.08, 0.03), glass=(0.33, 0.44, 0.62, 0.73),
                   gi=(0.12, 0.21, 0.21, 0.13), wheels=(0.17, 0.81), head="square", tail="bar",
                   feats=("scoop", "stripe", "spoiler")),
    "suv": dict(size=(46, 84), shape=(0.02, 0.05, 0.15, 0.88, 0.05, 0.02), glass=(0.25, 0.35, 0.74, 0.82),
                gi=(0.09, 0.14, 0.14, 0.10), wheels=(0.17, 0.82), head="square", tail="pair", feats=("rack",)),
    "super": dict(size=(42, 82), shape=(0.16, 0.20, 0.38, 0.72, 0.16, 0.08), glass=(0.35, 0.45, 0.60, 0.70),
                  gi=(0.16, 0.25, 0.25, 0.17), wheels=(0.22, 0.78), head="slit", tail="bar",
                  feats=("vents", "wing")),
    "van": dict(size=(44, 92), shape=(0.03, 0.07, 0.15, 0.92, 0.04, 0.02), glass=(0.14, 0.25, 0.25, 0.25),
                gi=(0.09, 0.14, 0.14, 0.14), wheels=(0.14, 0.84), head="square", tail="pair", feats=("ribs",)),
    "rally": dict(size=(46, 84), shape=(0.04, 0.08, 0.17, 0.86, 0.06, 0.025), glass=(0.25, 0.36, 0.67, 0.79),
                  gi=(0.10, 0.16, 0.16, 0.10), wheels=(0.17, 0.82), head="square", tail="pair", feats=("rack", "stripe", "vents")),
    "drift": dict(size=(42, 78), shape=(0.13, 0.16, 0.34, 0.75, 0.13, 0.06), glass=(0.31, 0.43, 0.60, 0.72),
                  gi=(0.14, 0.22, 0.22, 0.15), wheels=(0.20, 0.78), head="slit", tail="bar", feats=("vents", "stripe", "wing", "spoiler")),
    "phantom": dict(size=(42, 84), shape=(0.12, 0.17, 0.31, 0.78, 0.11, 0.05), glass=(0.30, 0.42, 0.64, 0.76),
                    gi=(0.13, 0.21, 0.21, 0.14), wheels=(0.19, 0.80), head="slit", tail="bar", feats=("vents", "wing")),
    "electric": dict(size=(44, 80), shape=(0.08, 0.10, 0.24, 0.82, 0.08, 0.035), glass=(0.28, 0.39, 0.67, 0.79),
                     gi=(0.10, 0.18, 0.18, 0.11), wheels=(0.18, 0.81), head="slit", tail="bar", feats=("stripe", "ribs")),
    "taxi": dict(size=(42, 78), shape=(0.05, 0.10, 0.25, 0.78, 0.12, 0.04), glass=(0.27, 0.40, 0.62, 0.74),
                 gi=(0.10, 0.19, 0.19, 0.12), wheels=(0.18, 0.80), head="round", tail="pair", feats=("taxi",)),
    "pickup": dict(size=(44, 92)),
    "bus": dict(size=(48, 138)),
    "truck": dict(size=(48, 130)),
    "bike": dict(size=(19, 55)),
}
# ---------------------------------------------------------- عربيات السباق (الجراج)
# كل عربية في الجراج ليها هيكل وليفري وتفاصيل مستقلة (دالة رسم خاصة بيها).
# المقاسات (size) زي القديمة بالظبط عشان الاصطدام والتوازن ما يتغيروش.
RACE_MODELS = {
    "gt": dict(size=(42, 78)), "touring": dict(size=(38, 64)), "formula": dict(size=(40, 76)),
    "stock": dict(size=(44, 80)), "baja": dict(size=(46, 84)), "lmp": dict(size=(42, 82)),
    "wrc": dict(size=(46, 84)), "drifter": dict(size=(42, 78)), "stealth": dict(size=(42, 84)),
    "formula_e": dict(size=(44, 80)),
}

CAR_SIZES = {k: m["size"] for k, m in {**MODELS, **RACE_MODELS}.items()}
FONTS = {}


# ============================================================ أدوات مساعدة
def fmt_time(sec):
    """ثواني -> م:ث.د (دقيقة:ثانية.عُشر)."""
    sec = max(0.0, sec)
    t = int(sec * 10)
    return f"{t // 600}:{(t // 10) % 60:02d}.{t % 10}"


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def tint(col, f):
    """لون مضروب في شدة (بتتقرّب لخطوات ثابتة عشان كاش الهالات ما يكبرش)."""
    f = int(clamp(f, 0.0, 1.0) * 12) / 12
    return (int(col[0] * f), int(col[1] * f), int(col[2] * f))


def ease_out_cubic(x):
    return 1 - (1 - x) ** 3


def ease_out_back(x):
    """حركة بتعدّي الهدف شوية وترجع (تأثير ارتداد)."""
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def shade(c, f):
    return (clamp(int(c[0] * f), 0, 255), clamp(int(c[1] * f), 0, 255), clamp(int(c[2] * f), 0, 255))


def accent_for(c):
    return (20, 20, 24) if (0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]) > 150 else (245, 245, 250)


def setup_layout():
    """يضبط عرض اللعبة على نسبة شاشة الجهاز فتملأ الشاشة كلها بدون أشرطة سوداء."""
    global WIDTH, ROAD_X, ROAD_W, LANES, LANE_W, HUD_L, HUD_R
    try:
        sw, sh = pygame.display.get_desktop_sizes()[0]
    except Exception:
        try:
            info = pygame.display.Info()
            sw, sh = info.current_w, info.current_h
        except Exception:
            sw, sh = WIDTH, HEIGHT
    if sw > 0 and sh > 0:
        WIDTH = int(clamp(HEIGHT * sw / sh, 560, 1800))
    # الشارع ياخد عرض الشاشة كله (ما عدا رصيف صغير على الجنبين) وعدد الحارات بيزيد حسب العرض
    margin = max(128, int(WIDTH * 0.19))      # رصيف على الجنبين (أكبر شوية = شارع أضيق شوية)
    avail = WIDTH - 2 * margin
    LANES = max(4, avail // 96)
    LANE_W = avail // LANES
    ROAD_W = LANE_W * LANES
    ROAD_X = (WIDTH - ROAD_W) // 2
    HUD_L = max(10, ROAD_X - 230)
    HUD_R = min(WIDTH - 10, ROAD_X + ROAD_W + 230)


def lane_center(lane):
    return ROAD_X + lane * LANE_W + LANE_W // 2


def load_save():
    data = {"highscore": 0, "hs_police": 0, "hs_race": 0, "hs_ghost": 0, "hs_trial": 0, "best_time": 0.0,
            "diff": {}, "unlocked": {}, "done": {}, "low_fx": LOW_FX, "shake": True, "show_fps": False, "cinema": True,
            "keys": {a: list(v) for a, v in DEFAULT_KEYS.items()}, "mode": "classic",
            "coins": 0, "car": 2, "paint": 0, "driver": 0, "fullscreen": True,
            "unlocked_cars": [2, 5], "purchased_cars": [], "sound": True, "lang": "en", "vol": dict(BUS_DEFAULT)}
    try:
        with open(SAVE_FILE, encoding="utf-8") as f:
            data.update(json.load(f))
    except (OSError, ValueError, TypeError):
        pass
    try:
        data["car"] = int(data["car"]) % len(PLAYER_CARS)
        data["paint"] = int(data["paint"]) % len(PAINTS)
        data["driver"] = int(data["driver"]) % len(DRIVERS)
    except (ValueError, TypeError):
        data["car"], data["paint"], data["driver"] = 0, 0, 0
    if data.get("mode") not in MODES:
        data["mode"] = "classic"
    if data.get("lang") not in LANGS:
        data["lang"] = "en"
    for base in BEST_KEY.values():                 # أعلى نتيجة لكل طور ولكل مستوى صعوبة
        for sfx in ("", "_easy", "_hard"):
            k = base + sfx
            if not isinstance(data.get(k), int) or isinstance(data.get(k), bool):
                data[k] = 0
    for k in ("best_time", "best_time_easy", "best_time_hard"):
        if not isinstance(data.get(k), (int, float)) or data[k] < 0:
            data[k] = 0.0
    dd = data.get("diff") if isinstance(data.get("diff"), dict) else {}
    data["diff"] = {m: (dd.get(m) if dd.get(m) in DIFFS else "normal") for m in MODES}
    uu = data.get("unlocked") if isinstance(data.get("unlocked"), dict) else {}
    data["unlocked"] = {m: (uu.get(m) if type(uu.get(m)) is int and 1 <= uu.get(m) <= len(DIFFS) else 1) for m in MODES}
    dn = data.get("done") if isinstance(data.get("done"), dict) else {}
    data["done"] = {m: sorted({x for x in (dn.get(m) if isinstance(dn.get(m), list) else [])
                               if type(x) is int and 0 <= x < len(DIFFS)}) for m in MODES}
    for m in MODES:                                 # الليفل المختار لازم يكون مفتوح
        if DIFFS.index(data["diff"][m]) >= data["unlocked"][m]:
            data["diff"][m] = DIFFS[0]
    gfx_version = data.get("gfx_mode_version", 0)
    if type(gfx_version) is not int or gfx_version < 2:
        data["low_fx"] = True
    data["gfx_mode_version"] = 2
    raw_purchased = data.get("purchased_cars", [])
    purchased_cars = {i for i in raw_purchased if type(i) is int and 0 <= i < len(PLAYER_CARS) and i not in (2, 5)} \
        if isinstance(raw_purchased, list) else set()
    data["purchased_cars"] = sorted(purchased_cars)
    unlocked_cars = {2, 5} | purchased_cars
    data["unlocked_cars"] = sorted(unlocked_cars)
    if data["car"] not in unlocked_cars:
        data["car"] = 2
    for k in ("missions_total", "best_chain"):
        if type(data.get(k)) is not int or data[k] < 0:
            data[k] = 0
    data["vol"] = clean_volumes(data.get("vol"))              # مستويات الصوت (٪) لكل قناة
    for k in ("low_fx", "shake", "show_fps", "cinema", "sound"):

        data[k] = bool(data.get(k))
    kk = data.get("keys") if isinstance(data.get("keys"), dict) else {}
    fixed = {}
    for a, dv in DEFAULT_KEYS.items():
        v = kk.get(a)
        ok = isinstance(v, list) and len(v) == 2 and type(v[0]) is int and (v[1] is None or type(v[1]) is int)
        fixed[a] = list(v) if ok else list(dv)
    data["keys"] = fixed
    return data


_DRIVER_CACHE = {}


def draw_driver(surf, cx, cy, r, ch, blink=False):
    """يرسم صورة السائق بشكل واقعي (مع تظليل وإضاءة) ويخزنها لتسريع اللعبة."""
    key = (ch["name"], int(r), bool(blink))
    item = _DRIVER_CACHE.get(key)
    if item is None:
        item = _render_driver(ch, int(r), bool(blink))
        _DRIVER_CACHE[key] = item
    img, ox, oy = item
    surf.blit(img, (int(cx - ox), int(cy - oy)))


def _render_driver_legacy(ch, r, blink):
    S = 4 if r < 30 else 3                       # تنعيم الحواف (supersampling)
    Wr, Hr = int(4.4 * r) + 2, int(5.0 * r) + 2
    W, H = Wr * S, Hr * S
    ox, oy = W / 2, int(1.6 * r) * S
    k = r * S
    skin, hair, helm, suit = ch["skin"], ch["hair"], ch["helm"], ch["suit"]
    acc = ch.get("accent") or accent_for(suit)
    hacc = ch.get("helm_accent") or accent_for(helm)
    eye_col = ch.get("eye", (70, 50, 30))
    hstyle, facial, gear = ch.get("hair_style", "short"), ch.get("facial", "none"), ch.get("gear", "none")
    dark = (20, 20, 26)
    canvas = pygame.Surface((W, H), pygame.SRCALPHA)

    def P(x, y):
        return (ox + x * k, oy + y * k)

    def PL(pts):
        return [P(x, y) for x, y in pts]

    def RC(x, y, w, h):
        return pygame.Rect(int(ox + x * k), int(oy + y * k), max(1, int(w * k)), max(1, int(h * k)))

    def LW(w):
        return max(1, int(w * k))

    def layer(mask_fn, draw_fn):
        m = pygame.Surface((W, H), pygame.SRCALPHA)
        mask_fn(m, (255, 255, 255, 255))
        l = pygame.Surface((W, H), pygame.SRCALPHA)
        draw_fn(l)
        l.blit(m, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        canvas.blit(l, (0, 0))

    # ---------- محيط الوجه (بيضاوي مع فك وذقن)
    jw = ch.get("jaw", 1.0)
    face = []
    for a in range(180, 361, 10):
        face.append((0.92 * math.cos(math.radians(a)), -0.05 + 1.0 * math.sin(math.radians(a))))
    right, left = [], []
    for i in range(1, 14):
        y = i * 1.14 / 13
        f = 1 + (jw - 1) * min(1.0, y / 0.5)
        w = f * 0.92 * max(0.0, 1 - (y / 1.14) ** 2.4) ** 0.5
        right.append((w, y))
        left.append((-w, y))
    face += right + left[::-1]

    def face_mask(m, c):
        pygame.draw.polygon(m, c, PL(face))

    # ---------- الشعر الخلفي الطويل
    if hstyle == "long":
        pygame.draw.ellipse(canvas, shade(hair, 0.7), RC(-1.18, -1.05, 2.36, 3.1))
        pygame.draw.ellipse(canvas, hair, RC(-1.1, -1.0, 2.2, 2.7))

    # ---------- بدلة السباق
    pygame.draw.ellipse(canvas, shade(suit, 0.55), RC(-1.85, 1.12, 3.7, 2.25))
    pygame.draw.ellipse(canvas, suit, RC(-1.8, 1.08, 3.6, 2.2))

    def body_mask(m, c):
        pygame.draw.ellipse(m, c, RC(-1.8, 1.08, 3.6, 2.2))

    def body_light(l):
        pygame.draw.ellipse(l, (255, 255, 255, 42), RC(-1.6, 1.15, 1.9, 1.1))
        pygame.draw.ellipse(l, (0, 0, 0, 80), RC(0.55, 1.5, 1.6, 2.0))
        pygame.draw.ellipse(l, (0, 0, 0, 70), RC(-2.0, 2.6, 4.0, 1.2))
    layer(body_mask, body_light)
    for sx in (-1, 1):                           # خطوط الأكمام
        pygame.draw.line(canvas, acc, P(sx * 1.45, 1.45), P(sx * 1.66, 2.6), LW(0.1))
        pygame.draw.line(canvas, shade(acc, 0.7), P(sx * 1.58, 1.5), P(sx * 1.75, 2.6), LW(0.04))
    pygame.draw.rect(canvas, acc, RC(-1.35, 2.15, 0.42, 0.2), border_radius=LW(0.04))      # شعار
    pygame.draw.rect(canvas, shade(acc, 0.65), RC(-1.35, 2.32, 0.42, 0.03))
    pygame.draw.rect(canvas, shade(suit, 0.5), RC(0.93, 2.15, 0.42, 0.2), border_radius=LW(0.04))
    pygame.draw.line(canvas, shade(suit, 0.5), P(0, 1.5), P(0, 3.3), LW(0.04))             # السحاب
    # أحزمة الأمان
    for sx in (-1, 1):
        pygame.draw.line(canvas, (24, 24, 28), P(sx * 0.85, 1.25), P(sx * 0.1, 2.5), LW(0.3))
        pygame.draw.line(canvas, (70, 70, 78), P(sx * 0.95, 1.25), P(sx * 0.2, 2.5), LW(0.03))
    pygame.draw.rect(canvas, (176, 180, 190), RC(-0.2, 2.38, 0.4, 0.34), border_radius=LW(0.06))
    pygame.draw.rect(canvas, (60, 62, 70), RC(-0.11, 2.46, 0.22, 0.18), border_radius=LW(0.04))

    # ---------- الرقبة
    pygame.draw.rect(canvas, shade(skin, 0.74), RC(-0.42, 0.7, 0.84, 0.85), border_radius=LW(0.2))
    for sx in (-1, 1):                           # ياقة على شكل V
        fl = [(sx * 0.5, 1.02), (sx * 0.12, 1.4), (sx * 0.34, 1.68), (sx * 0.82, 1.32)]
        pygame.draw.polygon(canvas, shade(suit, 0.45), PL(fl))
        pygame.draw.lines(canvas, acc, False, PL([(sx * 0.5, 1.02), (sx * 0.12, 1.4)]), LW(0.05))

    # ---------- شعر طويل أمامي (خصل على الكتفين)
    if hstyle == "long":
        for sx in (-1, 1):
            lock = [(sx * 0.9, 0.0), (sx * 1.18, 0.5), (sx * 1.3, 1.5), (sx * 1.05, 1.95), (sx * 0.86, 1.4), (sx * 0.8, 0.5)]
            pygame.draw.polygon(canvas, hair, PL(lock))
            pygame.draw.line(canvas, shade(hair, 1.4), P(sx * 1.0, 0.4), P(sx * 1.1, 1.6), LW(0.03))

    # ---------- الوجه
    pygame.draw.ellipse(canvas, shade(skin, 0.6), RC(-0.4, 0.95, 0.8, 0.3))             # ظل تحت الذقن
    pygame.draw.polygon(canvas, skin, PL(face))

    def face_shade(l):
        pygame.draw.ellipse(l, (40, 15, 10, 85), RC(0.5, -0.8, 0.9, 2.2))               # ظل الجانب الأيمن
        pygame.draw.ellipse(l, (40, 15, 10, 45), RC(-1.35, -0.8, 0.7, 2.2))
        pygame.draw.rect(l, (30, 10, 5, 70), RC(-1.0, -0.6, 2.0, 0.28))                  # ظل الخوذة
        pygame.draw.ellipse(l, (255, 245, 235, 38), RC(-0.65, 0.18, 0.5, 0.34))         # إضاءة الخد
        pygame.draw.ellipse(l, (255, 245, 235, 30), RC(-0.3, -0.35, 0.6, 0.3))          # إضاءة الجبهة
        pygame.draw.ellipse(l, (30, 10, 5, 70), RC(-0.7, 1.0, 1.4, 0.45))               # ظل الذقن
        pygame.draw.polygon(l, (50, 20, 12, 65), PL([(0.06, -0.05), (0.22, 0.45), (0.12, 0.56), (0.0, 0.46)]))  # ظل الأنف
        if ch.get("blush"):
            for sx in (-1, 1):
                pygame.draw.ellipse(l, (230, 90, 100, 45), RC(sx * 0.58 - 0.2, 0.3, 0.4, 0.25))
    layer(face_mask, face_shade)

    # ---------- لحية / شعيرات / قناع
    if facial in ("beard", "stubble"):
        a = 235 if facial == "beard" else 70
        hc = hair + (a,)

        def beard(l):
            pts = [(-0.9, 0.0), (-0.78, 0.5), (-0.55, 1.0), (0, 1.25), (0.55, 1.0), (0.78, 0.5), (0.9, 0.0),
                   (0.7, 0.35), (0.38, 0.58), (0.0, 0.62), (-0.38, 0.58), (-0.7, 0.35)]
            if facial == "stubble":
                pts = [(-0.9, 0.2), (-0.8, 0.6), (-0.55, 1.0), (0, 1.25), (0.55, 1.0), (0.8, 0.6), (0.9, 0.2),
                       (0.5, 0.4), (0.0, 0.45), (-0.5, 0.4)]
            pygame.draw.polygon(l, hc, PL(pts))
            if facial == "beard":
                pygame.draw.ellipse(l, hc, RC(-0.3, 0.52, 0.6, 0.12))                     # شارب
        layer(face_mask, beard)
    if gear == "mask":
        mc = ch.get("mask", (22, 24, 26))

        def mask_l(l):
            pygame.draw.polygon(l, mc + (255,), PL([(-1.0, 0.25), (-0.5, 0.2), (-0.15, 0.1), (0.15, 0.1), (0.5, 0.2),
                                                    (1.0, 0.25), (1.1, 1.4), (-1.1, 1.4)]))
            for i in range(-9, 10):
                pygame.draw.line(l, shade(mc, 1.7) + (110,), P(i * 0.11, 0.2), P(i * 0.11, 1.3), LW(0.012))
            for j in range(0, 9):
                pygame.draw.line(l, shade(mc, 1.7) + (80,), P(-1.0, 0.3 + j * 0.13), P(1.0, 0.3 + j * 0.13), LW(0.012))
            pygame.draw.ellipse(l, (0, 0, 0, 90), RC(0.35, 0.2, 0.9, 1.3))
        layer(face_mask, mask_l)
        pygame.draw.line(canvas, acc, P(-0.55, 0.7), P(0.55, 0.7), LW(0.04))
        for i in range(-5, 5):                                                            # أنياب
            x0 = i * 0.11 + 0.055
            pygame.draw.polygon(canvas, (235, 240, 235), PL([(x0 - 0.05, 0.7), (x0 + 0.05, 0.7), (x0, 0.82)]))

    # ---------- الشعر تحت الخوذة (غرة + سوالف)
    if hstyle != "bald" and hstyle != "long":
        def hair_l(l):
            top = -0.5 if hstyle != "buzz" else -0.46
            if hstyle == "messy":
                pts = [(-0.88, -0.5)] + [(-0.88 + i * 0.22, -0.3 + (0.12 if i % 2 else -0.04)) for i in range(9)] + [(0.88, -0.5)]
            elif hstyle == "slick":
                pts = [(-0.88, top), (-0.88, -0.28), (0.0, -0.36), (0.88, -0.28), (0.88, top)]
            else:
                pts = [(-0.88, top), (-0.88, -0.22), (-0.45, -0.3), (0.0, -0.34), (0.45, -0.3), (0.88, -0.22), (0.88, top)]
            alpha = 120 if hstyle == "buzz" else 255
            pygame.draw.polygon(l, hair + (alpha,), PL(pts))
            for sx in (-1, 1):
                pygame.draw.rect(l, hair + (alpha,), RC(sx * 0.9 - (0.1 if sx > 0 else 0.0), -0.4, 0.1, 0.6))
        layer(face_mask, hair_l)
    elif hstyle == "long":
        def hair_l(l):
            pygame.draw.polygon(l, hair + (255,), PL([(-0.9, -0.5), (-0.9, 0.2), (-0.62, -0.1), (-0.15, -0.34), (0.1, -0.32),
                                                      (0.6, -0.12), (0.9, 0.2), (0.9, -0.5)]))
        layer(face_mask, hair_l)

    # ---------- العيون والحواجب
    ey = 0.0
    for sx in (-1, 1):
        ex = sx * 0.4
        pygame.draw.ellipse(canvas, shade(skin, 0.72), RC(ex - 0.2, ey - 0.12, 0.4, 0.22))   # ظل الجفن
        if blink:
            pygame.draw.ellipse(canvas, shade(skin, 0.88), RC(ex - 0.17, ey - 0.07, 0.34, 0.16))
            pygame.draw.line(canvas, dark, P(ex - 0.17, ey + 0.02), P(ex + 0.17, ey + 0.02), LW(0.035))
        else:
            pygame.draw.ellipse(canvas, (236, 236, 238), RC(ex - 0.17, ey - 0.075, 0.34, 0.16))
            pygame.draw.circle(canvas, shade(eye_col, 0.7), P(ex + sx * 0.01, ey + 0.005), LW(0.1))
            pygame.draw.circle(canvas, eye_col, P(ex + sx * 0.01, ey + 0.005), LW(0.082))
            pygame.draw.circle(canvas, (8, 8, 10), P(ex + sx * 0.01, ey + 0.005), LW(0.043))
            pygame.draw.circle(canvas, (255, 255, 255), P(ex - 0.025, ey - 0.03), LW(0.025))
            pygame.draw.arc(canvas, dark, RC(ex - 0.18, ey - 0.09, 0.36, 0.2), 0.25, 2.9, LW(0.04))   # جفن علوي
            pygame.draw.arc(canvas, shade(skin, 0.6), RC(ex - 0.16, ey - 0.07, 0.32, 0.17), 3.5, 5.9, LW(0.015))
    ang = ch.get("brow", 0.2)
    if hstyle != "bald" or True:
        bc = hair if hstyle != "bald" else shade(skin, 0.35)
        for sx in (-1, 1):
            iy = -0.22 + ang * 0.1
            pts = [(sx * 0.14, iy - 0.05), (sx * 0.42, -0.30), (sx * 0.68, -0.2), (sx * 0.68, -0.16),
                   (sx * 0.42, -0.24), (sx * 0.14, iy + 0.03)]
            pygame.draw.polygon(canvas, shade(bc, 0.85), PL(pts))

    # ---------- الأنف والفم
    pygame.draw.ellipse(canvas, shade(skin, 0.5), RC(-0.14, 0.47, 0.09, 0.05))
    pygame.draw.ellipse(canvas, shade(skin, 0.5), RC(0.05, 0.47, 0.09, 0.05))
    pygame.draw.arc(canvas, shade(skin, 0.65), RC(-0.17, 0.38, 0.34, 0.16), 3.5, 5.9, LW(0.03))
    pygame.draw.ellipse(canvas, shade(skin, 1.12), RC(-0.07, 0.38, 0.1, 0.06))
    if gear != "mask":
        lip = tuple(int(skin[i] * 0.62 + (175, 85, 85)[i] * 0.38) for i in range(3))
        pygame.draw.polygon(canvas, shade(lip, 0.85), PL([(-0.27, 0.74), (-0.12, 0.67), (0, 0.7), (0.12, 0.67), (0.27, 0.74), (0, 0.77)]))
        pygame.draw.ellipse(canvas, lip, RC(-0.22, 0.74, 0.44, 0.14))
        pygame.draw.ellipse(canvas, shade(lip, 1.25), RC(-0.1, 0.76, 0.2, 0.04))
        pygame.draw.line(canvas, shade(lip, 0.45), P(-0.28, 0.745), P(0.28, 0.73), LW(0.025))
    if ch.get("scar"):
        pygame.draw.line(canvas, shade(skin, 0.62), P(0.6, -0.33), P(0.28, 0.2), LW(0.045))
        pygame.draw.line(canvas, (214, 140, 140), P(0.595, -0.33), P(0.275, 0.2), LW(0.02))

    # ---------- نظارة شمسية ملتفة
    if gear == "shades":
        for sx in (-1, 1):
            lens = RC(sx * 0.4 - 0.33, -0.12, 0.66, 0.3)
            pygame.draw.rect(canvas, (14, 16, 22), lens, border_radius=LW(0.12))
            pygame.draw.rect(canvas, (70, 74, 90), lens, LW(0.025), border_radius=LW(0.12))
        pygame.draw.line(canvas, (14, 16, 22), P(-0.1, -0.04), P(0.1, -0.04), LW(0.05))
        pygame.draw.line(canvas, (14, 16, 22), P(-0.95, -0.04), P(-0.73, -0.04), LW(0.04))
        pygame.draw.line(canvas, (14, 16, 22), P(0.95, -0.04), P(0.73, -0.04), LW(0.04))

        def glare(l):
            for sx in (-1, 1):
                pygame.draw.polygon(l, (150, 175, 220, 110),
                                    PL([(sx * 0.4 - 0.25, -0.09), (sx * 0.4 - 0.12, -0.09),
                                        (sx * 0.4 - 0.26, 0.12), (sx * 0.4 - 0.3, 0.12)]))
        glare_m = lambda m, c: [pygame.draw.rect(m, c, RC(sx * 0.4 - 0.33, -0.12, 0.66, 0.3)) for sx in (-1, 1)]
        layer(glare_m, glare)

    # ---------- الخوذة المفتوحة
    dome = [(1.1 * math.cos(math.radians(a)), -0.2 + 1.0 * math.sin(math.radians(a))) for a in range(180, 361, 8)]
    helm_pts = dome + [(1.1, -0.2), (1.08, 0.35), (0.95, 0.5), (0.84, 0.42), (0.82, -0.1), (0.6, -0.36), (0.0, -0.45),
                       (-0.6, -0.36), (-0.82, -0.1), (-0.84, 0.42), (-0.95, 0.5), (-1.08, 0.35)]

    def helm_mask(m, c):
        pygame.draw.polygon(m, c, PL(helm_pts))
    pygame.draw.polygon(canvas, shade(helm, 0.5), PL([(x * 1.02, y * 1.02 + 0.02) for x, y in helm_pts]))
    pygame.draw.polygon(canvas, helm, PL(helm_pts))

    def helm_l(l):
        pygame.draw.rect(l, hacc + (255,), RC(-0.13, -1.4, 0.26, 1.1))                    # خط الخوذة
        pygame.draw.rect(l, hacc + (255,), RC(-0.32, -1.4, 0.05, 1.1))
        pygame.draw.ellipse(l, (0, 0, 0, 95), RC(0.35, -1.4, 1.2, 1.9))                   # ظل
        pygame.draw.ellipse(l, (255, 255, 255, 110), RC(-0.85, -1.12, 0.65, 0.4))         # لمعة
        pygame.draw.ellipse(l, (255, 255, 255, 60), RC(-1.0, -0.75, 0.3, 0.9))
        for sx in (-1, 1):                                                                # فتحات جانبية
            pygame.draw.rect(l, (0, 0, 0, 120), RC(sx * 0.98 - 0.04, 0.05, 0.09, 0.3))
    layer(helm_mask, helm_l)
    pygame.draw.lines(canvas, shade(helm, 0.4), False,
                      PL([(0.82, -0.1), (0.6, -0.36), (0.0, -0.45), (-0.6, -0.36), (-0.82, -0.1)]), LW(0.05))
    for sx in (-1, 1):                                                                    # حزام الذقن
        pygame.draw.line(canvas, (24, 24, 28), P(sx * 0.9, 0.5), P(sx * 0.32, 1.12), LW(0.06))
    pygame.draw.circle(canvas, (150, 154, 165), P(0.0, 1.14), LW(0.06))

    # ---------- نظارة واقية فوق الخوذة
    if gear == "goggles":
        pygame.draw.line(canvas, (24, 24, 28), P(-1.06, -0.52), P(1.06, -0.52), LW(0.2))
        for sx in (-1, 1):
            c = P(sx * 0.4, -0.6)
            pygame.draw.circle(canvas, (24, 24, 28), c, LW(0.31))
            pygame.draw.circle(canvas, (95, 170, 230), c, LW(0.25))
            pygame.draw.circle(canvas, (45, 100, 170), (c[0] + 0.07 * k, c[1] + 0.08 * k), LW(0.15))
            pygame.draw.circle(canvas, (210, 235, 255), (c[0] - 0.09 * k, c[1] - 0.09 * k), LW(0.06))
            pygame.draw.circle(canvas, (70, 74, 84), c, LW(0.31), LW(0.03))

    small = pygame.transform.smoothscale(canvas, (Wr, Hr))
    return small, Wr / 2, oy / S


def _drv_spline(pts, n=8, closed=True):
    """منحنى ناعم (Catmull-Rom) بيعدّي على النقط - للأشكال العضوية زي الوجه والجسم."""
    m = len(pts)
    out = []
    for i in range(m if closed else m - 1):
        p0 = pts[(i - 1) % m] if (closed or i > 0) else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % m]
        p3 = pts[(i + 2) % m] if (closed or i + 2 < m) else pts[-1]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[a] + (p2[a] - p0[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t2
                                    + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * t3) for a in (0, 1)))
    if not closed:
        out.append(pts[-1])
    return out


def _drv_inside(x, y, poly):
    ins = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi:
            ins = not ins
        j = i
    return ins


def _render_driver_real(ch, r, blink):
    """نسخة واقعية: تظليل ناعم، جلد بملمس، عيون بقزحية، شعر خصل، خوذة لامعة، بدلة قماش."""
    S = 4 if r < 30 else 2
    Wr, Hr = int(4.4 * r) + 2, int(5.0 * r) + 2
    W, H = Wr * S, Hr * S
    ox, oy = W / 2, int(1.6 * r) * S
    k = r * S
    rng = random.Random(sum(ord(c) for c in ch["name"]) * 7919 + 13)
    skin, hair, helm, suit = ch["skin"], ch["hair"], ch["helm"], ch["suit"]
    acc = ch.get("accent") or accent_for(suit)
    hacc = ch.get("helm_accent") or accent_for(helm)
    eye_col = ch.get("eye", (70, 50, 30))
    hstyle, facial, gear = ch.get("hair_style", "short"), ch.get("facial", "none"), ch.get("gear", "none")
    canvas = pygame.Surface((W, H), pygame.SRCALPHA)
    big = r >= 30

    sk_sh = (int(skin[0] * 0.56), int(skin[1] * 0.36), int(skin[2] * 0.30))       # ظل دافي (تشتت تحت الجلد)
    sk_hi = (min(255, skin[0] + 24), min(255, skin[1] + 22), min(255, skin[2] + 20))
    blushc = (205, 92, 88)
    lash = (16, 11, 10)
    lip = tuple(int(skin[i] * 0.60 + (172, 82, 82)[i] * 0.40) for i in range(3))
    sheen = tuple(min(255, int(c * 1.9 + 46)) for c in hair)

    def P(x, y):
        return (ox + x * k, oy + y * k)

    def PL(pts):
        return [P(x, y) for x, y in pts]

    def RC(x, y, w, h):
        return pygame.Rect(int(ox + x * k), int(oy + y * k), max(1, int(w * k)), max(1, int(h * k)))

    def LW(w):
        return max(1, int(round(w * k)))

    def E(l, col, x, y, w, h):
        pygame.draw.ellipse(l, col, RC(x, y, w, h))

    def L(l, col, a, b, w):
        pygame.draw.line(l, col, P(*a), P(*b), LW(w))

    def new():
        return pygame.Surface((W, H), pygame.SRCALPHA)

    def mask_poly(pts):
        def f(m, c):
            pygame.draw.polygon(m, c, PL(pts))
        return f

    def layer(mask_fn, draw_fn):
        l = new()
        draw_fn(l)
        if mask_fn:
            m = new()
            mask_fn(m, (255, 255, 255, 255))
            l.blit(m, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        canvas.blit(l, (0, 0))

    def blur(l, rad):
        f = max(2, int(rad * k))
        small = pygame.transform.smoothscale(l, (max(1, W // f), max(1, H // f)))
        return pygame.transform.smoothscale(small, (W, H))

    def soft(mask_fn, color, rad, draw_fn):
        """طبقة بلون واحد بتتغبّش (blur) وتتقصّ بالقناع = تدرّج ظل/إضاءة ناعم."""
        l = new()
        l.fill(tuple(color) + (0,))
        draw_fn(l, lambda a: tuple(color) + (int(max(0, min(255, a))),))
        l = blur(l, rad)
        if mask_fn:
            m = new()
            mask_fn(m, (255, 255, 255, 255))
            l.blit(m, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        canvas.blit(l, (0, 0))

    tile = pygame.Surface((40, 40), pygame.SRCALPHA)
    for yy in range(40):
        for xx in range(40):
            if rng.random() < 0.55:
                tile.set_at((xx, yy), (30, 12, 8, int(rng.random() * 30)))
            else:
                tile.set_at((xx, yy), (255, 238, 226, int(rng.random() * 20)))

    def grain(mask_fn):
        def f(l):
            for ty in range(0, H, 40):
                for tx in range(0, W, 40):
                    l.blit(tile, (tx, ty))
        layer(mask_fn, f)

    # ---------- شعر طويل خلفي
    if hstyle == "long":
        back = _drv_spline([(0, -1.15), (0.95, -0.9), (1.25, 0.1), (1.3, 1.5), (1.05, 2.2), (0, 2.0),
                            (-1.05, 2.2), (-1.3, 1.5), (-1.25, 0.1), (-0.95, -0.9)], 6)
        pygame.draw.polygon(canvas, shade(hair, 0.55), PL(back))
        bm = mask_poly(back)

        def back_l(l):
            for _ in range(70):
                x0 = rng.uniform(-1.1, 1.1)
                pygame.draw.line(l, shade(hair, rng.uniform(0.5, 1.1)) + (200,), P(x0 * 0.8, -0.8),
                                 P(x0 * 1.18 + rng.uniform(-0.08, 0.08), rng.uniform(1.6, 2.2)), LW(0.012))
        layer(bm, back_l)
        soft(bm, (8, 6, 6), 0.3, lambda l, c: E(l, c(190), -0.7, 0.0, 1.4, 2.4))

    # ---------- بدلة السباق (كتاف وصدر)
    torso = _drv_spline([(-1.85, 3.7), (-1.96, 2.7), (-1.9, 2.0), (-1.6, 1.55), (-1.05, 1.34), (-0.5, 1.16),
                         (0.5, 1.16), (1.05, 1.34), (1.6, 1.55), (1.9, 2.0), (1.96, 2.7), (1.85, 3.7)], 6, closed=False)
    tm = mask_poly(torso)
    pygame.draw.polygon(canvas, suit, PL(torso))
    for sx in (-1, 1):                                                              # خطوط الأكمام + الشعارات
        pts = [(sx * 1.5, 1.64), (sx * 1.7, 2.25), (sx * 1.8, 3.4)]
        pygame.draw.lines(canvas, acc, False, PL(pts), LW(0.11))
        pygame.draw.lines(canvas, shade(acc, 0.6), False, PL([(x - sx * 0.07, y) for x, y in pts]), LW(0.018))
        pygame.draw.lines(canvas, shade(acc, 0.6), False, PL([(x + sx * 0.07, y) for x, y in pts]), LW(0.018))
    pygame.draw.rect(canvas, acc, RC(-1.4, 2.2, 0.5, 0.24), border_radius=LW(0.03))
    pygame.draw.rect(canvas, shade(acc, 0.55), RC(-1.4, 2.2, 0.5, 0.24), LW(0.012), border_radius=LW(0.03))
    pygame.draw.rect(canvas, shade(suit, 0.45), RC(0.9, 2.2, 0.5, 0.24), border_radius=LW(0.03))
    pygame.draw.rect(canvas, shade(suit, 0.3), RC(0.9, 2.2, 0.5, 0.24), LW(0.012), border_radius=LW(0.03))
    dk = shade(suit, 0.22)
    soft(tm, dk, 0.30, lambda l, c: E(l, c(175), 0.25, 1.2, 2.4, 2.7))                # ظل الجنب الأيمن
    soft(tm, dk, 0.18, lambda l, c: (E(l, c(110), -2.4, 2.4, 1.1, 1.6), E(l, c(120), -1.0, 3.0, 2.0, 0.9)))
    soft(tm, (6, 6, 8), 0.16, lambda l, c: E(l, c(120), -0.9, 1.14, 1.8, 0.8))       # ظل الدقن على الصدر
    soft(tm, tuple(min(255, int(v * 1.5 + 28)) for v in suit), 0.22, lambda l, c: E(l, c(100), -1.95, 1.3, 1.6, 1.0))
    soft(tm, dk, 0.05, lambda l, c: [L(l, c(115), (sx * 1.25, 1.5), (sx * 0.72, 2.15), 0.07) for sx in (-1, 1)] +
         [L(l, c(95), (sx * 1.55, 2.3), (sx * 1.22, 3.0), 0.05) for sx in (-1, 1)])
    if big:
        def weave(l):
            step = max(3, int(0.05 * k))
            for i in range(-H, W, step):
                pygame.draw.line(l, (0, 0, 0, 28), (i, 0), (i + H, H), 1)
            for i in range(0, W + H, step):
                pygame.draw.line(l, (255, 255, 255, 14), (i, 0), (i - H, H), 1)
        layer(tm, weave)
        grain(tm)
    pygame.draw.line(canvas, shade(suit, 0.4), P(0, 1.6), P(0, 3.6), LW(0.035))      # السحاب
    # أحزمة الأمان
    def strap(sx, wd=0.14):
        ax, ay, bx, by = sx * 0.84, 1.2, sx * 0.1, 2.54
        dx, dy = bx - ax, by - ay
        ln = math.hypot(dx, dy)
        nx, ny = -dy / ln * wd, dx / ln * wd
        return [(ax - nx, ay - ny), (ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny)], (ax, ay, bx, by, nx, ny)
    for sx in (-1, 1):
        poly, _ = strap(sx)
        soft(tm, (4, 4, 6), 0.05, lambda l, c: pygame.draw.polygon(l, c(150), PL([(x + 0.05, y + 0.08) for x, y in poly])))
    for sx in (-1, 1):
        poly, (ax, ay, bx, by, nx, ny) = strap(sx)
        pygame.draw.polygon(canvas, (26, 26, 30), PL(poly))
        for off in (-0.78, 0.78):                                                   # خياطة الحواف
            pygame.draw.line(canvas, (96, 96, 106), P(ax + nx * off, ay + ny * off), P(bx + nx * off, by + ny * off), LW(0.008))
        for off in (-0.3, 0.3):
            pygame.draw.line(canvas, (40, 40, 46), P(ax + nx * off, ay + ny * off), P(bx + nx * off, by + ny * off), LW(0.012))
    for i in range(8):                                                              # معدن الإبزيم (تدرّج)
        f = i / 7.0
        v = int(214 - 130 * abs(f - 0.28))
        pygame.draw.rect(canvas, (v, v + 3, v + 12), RC(-0.23, 2.36 + f * 0.36, 0.46, 0.05))
    pygame.draw.rect(canvas, (58, 60, 68), RC(-0.23, 2.36, 0.46, 0.4), LW(0.015), border_radius=LW(0.05))
    pygame.draw.rect(canvas, (18, 18, 22), RC(-0.12, 2.47, 0.24, 0.18), border_radius=LW(0.03))
    pygame.draw.rect(canvas, (150, 154, 164), RC(-0.12, 2.47, 0.24, 0.18), LW(0.01), border_radius=LW(0.03))

    # ---------- الرقبة
    neck = _drv_spline([(-0.42, 0.55), (-0.45, 1.1), (-0.58, 1.5), (0.58, 1.5), (0.45, 1.1), (0.42, 0.55)], 4, closed=False)
    nm = mask_poly(neck)
    pygame.draw.polygon(canvas, shade(skin, 0.86), PL(neck))
    soft(nm, sk_sh, 0.12, lambda l, c: E(l, c(215), -0.8, 0.7, 1.6, 0.6))             # ظل تحت الفك
    soft(nm, sk_sh, 0.16, lambda l, c: E(l, c(130), 0.12, 0.6, 0.7, 1.0))
    soft(nm, sk_hi, 0.05, lambda l, c: [L(l, c(34), (sx * 0.32, 0.85), (sx * 0.1, 1.45), 0.07) for sx in (-1, 1)])
    if big:
        grain(nm)
    for sx in (-1, 1):                                                              # ياقة البدلة
        fl = [(sx * 0.5, 1.02), (sx * 0.12, 1.4), (sx * 0.34, 1.7), (sx * 0.86, 1.34)]
        soft(nm, (6, 4, 4), 0.05, lambda l, c: pygame.draw.polygon(l, c(190), PL([(x, y - 0.06) for x, y in fl])))
    for sx in (-1, 1):
        fl = [(sx * 0.5, 1.02), (sx * 0.12, 1.4), (sx * 0.34, 1.7), (sx * 0.86, 1.34)]
        pygame.draw.polygon(canvas, shade(suit, 0.5), PL(fl))
        flm = mask_poly(fl)
        soft(flm, tuple(min(255, int(v * 1.4 + 20)) for v in suit), 0.08, lambda l, c: E(l, c(110), sx * 0.2 - 0.3, 1.0, 0.6, 0.35))
        soft(flm, (4, 4, 6), 0.08, lambda l, c: E(l, c(60), sx * 0.5 - 0.15, 1.35, 0.5, 0.4))
        pygame.draw.lines(canvas, acc, False, PL([(sx * 0.5, 1.02), (sx * 0.12, 1.4)]), LW(0.05))
        pygame.draw.lines(canvas, shade(acc, 0.55), False, PL([(sx * 0.86, 1.34), (sx * 0.34, 1.7)]), LW(0.014))

    # ---------- شعر طويل أمامي
    if hstyle == "long":
        for sx in (-1, 1):
            lock = _drv_spline([(sx * 0.9, -0.1), (sx * 1.2, 0.5), (sx * 1.32, 1.5), (sx * 1.08, 2.0),
                                (sx * 0.86, 1.4), (sx * 0.8, 0.5)], 5)
            lm = mask_poly(lock)
            pygame.draw.polygon(canvas, shade(hair, 0.8), PL(lock))

            def lock_l(l):
                for _ in range(46):
                    t = rng.random()
                    xa, xb = sx * (0.84 + 0.1 * t), sx * (0.9 + 0.38 * t)
                    pygame.draw.lines(l, shade(hair, rng.uniform(0.6, 1.35)) + (230,), False,
                                      PL([(xa, 0.0), (xa + sx * 0.12 * t, 0.7), (xb, 1.4), (xb - sx * 0.06, 2.0)]), LW(0.012))
            layer(lm, lock_l)
            soft(lm, sheen, 0.07, lambda l, c: pygame.draw.line(l, c(120), P(sx * 1.0, 0.3), P(sx * 1.12, 1.5), LW(0.08)))
            soft(lm, (6, 4, 4), 0.12, lambda l, c: E(l, c(130), sx * 0.8 - 0.3 + 0.3 * sx, 0.9, 0.7, 1.4))

    # ---------- الوجه
    jw = ch.get("jaw", 1.0)
    right = [(0.6, -0.82), (0.82, -0.4), (0.87, 0.05), (0.84, 0.35), (0.78 * jw, 0.66), (0.62 * jw, 0.94), (0.34 * jw, 1.1)]
    face_ctrl = [(0, -0.95)] + right + [(0, 1.16)] + [(-x, y) for x, y in reversed(right)]
    face = _drv_spline(face_ctrl, 7)
    fm = mask_poly(face)
    pygame.draw.ellipse(canvas, shade(skin, 0.5), RC(-0.42, 0.95, 0.84, 0.3))        # ظل تحت الذقن
    pygame.draw.polygon(canvas, skin, PL(face))
    bl = 58 if ch.get("blush") else 26
    soft(fm, sk_sh, 0.30, lambda l, c: E(l, c(150), 0.4, -1.0, 1.4, 2.5))            # ظل الجانب الأيمن
    soft(fm, sk_sh, 0.22, lambda l, c: E(l, c(70), -1.6, -1.0, 0.8, 2.5))
    soft(fm, sk_sh, 0.2, lambda l, c: (E(l, c(135), -1.2, 0.95, 2.4, 0.75), E(l, c(85), -1.3, 0.45, 0.7, 0.9),
                                      E(l, c(95), 0.6, 0.45, 0.7, 0.9)))               # الفك
    soft(fm, sk_sh, 0.1, lambda l, c: [E(l, c(85), sx * 0.42 - 0.3, -0.2, 0.6, 0.44) for sx in (-1, 1)] +
         [E(l, c(55), -0.95, -0.42, 1.9, 0.2)])                                      # تجاويف العيون + الحاجب
    soft(fm, blushc, 0.2, lambda l, c: [E(l, c(bl), sx * 0.56 - 0.24, 0.3, 0.48, 0.34) for sx in (-1, 1)])
    soft(fm, sk_hi, 0.12, lambda l, c: (E(l, c(70), -0.74, 0.08, 0.44, 0.3), E(l, c(26), 0.3, 0.08, 0.44, 0.3),
                                       E(l, c(55), -0.07, -0.08, 0.14, 0.5), E(l, c(46), -0.2, 0.98, 0.4, 0.15),
                                       E(l, c(30), -0.6, 0.07, 0.4, 0.1), E(l, c(24), 0.2, 0.07, 0.4, 0.1)))
    soft(fm, sk_sh, 0.045, lambda l, c: ([L(l, c(75), (sx * 0.15, 0.02), (sx * 0.21, 0.42), 0.06) for sx in (-1, 1)] +
                                        [E(l, c(105), sx * 0.17 - 0.07, 0.42, 0.14, 0.11) for sx in (-1, 1)] +
                                        [E(l, c(115), -0.2, 0.52, 0.4, 0.1)]))        # الأنف
    soft(fm, sk_hi, 0.03, lambda l, c: E(l, c(90), -0.07, 0.36, 0.14, 0.09))
    soft(fm, sk_sh, 0.04, lambda l, c: (E(l, c(90), -0.21, 0.88, 0.42, 0.1),
                                       [L(l, c(42), (sx * 0.25, 0.52), (sx * 0.34, 0.8), 0.04) for sx in (-1, 1)],
                                       [L(l, c(34), (sx * 0.05, 0.56), (sx * 0.07, 0.68), 0.03) for sx in (-1, 1)]))
    if big:
        grain(fm)
        soft(fm, sk_hi, 0.02, lambda l, c: [E(l, c(rng.randint(10, 22)), rng.uniform(-0.8, 0.6), rng.uniform(0.0, 0.9),
                                              rng.uniform(0.05, 0.12), rng.uniform(0.04, 0.08)) for _ in range(40)])

    # ---------- لحية / شعيرات
    if facial in ("beard", "stubble"):
        if facial == "beard":
            bpts = [(-0.92, 0.0), (-0.8, 0.5), (-0.55, 1.0), (0, 1.22), (0.55, 1.0), (0.8, 0.5), (0.92, 0.0),
                    (0.7, 0.36), (0.38, 0.6), (0.0, 0.64), (-0.38, 0.6), (-0.7, 0.36)]
        else:
            bpts = [(-0.92, 0.2), (-0.82, 0.6), (-0.55, 1.0), (0, 1.22), (0.55, 1.0), (0.82, 0.6), (0.92, 0.2),
                    (0.5, 0.42), (0.0, 0.47), (-0.5, 0.42)]
        soft(fm, hair, 0.035 if facial == "beard" else 0.09, lambda l, c: pygame.draw.polygon(l, c(190 if facial == "beard" else 60), PL(bpts)))

        def hairs(l):
            for _ in range(2200 if facial == "beard" else 1200):
                x, y = rng.uniform(-0.95, 0.95), rng.uniform(0.0, 1.25)
                if not _drv_inside(x, y, bpts):
                    continue
                if facial == "stubble" and rng.random() > min(1.0, max(0.0, (y - 0.42) / 0.45)):
                    continue
                a = math.pi / 2 + rng.uniform(-0.7, 0.7) + (0.5 * x)
                ln = rng.uniform(0.025, 0.06) if facial == "beard" else 0.012
                col = shade(hair, rng.uniform(0.6, 1.4)) + ((255,) if facial == "beard" else (140,))
                pygame.draw.line(l, col, P(x, y), P(x + math.cos(a) * ln, y + math.sin(a) * ln), LW(0.008))
        layer(fm, hairs)
        if facial == "beard":
            mustache = [(-0.3, 0.6), (-0.12, 0.58), (0.12, 0.58), (0.3, 0.6), (0.2, 0.7), (0.0, 0.66), (-0.2, 0.7)]
            soft(fm, hair, 0.03, lambda l, c: pygame.draw.polygon(l, c(235), PL(mustache)))

    # ---------- قناع (جيتر تكتيكي)
    if gear == "mask":
        mc = ch.get("mask", (22, 24, 26))
        mpts = [(-1.0, 0.27), (-0.5, 0.2), (-0.15, 0.1), (0.15, 0.1), (0.5, 0.2), (1.0, 0.27), (1.1, 1.55), (-1.1, 1.55)]

        def fn_mask(m, c):
            pygame.draw.polygon(m, c, PL(face))
            pygame.draw.polygon(m, c, PL(neck))

        def both(m, c):
            t1 = new()
            pygame.draw.polygon(t1, c, PL(mpts))
            t2 = new()
            fn_mask(t2, c)
            t1.blit(t2, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
            m.blit(t1, (0, 0))

        layer(both, lambda l: pygame.draw.polygon(l, mc + (255,), PL(mpts)))
        soft(both, (0, 0, 0), 0.2, lambda l, c: E(l, c(150), 0.2, 0.1, 1.2, 1.6))
        soft(both, tuple(min(255, int(v * 3 + 16)) for v in mc), 0.14, lambda l, c: (E(l, c(70), -0.9, 0.2, 0.7, 0.8), E(l, c(60), -0.1, 0.1, 0.2, 0.5)))
        if big:
            def knit(l):
                step = max(3, int(0.04 * k))
                for i in range(0, W, step):
                    pygame.draw.line(l, (255, 255, 255, 18), (i, 0), (i, H), 1)
                for j in range(0, H, step):
                    pygame.draw.line(l, (0, 0, 0, 30), (0, j), (W, j), 1)
            layer(both, knit)
        pygame.draw.lines(canvas, shade(mc, 2.2), False, PL([(-1.0, 0.27), (-0.5, 0.2), (-0.15, 0.1), (0.15, 0.1), (0.5, 0.2), (1.0, 0.27)]), LW(0.035))
        for i in range(-9, 9):                                                      # غرز على الحافة
            x = i * 0.11 + 0.055
            y = 0.1 + 0.1 * min(1.0, abs(x) / 0.5) if abs(x) < 0.5 else 0.2 + 0.07 * (abs(x) - 0.5) / 0.5
            pygame.draw.line(canvas, acc, P(x, y + 0.03), P(x + 0.04, y + 0.045), LW(0.012))
        pygame.draw.ellipse(canvas, shade(mc, 1.5), RC(-0.17, 0.66, 0.34, 0.3))
        pygame.draw.ellipse(canvas, shade(mc, 0.55), RC(-0.15, 0.68, 0.3, 0.26))
        for ix in range(-2, 3):
            for iy in range(0, 3):
                pygame.draw.circle(canvas, shade(mc, 0.25), P(ix * 0.052, 0.73 + iy * 0.07), max(1, LW(0.008)))
        pygame.draw.ellipse(canvas, shade(mc, 2.6), RC(-0.17, 0.66, 0.34, 0.3), max(1, LW(0.012)))
        pygame.draw.lines(canvas, acc, False, PL([(-0.55, 0.48), (-0.28, 0.58)]), LW(0.03))
        pygame.draw.lines(canvas, acc, False, PL([(0.55, 0.48), (0.28, 0.58)]), LW(0.03))

    # ---------- الشعر تحت الخوذة
    if hstyle != "bald" and hstyle != "long":
        def fringe(x):
            a = abs(x) / 0.92
            if hstyle == "slick":
                return -0.37 + 0.12 * a ** 2
            if hstyle == "messy":
                return -0.28 + 0.14 * a ** 2 + 0.07 * math.sin(x * 17.0)
            return -0.32 + 0.16 * a ** 3
        xs = [-0.93 + i * 1.86 / 28 for i in range(29)]
        hp = [(-0.93, -0.6)] + [(x, fringe(x)) for x in xs] + [(0.93, -0.6)]
        hm = mask_poly(hp)
        alpha = 120 if hstyle == "buzz" else 255
        soft(fm, hair, 0.02, lambda l, c: pygame.draw.polygon(l, c(alpha), PL(hp)))

        def strands(l):
            n = 260 if hstyle == "buzz" else 140
            for _ in range(n):
                x0 = rng.uniform(-0.92, 0.92)
                y1 = fringe(x0) + rng.uniform(-0.03, 0.05)
                bend = rng.uniform(-0.1, 0.1) + (0.0 if hstyle != "slick" else 0.18)
                pts = [(x0 + bend * math.sin(t * math.pi), -0.55 + (y1 + 0.55) * t) for t in (0, 0.33, 0.66, 1.0)]
                a = 110 if hstyle == "buzz" else 235
                pygame.draw.lines(l, shade(hair, rng.uniform(0.72, 1.28)) + (a,), False, PL(pts), LW(0.011))
        layer(fm, strands)
        soft(lambda m, c: pygame.draw.polygon(m, c, PL(hp)), sheen, 0.05, lambda l, c: E(l, c(110), -0.75, -0.55, 0.8, 0.14))
        for sx in (-1, 1):                                                          # سوالف
            sp = [(sx * 0.94, -0.45), (sx * 0.78, -0.3), (sx * 0.8, 0.1), (sx * 0.86, 0.3), (sx * 0.94, 0.3)]
            soft(fm, hair, 0.015, lambda l, c: pygame.draw.polygon(l, c(alpha), PL(sp)))

            def sb(l):
                for _ in range(26):
                    x0 = sx * rng.uniform(0.78, 0.92)
                    y0 = rng.uniform(-0.35, 0.1)
                    pygame.draw.line(l, shade(hair, rng.uniform(0.6, 1.4)) + (230 if hstyle != "buzz" else 110,),
                                     P(x0, y0), P(x0 + sx * 0.02, y0 + rng.uniform(0.1, 0.25)), LW(0.01))
            layer(fm, sb)
    elif hstyle == "long":
        hp = [(-0.93, -0.6), (-0.93, 0.25), (-0.62, -0.08), (-0.18, -0.32), (0.12, -0.32), (0.62, -0.1), (0.93, 0.25), (0.93, -0.6)]
        soft(fm, hair, 0.02, lambda l, c: pygame.draw.polygon(l, c(255), PL(hp)))

        def strands(l):
            for _ in range(120):
                t = rng.uniform(-1, 1)
                pygame.draw.lines(l, shade(hair, rng.uniform(0.6, 1.4)) + (235,), False,
                                  PL([(t * 0.3, -0.55), (t * 0.55 + 0.1, -0.35), (t * 0.85, -0.05 + abs(t) * 0.25)]), LW(0.011))
        layer(fm, strands)
        soft(lambda m, c: pygame.draw.polygon(m, c, PL(hp)), sheen, 0.05, lambda l, c: E(l, c(100), -0.7, -0.5, 0.8, 0.14))

    # ---------- العيون
    def eye_geom(sx):
        xin, xout, yin, yout = 0.19, 0.6, 0.035, -0.02
        top, bot = [], []
        for i in range(13):
            t = i / 12.0
            x = xin + (xout - xin) * t
            yb = yin + (yout - yin) * t
            top.append((sx * x, yb - 0.118 * math.sin(math.pi * min(1.0, t ** 0.8)) ** 0.8))
            bot.append((sx * x, yb + 0.062 * math.sin(math.pi * t) ** 1.1))
        return top, bot
    for sx in (-1, 1):
        top, bot = eye_geom(sx)
        poly = top + bot[::-1]
        em = mask_poly(poly)
        icx, icy = sx * 0.405, -0.006
        crease = [(x + sx * 0.02, y - 0.055 - 0.03 * math.sin(math.pi * (i / 12.0))) for i, (x, y) in enumerate(top)]
        soft(fm, shade(skin, 0.42), 0.014, lambda l, c: pygame.draw.lines(l, c(120), False, PL(crease), LW(0.02)))
        soft(fm, sk_sh, 0.04, lambda l, c: pygame.draw.lines(l, c(70), False, PL([(x, y - 0.03) for x, y in top]), LW(0.07)))
        if blink:
            pygame.draw.polygon(canvas, shade(skin, 0.92), PL(poly))
            pygame.draw.lines(canvas, lash, False, PL(bot), LW(0.032))
        else:
            def eye_l(l):
                pygame.draw.polygon(l, (234, 229, 224, 255), PL(poly))
                E(l, (196, 140, 136, 255), sx * 0.19 - 0.05 if sx > 0 else sx * 0.19 - 0.02, -0.03, 0.07, 0.09)
                E(l, (186, 160, 154, 255), sx * 0.6 - (0.05 if sx > 0 else 0.0) - 0.01, -0.06, 0.07, 0.1)
                pygame.draw.circle(l, shade(eye_col, 0.26) + (255,), P(icx, icy), LW(0.102))
                pygame.draw.circle(l, shade(eye_col, 0.7) + (255,), P(icx, icy), LW(0.09))
                pygame.draw.circle(l, eye_col + (255,), P(icx, icy), LW(0.074))
                pygame.draw.circle(l, shade(eye_col, 1.35) + (255,), P(icx, icy), LW(0.05))
                for i in range(30):
                    a = i / 30.0 * math.tau + rng.random() * 0.15
                    pygame.draw.line(l, shade(eye_col, rng.choice((0.5, 0.7, 1.3, 1.6))) + (210,),
                                     P(icx + math.cos(a) * 0.044, icy + math.sin(a) * 0.044),
                                     P(icx + math.cos(a) * 0.088, icy + math.sin(a) * 0.088), LW(0.006))
                pygame.draw.circle(l, (6, 6, 8, 255), P(icx, icy), LW(0.04))
                pygame.draw.circle(l, (255, 255, 255, 240), P(icx - 0.032, icy - 0.036), LW(0.016))
                pygame.draw.circle(l, (255, 255, 255, 80), P(icx + 0.036, icy + 0.04), LW(0.02))
            layer(em, eye_l)
            soft(em, (24, 10, 8), 0.035, lambda l, c: pygame.draw.lines(l, c(200), False, PL(top), LW(0.075)))
            soft(em, (24, 10, 8), 0.02, lambda l, c: [pygame.draw.line(l, c(110), P(sx * 0.19, 0.0), P(sx * 0.27, 0.0), LW(0.05)),
                                                      pygame.draw.line(l, c(110), P(sx * 0.58, -0.03), P(sx * 0.52, -0.03), LW(0.05))])
            pygame.draw.lines(canvas, lash, False, PL(top + [(sx * 0.66, -0.05)]), LW(0.03))
            pygame.draw.lines(canvas, lash, False, PL(top[5:] + [(sx * 0.65, -0.05)]), LW(0.044))
            for i in range(2, 12):
                bx_, by_ = top[i]
                pygame.draw.line(canvas, lash, P(bx_, by_), P(bx_ + sx * 0.014 * (i / 6.0), by_ - 0.042), LW(0.007))
            pygame.draw.lines(canvas, shade(skin, 0.5), False, PL(bot[1:-1]), LW(0.012))
    # ---------- الحواجب (خصل شعر)
    ang = ch.get("brow", 0.2)
    bc = hair if hstyle != "bald" else shade(skin, 0.3)
    for sx in (-1, 1):
        pth = [(0.17, -0.21 + ang * 0.05), (0.3, -0.27), (0.46, -0.305), (0.6, -0.27), (0.73, -0.2)]
        bandpts = [(sx * x, y) for x, y in pth]
        soft(fm, bc, 0.03, lambda l, c: pygame.draw.lines(l, c(120), False, PL(bandpts), LW(0.06)))
        for _ in range(80):
            t = rng.random()
            seg = min(3, int(t * 4))
            f = t * 4 - seg
            (x0, y0), (x1, y1) = pth[seg], pth[seg + 1]
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f + rng.uniform(-0.026, 0.026) * (1.0 - 0.6 * t)
            up = -0.4 * (1.0 - t) - 0.05
            a = math.atan2(up, 1.0)
            ln = rng.uniform(0.07, 0.13)
            pygame.draw.line(canvas, shade(bc, rng.uniform(0.7, 1.2)), P(sx * x, y),
                             P(sx * (x + math.cos(a) * ln), y + math.sin(a) * ln), LW(0.011))
    # ---------- الأنف والفم
    for sx in ((-1, 1) if gear != "mask" else ()):
        pygame.draw.ellipse(canvas, shade(skin, 0.3), RC(sx * 0.095 - 0.038, 0.5, 0.076, 0.04))
        pygame.draw.arc(canvas, shade(skin, 0.58), RC(sx * 0.15 - 0.07, 0.4, 0.14, 0.14), 3.6 if sx < 0 else 5.8, 5.9 if sx < 0 else 8.0, LW(0.016))
    if gear != "mask":
        upper = [(-0.28, 0.75), (-0.2, 0.708), (-0.1, 0.682), (-0.035, 0.692), (0, 0.704), (0.035, 0.692), (0.1, 0.682),
                 (0.2, 0.708), (0.28, 0.75), (0.14, 0.757), (0, 0.762), (-0.14, 0.757)]
        lower = [(-0.27, 0.752), (-0.18, 0.805), (-0.08, 0.838), (0, 0.844), (0.08, 0.838), (0.18, 0.805), (0.27, 0.752),
                 (0.14, 0.757), (0, 0.762), (-0.14, 0.757)]
        pygame.draw.polygon(canvas, shade(lip, 0.82), PL(_drv_spline(upper, 4)))
        pygame.draw.polygon(canvas, shade(lip, 1.04), PL(_drv_spline(lower, 4)))
        lm_ = mask_poly(_drv_spline(lower, 4))
        soft(lm_, (255, 235, 230), 0.02, lambda l, c: E(l, c(95), -0.13, 0.775, 0.26, 0.04))
        soft(lm_, sk_sh, 0.03, lambda l, c: E(l, c(90), -0.2, 0.82, 0.4, 0.05))
        pygame.draw.lines(canvas, shade(lip, 0.38), False, PL([(-0.29, 0.742), (-0.14, 0.759), (0, 0.764), (0.14, 0.759), (0.29, 0.742)]), LW(0.016))
    if ch.get("scar"):
        sp0, sp1 = (0.62, -0.34), (0.28, 0.2)
        soft(fm, sk_sh, 0.015, lambda l, c: L(l, c(160), (sp0[0] + 0.015, sp0[1]), (sp1[0] + 0.015, sp1[1]), 0.04))
        pygame.draw.line(canvas, (212, 150, 146), P(*sp0), P(*sp1), LW(0.022))
        pygame.draw.line(canvas, (236, 190, 184), P(sp0[0] - 0.006, sp0[1]), P(sp1[0] - 0.006, sp1[1]), LW(0.008))
        for i in range(1, 6):
            f = i / 6.0
            cx_, cy_ = sp0[0] + (sp1[0] - sp0[0]) * f, sp0[1] + (sp1[1] - sp0[1]) * f
            pygame.draw.line(canvas, shade(skin, 0.6), P(cx_ - 0.04, cy_ - 0.012), P(cx_ + 0.04, cy_ + 0.012), LW(0.01))

    # ---------- نظارة شمس ملتفة
    if gear == "shades":
        lens = [RC(sx * 0.4 - 0.34, -0.13, 0.68, 0.32) for sx in (-1, 1)]
        soft(fm, (4, 2, 2), 0.04, lambda l, c: [pygame.draw.rect(l, c(130), pygame.Rect(rc.x + int(0.03 * k), rc.y + int(0.05 * k), rc.w, rc.h), border_radius=LW(0.13)) for rc in lens])
        lens_m = lambda m, c: [pygame.draw.rect(m, c, rc, border_radius=LW(0.13)) for rc in lens]
        for rc in lens:
            pygame.draw.rect(canvas, (12, 14, 18), rc, border_radius=LW(0.13))
        soft(lens_m, (110, 135, 180), 0.05, lambda l, c: [E(l, c(130), sx * 0.4 - 0.28, -0.12, 0.56, 0.1) for sx in (-1, 1)])
        soft(lens_m, (255, 255, 255), 0.012, lambda l, c: [pygame.draw.polygon(l, c(120), PL([(sx * 0.4 - 0.24, -0.11), (sx * 0.4 - 0.1, -0.11), (sx * 0.4 - 0.2, 0.17), (sx * 0.4 - 0.27, 0.17)])) for sx in (-1, 1)])
        for rc in lens:
            pygame.draw.rect(canvas, (76, 80, 92), rc, LW(0.022), border_radius=LW(0.13))
        pygame.draw.line(canvas, (22, 24, 30), P(-0.08, -0.05), P(0.08, -0.05), LW(0.05))
        for sx in (-1, 1):
            pygame.draw.line(canvas, (22, 24, 30), P(sx * 0.95, -0.05), P(sx * 0.72, -0.05), LW(0.04))

    # ---------- الخوذة
    dome = [(1.1 * math.cos(math.radians(a)), -0.2 + 1.0 * math.sin(math.radians(a))) for a in range(180, 361, 8)]
    helm_pts = dome + [(1.1, -0.2), (1.08, 0.35), (0.95, 0.5), (0.84, 0.42), (0.82, -0.1), (0.6, -0.36), (0.0, -0.45),
                       (-0.6, -0.36), (-0.82, -0.1), (-0.84, 0.42), (-0.95, 0.5), (-1.08, 0.35)]
    hm = mask_poly(helm_pts)
    pygame.draw.polygon(canvas, shade(helm, 0.45), PL([(x * 1.02, y * 1.02 + 0.02) for x, y in helm_pts]))
    pygame.draw.polygon(canvas, helm, PL(helm_pts))

    def helm_stripes(l):
        pygame.draw.rect(l, hacc + (255,), RC(-0.13, -1.4, 0.26, 1.1))
        pygame.draw.rect(l, hacc + (255,), RC(-0.33, -1.4, 0.05, 1.1))
    layer(hm, helm_stripes)
    hd = shade(helm, 0.18)
    soft(hm, hd, 0.2, lambda l, c: E(l, c(190), 0.2, -1.5, 1.7, 2.3))                    # ظل الجانب
    soft(hm, hd, 0.1, lambda l, c: E(l, c(95), -1.3, 0.0, 2.6, 0.7))
    soft(hm, tuple(min(255, int(v * 0.5 + 150)) for v in helm), 0.12, lambda l, c: E(l, c(120), -1.0, -1.35, 1.3, 0.75))
    soft(hm, (225, 238, 255), 0.07, lambda l, c: E(l, c(100), -0.9, -1.2, 0.7, 0.35))     # انعكاس السما
    soft(hm, (6, 8, 12), 0.05, lambda l, c: E(l, c(70), -1.2, -0.6, 2.4, 0.16))          # انعكاس الأفق
    soft(hm, (255, 255, 255), 0.012, lambda l, c: pygame.draw.lines(l, c(215), False, PL(_drv_spline([(-0.92, -0.62), (-0.74, -0.98), (-0.4, -1.2), (-0.12, -1.27)], 5, False)), LW(0.035)))
    soft(hm, (255, 255, 255), 0.02, lambda l, c: pygame.draw.lines(l, c(110), False, PL(_drv_spline([(-1.0, -0.4), (-0.96, -0.2), (-0.92, 0.1)], 5, False)), LW(0.03)))
    for sx in (-1, 1):                                                                   # فتحات جانبية
        pygame.draw.rect(canvas, (8, 8, 10), RC(sx * 0.98 - 0.045, 0.05, 0.09, 0.3), border_radius=LW(0.03))
    opening = _drv_spline([(0.84, 0.42), (0.82, -0.1), (0.6, -0.36), (0.0, -0.45), (-0.6, -0.36), (-0.82, -0.1), (-0.84, 0.42)], 6, False)
    pygame.draw.lines(canvas, (28, 28, 32), False, PL(opening), LW(0.1))                 # بطانة الخوذة
    pygame.draw.lines(canvas, (64, 64, 72), False, PL([(x * 0.985, y + 0.012) for x, y in opening]), LW(0.016))
    for i in range(0, len(opening), 3):                                                  # غرز البطانة
        x, y = opening[i]
        pygame.draw.circle(canvas, (96, 96, 106), P(x * 0.955, y + 0.02), max(1, LW(0.006)))
    for sx in (-1, 1):                                                                   # حزام الدقن
        pygame.draw.line(canvas, (22, 22, 26), P(sx * 0.9, 0.5), P(sx * 0.32, 1.12), LW(0.065))
        pygame.draw.line(canvas, (70, 70, 78), P(sx * 0.9 - 0.02, 0.5), P(sx * 0.32 - 0.02, 1.12), LW(0.008))
    pygame.draw.circle(canvas, (92, 96, 108), P(0.0, 1.14), LW(0.07))
    pygame.draw.circle(canvas, (190, 195, 206), P(-0.015, 1.125), LW(0.04))
    pygame.draw.circle(canvas, (60, 62, 72), P(0.0, 1.14), LW(0.07), LW(0.012))

    # ---------- نظارة واقية على الخوذة
    if gear == "goggles":
        soft(hm, (0, 0, 0), 0.05, lambda l, c: [E(l, c(150), sx * 0.4 - 0.36, -0.82, 0.78, 0.66) for sx in (-1, 1)] +
             [pygame.draw.line(l, c(110), P(-1.06, -0.47), P(1.06, -0.47), LW(0.22))])
        pygame.draw.line(canvas, (24, 24, 28), P(-1.08, -0.52), P(1.08, -0.52), LW(0.2))   # الستاب المطاطي
        sm = lambda m, c: pygame.draw.line(m, c, P(-1.08, -0.52), P(1.08, -0.52), LW(0.2))
        def ribs(l):
            for i in range(-22, 23):
                pygame.draw.line(l, (255, 255, 255, 18), P(i * 0.048, -0.64), P(i * 0.048, -0.4), 1)
        layer(sm, ribs)
        pygame.draw.line(canvas, (150, 152, 160), P(-0.9, -0.52), P(-0.62, -0.52), LW(0.025))
        tint = (96, 168, 228)
        for sx in (-1, 1):
            fr = RC(sx * 0.4 - 0.34, -0.86, 0.68, 0.56)
            pygame.draw.ellipse(canvas, (22, 22, 26), fr)
            pygame.draw.ellipse(canvas, (52, 52, 58), RC(sx * 0.4 - 0.3, -0.82, 0.6, 0.48))
            lr = RC(sx * 0.4 - 0.26, -0.78, 0.52, 0.4)
            lm2 = lambda m, c: pygame.draw.ellipse(m, c, lr)
            pygame.draw.ellipse(canvas, shade(tint, 0.62), lr)
            soft(lm2, (10, 30, 60), 0.08, lambda l, c: E(l, c(170), sx * 0.4 - 0.34, -0.5, 0.7, 0.3))
            soft(lm2, (255, 190, 110), 0.07, lambda l, c: E(l, c(90), sx * 0.4 - 0.05, -0.62, 0.3, 0.22))
            soft(lm2, (190, 225, 255), 0.04, lambda l, c: E(l, c(95), sx * 0.4 - 0.22, -0.78, 0.3, 0.14))
            soft(lm2, (255, 255, 255), 0.012, lambda l, c: pygame.draw.polygon(l, c(190), PL([(sx * 0.4 - 0.2, -0.76), (sx * 0.4 - 0.1, -0.76), (sx * 0.4 - 0.2, -0.56), (sx * 0.4 - 0.24, -0.58)])))
            pygame.draw.ellipse(canvas, (80, 82, 92), fr, LW(0.012))
        pygame.draw.rect(canvas, (30, 30, 34), RC(-0.08, -0.68, 0.16, 0.12), border_radius=LW(0.04))

    # ---------- تلاشي أسفل الصورة
    y0 = int(oy + 2.9 * k)
    fade = new()
    for yy in range(y0, H):
        a = int(255 * (1.0 - (yy - y0) / max(1, (H - y0))))
        pygame.draw.line(fade, (a, a, a, a), (0, yy), (W, yy), 1)
    top_fill = pygame.Surface((W, y0), pygame.SRCALPHA)
    top_fill.fill((255, 255, 255, 255))
    fade.blit(top_fill, (0, 0))
    canvas.blit(fade, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

    small = pygame.transform.smoothscale(canvas, (Wr, Hr))
    return small, Wr / 2, oy / S


def _render_driver(ch, r, blink):
    try:
        return _render_driver_real(ch, r, blink)
    except Exception:                       # لو حصل أي خطأ في الرسم الواقعي نرجع للرسم القديم بدل ما اللعبة تقف
        return _render_driver_legacy(ch, r, blink)


def draw_heart(surf, cx, cy, r, color):
    pygame.draw.circle(surf, color, (cx - r // 2, cy - r // 4), r // 2 + 1)
    pygame.draw.circle(surf, color, (cx + r // 2, cy - r // 4), r // 2 + 1)
    pygame.draw.polygon(surf, color, [(cx - r - 1, cy - r // 8), (cx + r + 1, cy - r // 8), (cx, cy + r)])


# ============================================================ مؤثرات بصرية مخزّنة (cache)
_glow_cache, _soft_cache, _shadow_cache, _car_cache = {}, {}, {}, {}
_decor_cache, _far_cache, _disc_cache = {}, {}, {}


def glow(radius, color):
    """هالة ضوء ناعمة؛ تُرسم بـ BLEND_RGB_ADD."""
    key = (radius, color)
    s = _glow_cache.get(key)
    if s is None:
        s = pygame.Surface((radius * 2, radius * 2))
        s.fill((0, 0, 0))
        steps = max(10, min(40, radius))
        for i in range(steps, 0, -1):
            f = i / steps
            k = (1 - f) ** 2
            c = (int(color[0] * k), int(color[1] * k), int(color[2] * k))
            pygame.draw.circle(s, c, (radius, radius), max(1, int(radius * f)))
        _glow_cache[key] = s
    return s


def add_glow(surf, cx, cy, radius, color):
    g = glow(int(radius), color)
    surf.blit(g, (int(cx - radius), int(cy - radius)), special_flags=pygame.BLEND_RGB_ADD)


def soft_circle(r, color, alpha):
    r = max(1, int(r))
    key = (r, color, int(alpha) // 12)
    s = _soft_cache.get(key)
    if s is None:
        s = pygame.Surface((r * 2 + 2, r * 2 + 2), pygame.SRCALPHA)
        a = key[2] * 12
        for f, k in ((1.0, 0.35), (0.78, 0.65), (0.55, 1.0)):
            pygame.draw.circle(s, color + (int(a * k),), (r + 1, r + 1), max(1, int(r * f)))
        _soft_cache[key] = s
    return s


def shadow_surface(w, h):
    key = (w, h)
    s = _shadow_cache.get(key)
    if s is None:
        s = pygame.Surface((w + 16, h + 16), pygame.SRCALPHA)
        for i, a in enumerate((9, 12, 15, 19, 24, 30)):
            inset = i * 2
            pygame.draw.rect(s, (0, 0, 0, a), (inset, inset, w + 16 - 2 * inset, h + 16 - 2 * inset),
                             border_radius=max(3, 14 - i * 2))
        _shadow_cache[key] = s
    return s


def disc_surface(r):
    s = _disc_cache.get(r)
    if s is None:
        s = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(s, (12, 14, 24, 175), (r, r), r)
        pygame.draw.circle(s, (255, 255, 255, 60), (r, r), r, 2)
        _disc_cache[r] = s
    return s


def render_sprite(w, h, fn, S=2):
    """يرسم بدقة مضاعفة ثم يصغّر لنعومة أفضل."""
    big = pygame.Surface((w * S, h * S), pygame.SRCALPHA)
    fn(big, S)
    return pygame.transform.smoothscale(big, (w, h))


# ============================================================ رسم السيارات
_SEGS = {"0": "abcdef", "1": "bc", "2": "abdeg", "3": "abcdg", "4": "bcfg", "5": "acdfg", "6": "acdefg",
         "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def _profile(prof):
    """نقط محيط متماثلة من (y, نصف العرض)."""
    return [(0.5 - hw, y) for y, hw in prof] + [(0.5 + hw, y) for y, hw in reversed(prof)]


class _Cv:
    """لوحة رسم للعربية: إحداثيات من 0 لـ 1 (x يمين، y من المقدمة للمؤخرة) + أدوات تفاصيل مشتركة."""
    S = 4

    def __init__(self, kind, color, stripe, player):
        self.w, self.h = RACE_MODELS[kind]["size"]
        S, pad = self.S, CAR_PAD
        self.surf = pygame.Surface(((self.w + 2 * pad) * S, self.h * S), pygame.SRCALPHA)
        self.ox, self.W, self.H = pad * S, self.w * S, self.h * S
        self.color, self.acc, self.player = color, stripe or WHITE, player
        self.dark, self.metal = shade(color, 0.5), (28, 28, 32)
        self.head = (255, 236, 160) if player else (255, 246, 205)
        self.glass, self.refl = (26, 40, 60), (70, 100, 138)

    # ---- أساسيات
    def P(self, x, y):
        return (self.ox + x * self.W, y * self.H)

    def poly(self, pts, col):
        pygame.draw.polygon(self.surf, col, [self.P(x, y) for x, y in pts])

    def sym(self, pts, col):                       # شكل + صورته في المراية
        self.poly(pts, col)
        self.poly([(1 - x, y) for x, y in pts], col)

    def line(self, a, b, col, wd=1.0):
        pygame.draw.line(self.surf, col, self.P(*a), self.P(*b), max(1, int(wd * self.S)))

    def sline(self, a, b, col, wd=1.0):
        self.line(a, b, col, wd)
        self.line((1 - a[0], a[1]), (1 - b[0], b[1]), col, wd)

    def rect(self, x0, y0, x1, y1, col, r=0.0, wd=0):
        pygame.draw.rect(self.surf, col, (self.ox + x0 * self.W, y0 * self.H, (x1 - x0) * self.W, (y1 - y0) * self.H),
                         wd and max(1, int(wd * self.S)), border_radius=int(r * self.S))

    def srect(self, x0, y0, x1, y1, col, r=0.0):
        self.rect(x0, y0, x1, y1, col, r)
        self.rect(1 - x1, y0, 1 - x0, y1, col, r)

    def circle(self, x, y, r, col, wd=0):
        pygame.draw.circle(self.surf, col, self.P(x, y), r * self.W, wd and max(1, int(wd * self.S)))

    def scircle(self, x, y, r, col, wd=0):
        self.circle(x, y, r, col, wd)
        self.circle(1 - x, y, r, col, wd)

    def ellipse(self, x0, y0, x1, y1, col):
        pygame.draw.ellipse(self.surf, col, (self.ox + x0 * self.W, y0 * self.H, (x1 - x0) * self.W, (y1 - y0) * self.H))

    def scaled(self, pts, sx, sy, dx=0.0, dy=0.0):
        return [(0.5 + (x - 0.5) * sx + dx, 0.5 + (y - 0.5) * sy + dy) for x, y in pts]

    # ---- الهيكل والكاوتش
    def shadow(self, pts):
        pygame.draw.polygon(self.surf, (8, 10, 16, 105),
                            [(self.ox + x * self.W + 2 * self.S, y * self.H + 3 * self.S) for x, y in pts])

    def body(self, out, tone=1.0):
        c = self.color
        self.poly(out, self.dark)
        self.poly(self.scaled(out, 0.94, 0.975), shade(c, 0.82 * tone))
        self.poly(self.scaled(out, 0.86, 0.95), c)
        self.poly(self.scaled(out, 0.60, 0.88, -0.05, 0.0), shade(c, 1.14))

    def tires(self, ys, tire, edge=0.5, disc=False):
        S, (tw, th) = self.S, tire
        for wy in ys:
            cy = wy * self.H
            for sx in (-1, 1):
                cx = self.ox + (0.5 + sx * edge) * self.W - sx * S
                r = (cx - tw * S / 2, cy - th * S / 2, tw * S, th * S)
                pygame.draw.rect(self.surf, (14, 14, 16), r, border_radius=3 * S)
                for k in (-0.30, -0.10, 0.10, 0.30):          # خطوط الكاوتش
                    pygame.draw.line(self.surf, (36, 36, 42), (r[0] + S, cy + k * th * S), (r[0] + tw * S - S, cy + k * th * S))
                pygame.draw.line(self.surf, self.acc, (cx, cy - th * S * 0.34), (cx, cy + th * S * 0.34), S)
                ix = cx - sx * tw * S / 2                       # الكاليبر الأحمر (فرامل)
                pygame.draw.rect(self.surf, (205, 40, 44), (min(ix, ix - sx * 2 * S), cy - 3 * S, 2 * S, 6 * S))
                if disc:                                        # غطا عجلة هوائي (فورمولا إي)
                    pygame.draw.circle(self.surf, (120, 130, 140), (cx, cy), tw * S * 0.36)
                    pygame.draw.circle(self.surf, self.acc, (cx, cy), tw * S * 0.36, max(1, S // 2))

    def arches(self, ys, color_k=0.62, hw=0.085, x_in=0.13):
        """فتحات الرفارف (ضل) على جناب الهيكل."""
        for wy in ys:
            self.sym([(0.5 - 0.50, wy - hw + 0.01), (0.5 - 0.50 + 0.0, wy - hw), (x_in, wy - hw - 0.01),
                      (x_in, wy + hw + 0.01), (0.5 - 0.50, wy + hw), (0.5 - 0.50, wy + hw - 0.01)],
                     shade(self.color, color_k))

    # ---- إكسسوارات
    def number(self, x, y, text, size, col=(20, 20, 24)):
        cx, cy = self.P(x, y)
        hh = size * self.W / 2
        hw, gap = hh * 0.5, hh * 1.4
        segs = {"a": ((-hw, -hh), (hw, -hh)), "b": ((hw, -hh), (hw, 0)), "c": ((hw, 0), (hw, hh)),
                "d": ((-hw, hh), (hw, hh)), "e": ((-hw, 0), (-hw, hh)), "f": ((-hw, -hh), (-hw, 0)),
                "g": ((-hw, 0), (hw, 0))}
        for i, ch in enumerate(text):
            dx = cx + (i - (len(text) - 1) / 2) * gap
            for s in _SEGS[ch]:
                (ax, ay), (bx, by) = segs[s]
                pygame.draw.line(self.surf, col, (dx + ax, cy + ay), (dx + bx, cy + by), max(2, int(self.S * 0.9)))

    def roundel(self, x, y, r, text, ring=(20, 20, 24)):
        self.circle(x, y, r, (244, 244, 246))
        self.circle(x, y, r, ring, 0.6)
        self.number(x, y, text, r * 1.25)

    def carbon(self, x0, y0, x1, y1, r=0.0):
        self.rect(x0, y0, x1, y1, (22, 24, 28), r)
        yy = y0 + 0.012
        while yy < y1 - 0.005:
            self.line((x0 + 0.005, yy), (x1 - 0.005, yy), (46, 48, 56), 0.5)
            yy += 0.02

    def checker(self, x0, y0, x1, y1, nx, ny):
        for i in range(nx):
            for j in range(ny):
                col = (240, 240, 244) if (i + j) % 2 == 0 else (20, 20, 24)
                self.rect(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny,
                          x0 + (x1 - x0) * (i + 1) / nx, y0 + (y1 - y0) * (j + 1) / ny, col)

    def louvers(self, x0, x1, y0, n, gap, col=(18, 18, 22)):
        for k in range(n):
            self.line((x0, y0 + k * gap), (x1, y0 + k * gap), col, 1.0)

    def mesh(self, x0, y0, x1, y1, col=(20, 20, 24)):
        self.rect(x0, y0, x1, y1, col, 0.4)
        for k in range(1, 4):
            self.line((x0 + (x1 - x0) * k / 4, y0), (x0 + (x1 - x0) * k / 4, y1), (60, 62, 70), 0.4)
        for k in range(1, 3):
            self.line((x0, y0 + (y1 - y0) * k / 3), (x1, y0 + (y1 - y0) * k / 3), (60, 62, 70), 0.4)

    def mirrors(self, y, dx=0.52, col=None):
        for sx in (-1, 1):
            cx = 0.5 + sx * dx
            self.rect(min(cx, cx + sx * 0.07), y - 0.025, max(cx, cx + sx * 0.07), y + 0.02, col or self.dark, 0.5)
            self.rect(min(cx, cx + sx * 0.05), y - 0.018, max(cx, cx + sx * 0.05), y + 0.012, self.acc, 0.3)

    def exhaust(self, x, y, r=0.035, glow=False):
        self.circle(x, y, r, (150, 154, 166))
        self.circle(x, y, r * 0.65, (10, 10, 12))
        if glow:
            self.circle(x, y, r * 0.35, self.acc)

    def rivets(self, pts, r=0.012):
        for x, y in pts:
            self.circle(x, y, r, (170, 174, 186))

    def cabin(self, glass, gi, roof=None, rear=True):
        y0, y1, y2, y3 = glass
        i0, i1, i2, i3 = gi
        self.poly([(i1, y1), (1 - i1, y1), (1 - i2, y2), (i2, y2)], roof or shade(self.color, 1.06))
        self.poly([(i0, y0), (1 - i0, y0), (1 - i1, y1), (i1, y1)], self.glass)
        self.poly([(i0 + 0.06, y0), (i0 + 0.20, y0), (i1 + 0.12, y1), (i1 + 0.02, y1)], self.refl)
        self.poly([(i0 + 0.26, y0 + 0.01), (1 - i0 - 0.10, y0 + 0.01), (1 - i1 - 0.04, y1 - 0.01), (i1 + 0.18, y1 - 0.01)],
                  (38, 56, 74))
        self.line((i1, y1), (1 - i1, y1), (14, 21, 30), 2)
        if rear and y3 > y2:
            self.poly([(i2, y2), (1 - i2, y2), (1 - i3, y3), (i3, y3)], self.glass)
            self.poly([(i2 + 0.03, y2), (i2 + 0.14, y2), (i3 + 0.10, y3), (i3 + 0.02, y3)], (50, 76, 108))
            self.line((i2, y2), (1 - i2, y2), (14, 21, 30), 2)
        self.sline((i1 - 0.01, y1), (i0 - 0.02, y0 + 0.01), shade(self.color, 0.5), 1)   # أعمدة السقف

    def wing(self, y0, y1, span=0.55, posts=0.27, py=(0.80, 0.92), col=None, carbon=True, rivets=True):
        for x in (posts, 1 - posts):
            self.line((x, py[0]), (x, py[1]), self.metal, 2)
        self.rect(0.5 - span, y0, 0.5 + span, y1, self.metal, 0.3)
        if carbon:
            self.carbon(0.5 - span + 0.02, y0 + 0.012, 0.5 + span - 0.02, y1 - 0.012)
        self.rect(0.5 - span + 0.02, y1 - 0.034, 0.5 + span - 0.02, y1 - 0.006, col or self.color, 0.2)
        self.rect(0.5 - span + 0.02, y1 - 0.012, 0.5 + span - 0.02, y1, self.acc)
        for sx in (-1, 1):                              # الجوانب (endplates)
            e = 0.5 + sx * span
            self.rect(min(e, e - sx * 0.04), y0 - 0.025, max(e, e - sx * 0.04), y1 + 0.012, self.dark, 0.3)
            self.rect(min(e, e - sx * 0.025), y0 - 0.015, max(e, e - sx * 0.025), y1 + 0.004, col or self.color, 0.3)
        if rivets:
            self.scircle(0.5 - span + 0.02, y0 + 0.01, 0.01, (200, 204, 214))

    def headlights(self, style):
        h = self.head
        if style == "slit":
            self.sym([(0.16, 0.05), (0.38, 0.02), (0.38, 0.04), (0.16, 0.07)], h)
            self.sym([(0.18, 0.075), (0.34, 0.055), (0.34, 0.065), (0.18, 0.085)], (200, 235, 255))   # DRL
        elif style == "square":
            for x0 in (0.07, 0.19):
                self.srect(x0, 0.014, x0 + 0.10, 0.05, h, 0.4)
        elif style == "round":
            self.scircle(0.21, 0.052, 0.062, (50, 52, 60))
            self.scircle(0.21, 0.052, 0.050, h)
            self.scircle(0.21, 0.052, 0.022, (255, 255, 255))
        elif style == "pods":
            for x in (0.20, 0.32):
                self.scircle(x, 0.05, 0.042, self.metal)
                self.scircle(x, 0.05, 0.032, h)
        elif style == "led":
            for k in range(3):
                self.sym([(0.14 + k * 0.08, 0.045 - k * 0.012), (0.20 + k * 0.08, 0.038 - k * 0.012),
                          (0.20 + k * 0.08, 0.052 - k * 0.012), (0.14 + k * 0.08, 0.058 - k * 0.012)], h)

    def taillights(self, style="bar", y=0.972):
        red, pink = (235, 30, 42), (255, 130, 130)
        if style == "bar":
            self.rect(0.14, y, 0.86, y + 0.02, red, 0.3)
            self.rect(0.30, y + 0.004, 0.70, y + 0.010, pink)
        elif style == "pair":
            self.srect(0.07, y - 0.012, 0.28, y + 0.018, red, 0.3)
        elif style == "single":
            self.rect(0.40, y - 0.005, 0.60, y + 0.02, red, 0.3)

    def done(self, scale):
        size = (max(1, int(round((self.w + 2 * CAR_PAD) * scale))), max(1, int(round(self.h * scale))))
        return pygame.transform.smoothscale(self.surf, size)


# ================================================================ 1) Street - GT3
def _draw_gt(c):
    out = _profile([(0.00, 0.26), (0.015, 0.36), (0.05, 0.43), (0.12, 0.48), (0.20, 0.50), (0.28, 0.46), (0.42, 0.42),
                    (0.54, 0.42), (0.66, 0.46), (0.76, 0.50), (0.88, 0.50), (0.96, 0.46), (1.0, 0.38)])
    c.shadow(out)
    c.tires((0.20, 0.78), (10, 19))
    c.body(out)
    c.arches((0.20, 0.78))
    for x in (0.41, 0.54):                                      # خطين سباق بحافة بيضا
        c.rect(x - 0.012, 0.04, x + 0.072, 0.96, (240, 240, 244))
        c.rect(x, 0.04, x + 0.06, 0.96, c.acc if c.acc != WHITE else c.dark)
    c.louvers(0.36, 0.64, 0.12, 6, 0.018)                       # فتحات الكبوت
    c.scircle(0.30, 0.095, 0.02, c.metal)
    c.scircle(0.28, 0.30, 0.02, c.metal)
    c.cabin((0.37, 0.47, 0.60, 0.69), (0.17, 0.24, 0.24, 0.18))
    c.carbon(0.33, 0.475, 0.67, 0.595)                          # سقف كربون
    c.roundel(0.5, 0.535, 0.095, "7")
    c.mirrors(0.43)
    c.carbon(0.04, 0.0, 0.96, 0.03)                             # سبليتر
    c.sym([(0.04, 0.03), (0.10, 0.03), (0.08, 0.075), (0.04, 0.06)], c.metal)        # دايف بلين
    c.headlights("slit")
    c.exhaust(0.06, 0.63)
    c.exhaust(0.94, 0.63)
    c.checker(0.40, 0.355, 0.60, 0.372, 10, 1)                  # شريط شطرنج على الزجاج
    c.wing(0.905, 0.995, 0.55, 0.27)
    c.taillights("bar", 0.89)


# ================================================================ 2) City - Touring hot-hatch
def _draw_touring(c):
    out = _profile([(0.00, 0.36), (0.02, 0.44), (0.07, 0.48), (0.16, 0.50), (0.26, 0.47), (0.38, 0.46), (0.58, 0.47),
                    (0.72, 0.50), (0.88, 0.50), (0.96, 0.47), (1.0, 0.42)])
    c.shadow(out)
    c.tires((0.21, 0.78), (9, 17))
    c.body(out)
    c.arches((0.21, 0.78), hw=0.09)
    c.srect(0.0, 0.34, 0.07, 0.72, c.acc)                                    # ديكال جانبي
    c.srect(0.07, 0.34, 0.085, 0.72, (240, 240, 244))
    c.poly([(0.30, 0.04), (0.70, 0.04), (0.78, 0.30), (0.22, 0.30)], shade(c.color, 1.28))    # كبوت فاتح
    c.mesh(0.34, 0.14, 0.66, 0.24)                                            # فتحة هوا بشبك
    c.scircle(0.27, 0.10, 0.02, c.metal)
    c.cabin((0.31, 0.42, 0.66, 0.80), (0.12, 0.20, 0.20, 0.14))
    c.rect(0.34, 0.48, 0.66, 0.60, shade(c.color, 1.35), 0.6)                 # فتحة سقف
    c.circle(0.5, 0.64, 0.025, c.metal)                                       # أنتينا
    c.roundel(0.5, 0.20, 0.095, "2")
    c.mirrors(0.355)
    c.headlights("round")
    c.mesh(0.36, 0.0, 0.64, 0.035)
    for sx in (-1, 1):                                                        # قفل سقف + سكة
        c.line((0.5 + sx * 0.28, 0.43), (0.5 + sx * 0.28, 0.70), c.metal, 1.5)
    # سبويلر هاتشباك مزدوج
    for x in (0.22, 0.78):
        c.line((x, 0.84), (x, 0.92), c.metal, 2)
    c.rect(0.04, 0.90, 0.96, 0.99, c.metal, 0.3)
    c.rect(0.07, 0.915, 0.93, 0.945, c.color, 0.2)
    c.rect(0.07, 0.95, 0.93, 0.972, c.acc)
    c.sym([(0.0, 0.89), (0.05, 0.89), (0.05, 1.0), (0.0, 1.0)], c.dark)
    c.taillights("single", 0.985)
    c.exhaust(0.80, 0.995, 0.03)


# ================================================================ 3) Racer - Formula (classic)
def _draw_formula(c):
    pods = 0.25
    tub = [(0.45, 0.0), (0.55, 0.0), (0.57, 0.10), (0.60, 0.20), (0.62, 0.30), (0.5 + pods, 0.40), (0.5 + pods, 0.66),
           (0.67, 0.80), (0.59, 0.93), (0.57, 1.0), (0.43, 1.0), (0.41, 0.93), (0.33, 0.80), (0.5 - pods, 0.66),
           (0.5 - pods, 0.40), (0.38, 0.30), (0.40, 0.20), (0.43, 0.10)]
    c.shadow(tub)
    c.tires((0.20,), (10, 19), 0.47)
    c.tires((0.79,), (11, 21), 0.47)
    for sx in (-1, 1):                                                         # تعليق
        for dy in (-0.035, 0.035):
            c.line((0.5 + sx * 0.12, 0.20 + dy), (0.5 + sx * 0.40, 0.20), c.metal, 1)
            c.line((0.5 + sx * 0.16, 0.79 + dy), (0.5 + sx * 0.40, 0.79), c.metal, 1)
    # جناح أمامي 3 طبقات
    c.rect(0.02, 0.0, 0.98, 0.04, c.metal, 0.2)
    c.rect(0.06, 0.008, 0.94, 0.026, c.acc)
    c.rect(0.12, 0.045, 0.88, 0.065, c.metal, 0.2)
    c.rect(0.12, 0.049, 0.88, 0.058, c.color)
    c.rect(0.28, 0.07, 0.72, 0.085, c.metal, 0.2)
    for sx in (-1, 1):
        e = 0.5 + sx * 0.48
        c.rect(min(e, e - sx * 0.04), -0.005, max(e, e - sx * 0.04), 0.10, c.color, 0.3)
        c.rect(min(e, e - sx * 0.02), 0.0, max(e, e - sx * 0.02), 0.10, c.acc)
    c.body(tub)
    c.poly([(0.46, 0.0), (0.54, 0.0), (0.545, 0.26), (0.455, 0.26)], c.acc)             # أنف ملوّن
    for sx in (-1, 1):                                                          # بارج بورد
        c.line((0.5 + sx * 0.14, 0.34), (0.5 + sx * 0.22, 0.34), c.metal, 1)
        c.line((0.5 + sx * 0.14, 0.38), (0.5 + sx * 0.22, 0.38), c.metal, 1)
    c.srect(0.28, 0.43, 0.36, 0.52, (14, 14, 18), 0.5)                          # مدخل هوا الجناب
    c.srect(0.30, 0.56, 0.34, 0.64, (240, 240, 244))                            # إعلانات
    c.srect(0.30, 0.66, 0.34, 0.69, c.acc)
    c.poly([(0.44, 0.46), (0.56, 0.46), (0.545, 0.54), (0.455, 0.54)], (14, 14, 18))        # إيرو بوكس
    c.poly([(0.46, 0.54), (0.54, 0.54), (0.55, 0.94), (0.45, 0.94)], shade(c.color, 0.72))
    c.line((0.5, 0.54), (0.5, 0.94), c.acc, 1.5)
    c.number(0.5, 0.60, "27", 0.12, (240, 240, 244))
    c.ellipse(0.38, 0.30, 0.62, 0.49, (16, 18, 24))                             # كوكبيت
    c.circle(0.5, 0.40, 0.068, c.acc)
    c.circle(0.5, 0.405, 0.048, (236, 238, 244))
    c.rect(0.46, 0.385, 0.54, 0.407, (24, 40, 60), 0.4)
    c.sline((0.39, 0.46), (0.44, 0.31), (24, 24, 28), 1)
    c.line((0.44, 0.31), (0.56, 0.31), (24, 24, 28), 1)
    c.srect(0.30, 0.355, 0.36, 0.385, c.dark, 0.4)                              # مرايات
    c.scircle(0.085 + 0.415, 0.03, 0.02, c.head)
    # جناح خلفي
    c.line((0.44, 0.88), (0.44, 0.95), c.metal, 2)
    c.line((0.56, 0.88), (0.56, 0.95), c.metal, 2)
    c.rect(0.04, 0.915, 0.96, 0.99, c.metal, 0.2)
    c.rect(0.06, 0.925, 0.94, 0.958, c.color)
    c.rect(0.06, 0.962, 0.94, 0.978, c.acc)
    c.rect(0.44, 0.905, 0.56, 0.915, (80, 84, 96))                             # DRS
    for sx in (-1, 1):
        e = 0.5 + sx * 0.48
        c.rect(min(e, e - sx * 0.04), 0.89, max(e, e - sx * 0.04), 1.0, c.dark, 0.3)
    c.rect(0.46, 0.99, 0.54, 1.0, (235, 30, 42))
    c.exhaust(0.5, 0.93, 0.022, True)


# ================================================================ 4) Muscle - Stock car
def _draw_stock(c):
    out = _profile([(0.00, 0.40), (0.01, 0.47), (0.06, 0.50), (0.30, 0.50), (0.70, 0.50), (0.95, 0.50), (1.0, 0.46)])
    c.shadow(out)
    c.tires((0.19, 0.80), (11, 20))
    c.body(out)
    c.arches((0.19, 0.80), hw=0.09)
    for sx in (-1, 1):                                                          # شرايط الجناب
        c.rect(min(0.5 + sx * 0.5, 0.5 + sx * 0.40), 0.30, max(0.5 + sx * 0.5, 0.5 + sx * 0.40), 0.72, c.acc)
        c.rect(min(0.5 + sx * 0.40, 0.5 + sx * 0.38), 0.30, max(0.5 + sx * 0.40, 0.5 + sx * 0.38), 0.72, (240, 240, 244))
    c.poly([(0.30, 0.05), (0.70, 0.05), (0.66, 0.30), (0.34, 0.30)], shade(c.color, 1.25))      # كبوت منتفخ
    c.poly([(0.36, 0.06), (0.64, 0.06), (0.60, 0.26), (0.40, 0.26)], c.acc)
    c.roundel(0.5, 0.165, 0.10, "3")
    c.mesh(0.30, 0.012, 0.70, 0.04)                                             # جريل
    c.scircle(0.22, 0.09, 0.02, c.metal)
    c.cabin((0.34, 0.44, 0.62, 0.74), (0.14, 0.22, 0.22, 0.15))
    for k in range(1, 5):                                                       # شبك نوافذ
        c.line((0.17 + k * 0.012, 0.34 + k * 0.016), (0.20, 0.34 + k * 0.016), (14, 21, 30), 0.5)
    c.rect(0.34, 0.47, 0.66, 0.60, shade(c.color, 1.3), 0.4)
    c.number(0.5, 0.535, "88", 0.15, (20, 20, 24))
    c.mirrors(0.42, 0.5)
    c.headlights("square")
    c.exhaust(0.02, 0.55, 0.03)
    c.exhaust(0.98, 0.55, 0.03)
    c.checker(0.10, 0.80, 0.90, 0.835, 14, 1)                                   # شريط شطرنج صندوق
    c.rect(0.0, 0.90, 1.0, 0.985, c.metal, 0.3)
    c.rect(0.02, 0.915, 0.98, 0.955, c.color, 0.2)
    c.rect(0.02, 0.96, 0.98, 0.975, c.acc)
    c.sym([(0.0, 0.88), (0.04, 0.88), (0.04, 1.0), (0.0, 1.0)], c.dark)
    c.sline((0.20, 0.84), (0.20, 0.90), c.metal, 2)
    c.taillights("pair", 0.99)


# ================================================================ 5) Explorer - Baja trophy truck
def _draw_baja(c):
    out = _profile([(0.00, 0.38), (0.02, 0.46), (0.08, 0.50), (0.22, 0.50), (0.32, 0.44), (0.70, 0.44), (0.80, 0.50),
                    (0.94, 0.50), (1.0, 0.44)])
    c.shadow(out)
    c.tires((0.20, 0.80), (12, 22))
    c.body(out)
    c.arches((0.20, 0.80), hw=0.095)
    c.rivets([(0.02, 0.13), (0.02, 0.20), (0.02, 0.27), (0.98, 0.13), (0.98, 0.20), (0.98, 0.27),
              (0.02, 0.73), (0.02, 0.80), (0.02, 0.87), (0.98, 0.73), (0.98, 0.80), (0.98, 0.87)])
    c.checker(0.20, 0.06, 0.80, 0.095, 16, 1)
    for x in (0.43, 0.53):                                                      # شريطين
        c.rect(x, 0.10, x + 0.05, 0.27, c.acc)
    c.louvers(0.32, 0.68, 0.14, 5, 0.025)
    # بامبر معدن
    c.rect(0.06, 0.0, 0.94, 0.03, (70, 74, 84), 0.4)
    c.rect(0.10, 0.006, 0.90, 0.014, (150, 154, 166))
    c.headlights("square")
    # كابينة مفتوحة وقفص
    c.poly([(0.14, 0.37), (0.86, 0.37), (0.80, 0.68), (0.20, 0.68)], (20, 22, 28))
    c.poly([(0.16, 0.28), (0.84, 0.28), (0.86, 0.37), (0.14, 0.37)], c.glass)
    c.poly([(0.22, 0.285), (0.34, 0.285), (0.31, 0.365), (0.20, 0.365)], c.refl)
    for x in (0.34, 0.66):
        c.circle(x, 0.47, 0.058, (236, 238, 244))
        c.circle(x, 0.47, 0.058, c.acc, 1)
        c.circle(x, 0.455, 0.036, (30, 30, 36))
    c.line((0.14, 0.37), (0.80, 0.68), c.metal, 2)
    c.line((0.86, 0.37), (0.20, 0.68), c.metal, 2)
    c.line((0.14, 0.37), (0.86, 0.37), c.metal, 2.5)
    c.line((0.20, 0.68), (0.80, 0.68), c.metal, 2.5)
    c.line((0.14, 0.37), (0.20, 0.68), c.metal, 2)
    c.line((0.86, 0.37), (0.80, 0.68), c.metal, 2)
    c.rect(0.14, 0.255, 0.86, 0.285, c.metal, 0.4)                              # لايت بار
    for k in range(6):
        c.circle(0.20 + k * 0.12, 0.27, 0.03, (255, 236, 150))
    c.roundel(0.5, 0.78, 0.09, "6")
    c.circle(0.5, 0.905, 0.14, (16, 16, 18))                                    # استبن
    c.circle(0.5, 0.905, 0.09, (40, 42, 48))
    c.circle(0.5, 0.905, 0.045, (150, 154, 166))
    c.srect(0.10, 0.935, 0.20, 1.0, c.metal)
    c.exhaust(0.12, 0.72, 0.035)
    c.srect(0.30, 0.94, 0.36, 0.99, (235, 30, 42), 0.2)
    c.srect(0.04, 0.62, 0.09, 0.70, c.metal, 0.3)                               # ستيب جانبي


# ================================================================ 6) Hyper - LMP prototype
def _draw_lmp(c):
    out = _profile([(0.00, 0.18), (0.04, 0.30), (0.12, 0.40), (0.22, 0.46), (0.34, 0.48), (0.50, 0.47), (0.64, 0.46),
                    (0.78, 0.42), (0.90, 0.32), (0.98, 0.22), (1.0, 0.16)])
    c.shadow(out)
    c.tires((0.20, 0.76), (10, 20))
    c.body(out)
    for wy in (0.20, 0.76):                                                      # رفارف تغطي العجل
        for sx in (-1, 1):
            x0 = 0.5 + sx * 0.40
            c.ellipse(x0 - 0.13, wy - 0.12, x0 + 0.13, wy + 0.12, shade(c.color, 0.9))
            c.ellipse(x0 - 0.10, wy - 0.10, x0 + 0.10, wy + 0.10, c.color)
    c.sym([(0.14, 0.13), (0.28, 0.13), (0.28, 0.15), (0.14, 0.15)], c.metal)    # فتحات رفرف أمامي
    c.sym([(0.14, 0.17), (0.28, 0.17), (0.28, 0.19), (0.14, 0.19)], c.metal)
    c.sym([(0.14, 0.21), (0.28, 0.21), (0.28, 0.23), (0.14, 0.23)], c.metal)
    c.line((0.5, 0.0), (0.5, 0.30), c.acc, 1.2)
    c.sline((0.46, 0.02), (0.36, 0.24), c.acc, 0.8)                              # خطوط الأنف
    c.poly([(0.47, 0.30), (0.53, 0.30), (0.52, 0.97), (0.48, 0.97)], c.acc)      # عمود فقري
    c.sym([(0.27, 0.44), (0.34, 0.44), (0.33, 0.52), (0.26, 0.52)], (14, 14, 18))  # مدخل هوا
    # كابينة فقاعة
    c.ellipse(0.30, 0.31, 0.70, 0.62, (18, 20, 28))
    c.ellipse(0.33, 0.33, 0.67, 0.60, c.glass)
    c.poly([(0.38, 0.35), (0.46, 0.34), (0.43, 0.50), (0.37, 0.49)], c.refl)
    c.circle(0.5, 0.47, 0.06, c.acc)
    c.circle(0.5, 0.473, 0.042, (236, 238, 244))
    c.roundel(0.5, 0.15, 0.075, "9")
    c.headlights("led")
    c.sline((0.30, 0.66), (0.30, 0.90), c.dark, 1.5)                             # زعانف جانبية
    c.sym([(0.20, 0.82), (0.23, 0.82), (0.26, 0.96), (0.22, 0.96)], c.dark)
    c.poly([(0.485, 0.62), (0.515, 0.62), (0.53, 0.99), (0.47, 0.99)], c.dark)   # زعنفة ذيل
    c.poly([(0.495, 0.62), (0.505, 0.62), (0.51, 0.99), (0.49, 0.99)], c.acc)
    c.carbon(0.24, 0.935, 0.76, 0.99)                                            # ديفيوزر
    for k in range(1, 6):
        c.line((0.24 + k * 0.087, 0.935), (0.24 + k * 0.087, 0.99), (60, 62, 70), 0.6)
    c.wing(0.89, 0.955, 0.50, 0.30, py=(0.78, 0.90))
    c.taillights("bar", 0.99)


# ================================================================ 7) Rally X - WRC
def _draw_wrc(c):
    out = _profile([(0.00, 0.36), (0.02, 0.44), (0.08, 0.48), (0.18, 0.50), (0.27, 0.46), (0.45, 0.45), (0.66, 0.46),
                    (0.76, 0.50), (0.90, 0.50), (0.97, 0.46), (1.0, 0.42)])
    c.shadow(out)
    c.tires((0.19, 0.81), (11, 21))
    c.body(out)
    c.arches((0.19, 0.81), hw=0.10)
    for k in range(3):                                                           # سهام ليفري
        y = 0.07 + k * 0.075
        c.poly([(0.5, y), (0.74, y + 0.07), (0.74, y + 0.095), (0.5, y + 0.03), (0.26, y + 0.095), (0.26, y + 0.07)],
               c.acc if k != 1 else shade(c.color, 0.7))
    c.mesh(0.34, 0.23, 0.66, 0.31)                                               # فتحة كبوت كبيرة
    c.louvers(0.34, 0.66, 0.325, 3, 0.012)
    c.scircle(0.26, 0.095, 0.02, c.metal)
    c.rect(0.14, 0.355, 0.86, 0.385, c.acc, 0.4)                                 # بانر الزجاج
    c.cabin((0.385, 0.45, 0.66, 0.79), (0.10, 0.16, 0.16, 0.10))
    c.rect(0.14, 0.355, 0.86, 0.385, c.acc, 0.4)
    # سنوركل وفتحة سقف
    c.poly([(0.42, 0.49), (0.58, 0.49), (0.55, 0.58), (0.45, 0.58)], (20, 20, 24))
    c.poly([(0.44, 0.50), (0.56, 0.50), (0.54, 0.55), (0.46, 0.55)], (56, 58, 66))
    c.rect(0.36, 0.60, 0.64, 0.64, shade(c.color, 1.3), 0.5)
    c.number(0.5, 0.67, "5", 0.13)
    c.mirrors(0.395)
    c.headlights("pods")
    c.mesh(0.34, 0.0, 0.66, 0.03)
    c.scircle(0.07, 0.025, 0.02, (235, 40, 50))                                  # حلقات سحب حمرا
    c.srect(0.0, 0.50, 0.04, 0.82, c.dark)                                       # سايد سكيرت
    c.srect(0.04, 0.945, 0.15, 1.0, c.metal, 0.3)                                # مادجارد
    c.srect(0.0, 0.75, 0.06, 0.87, c.acc)
    c.wing(0.895, 0.985, 0.56, 0.26, py=(0.80, 0.92))
    c.exhaust(0.80, 0.80, 0.03)
    c.taillights("pair", 0.99)


# ================================================================ 8) Drift GT
def _draw_drifter(c):
    out = _profile([(0.00, 0.28), (0.02, 0.38), (0.06, 0.46), (0.14, 0.50), (0.22, 0.46), (0.34, 0.42), (0.60, 0.42),
                    (0.74, 0.46), (0.82, 0.50), (0.92, 0.50), (1.0, 0.42)])
    # توهج نيون تحت العربية
    glow = tuple(min(255, v) for v in c.acc)
    c.poly(c.scaled(out, 1.08, 1.04), (glow[0], glow[1], glow[2], 70))
    c.shadow(out)
    c.tires((0.21, 0.79), (10, 19), 0.52)
    c.body(out)
    c.arches((0.21, 0.79))
    c.rivets([(0.07, 0.15), (0.05, 0.20), (0.07, 0.25), (0.93, 0.15), (0.95, 0.20), (0.93, 0.25),
              (0.05, 0.74), (0.04, 0.79), (0.05, 0.84), (0.95, 0.74), (0.96, 0.79), (0.95, 0.84)])
    c.poly([(0.0, 0.40), (0.30, 0.04), (0.42, 0.04), (0.10, 0.60), (0.0, 0.60)], c.acc)        # شريط قُطري
    c.poly([(1.0, 0.40), (0.70, 0.04), (0.58, 0.04), (0.90, 0.60), (1.0, 0.60)], shade(c.color, 0.6))
    for k, col in enumerate(((255, 80, 120), (255, 220, 60), (80, 200, 255), (120, 255, 130), (255, 130, 40))):   # ستيكرات
        c.rect(0.60 + (k % 3) * 0.07, 0.17 + (k // 3) * 0.06, 0.65 + (k % 3) * 0.07, 0.21 + (k // 3) * 0.06, col, 0.3)
    c.srect(0.32, 0.12, 0.40, 0.19, (14, 14, 18), 0.4)                           # NACA كبوت
    c.cabin((0.34, 0.44, 0.61, 0.71), (0.18, 0.26, 0.26, 0.20))
    c.carbon(0.36, 0.45, 0.64, 0.60)
    c.number(0.5, 0.525, "69", 0.12, (240, 240, 244))
    c.mirrors(0.40, 0.52, c.acc)
    c.sym([(0.0, 0.0), (0.18, 0.0), (0.18, 0.025), (0.04, 0.04), (0.0, 0.04)], c.metal)       # سبليتر
    for sx in (-1, 1):                                                          # كاناردات مزدوجة
        for dy in (0.0, 0.035):
            c.poly([(0.5 + sx * 0.50, 0.10 + dy), (0.5 + sx * 0.36, 0.075 + dy), (0.5 + sx * 0.36, 0.095 + dy),
                    (0.5 + sx * 0.50, 0.12 + dy)], c.metal)
    c.headlights("slit")
    c.srect(0.0, 0.50, 0.04, 0.70, c.metal)                                      # سايد سكيرت
    # جناح بطة عالي
    for x in (0.22, 0.78):
        c.line((x, 0.78), (x, 0.90), c.metal, 2.5)
    c.rect(-0.02, 0.89, 1.02, 0.975, c.metal, 0.3)
    c.rect(0.0, 0.90, 1.0, 0.94, c.color, 0.2)
    c.rect(0.0, 0.94, 1.0, 0.96, c.acc)
    c.sym([(-0.04, 0.87), (0.02, 0.87), (0.02, 1.0), (-0.04, 1.0)], c.dark)
    c.exhaust(0.14, 0.99, 0.035, True)
    c.taillights("bar", 0.985)


# ================================================================ 9) Phantom - stealth delta
def _draw_stealth(c):
    out = _profile([(0.00, 0.05), (0.06, 0.13), (0.16, 0.27), (0.30, 0.41), (0.44, 0.47), (0.58, 0.50), (0.72, 0.50),
                    (0.84, 0.46), (0.93, 0.40), (0.97, 0.36), (1.0, 0.30)])
    c.shadow(out)
    c.tires((0.22, 0.78), (10, 20), 0.46)
    c.body(out, tone=0.9)
    # وجوه (facets) بدرجات مختلفة
    c.poly([(0.5, 0.0), (0.5, 0.40), (0.30, 0.30), (0.40, 0.10)], shade(c.color, 1.35))
    c.poly([(0.5, 0.0), (0.60, 0.10), (0.70, 0.30), (0.5, 0.40)], shade(c.color, 0.75))
    c.poly([(0.5, 0.40), (0.30, 0.30), (0.20, 0.60), (0.38, 0.70)], shade(c.color, 1.18))
    c.poly([(0.5, 0.40), (0.70, 0.30), (0.80, 0.60), (0.62, 0.70)], shade(c.color, 0.66))
    c.poly([(0.38, 0.70), (0.5, 0.40), (0.62, 0.70), (0.5, 0.92)], shade(c.color, 0.95))
    glow = c.acc
    c.line((0.5, 0.02), (0.5, 0.40), glow, 0.8)
    c.sline((0.5, 0.40), (0.30, 0.30), glow, 0.8)
    c.sline((0.30, 0.30), (0.40, 0.10), glow, 0.8)
    c.sline((0.5, 0.40), (0.38, 0.70), glow, 0.8)
    c.sline((0.38, 0.70), (0.5, 0.92), glow, 0.8)
    # كابينة شق
    c.poly([(0.40, 0.34), (0.60, 0.34), (0.57, 0.56), (0.43, 0.56)], (12, 16, 24))
    c.poly([(0.42, 0.36), (0.50, 0.35), (0.47, 0.50), (0.43, 0.50)], c.refl)
    c.sline((0.60, 0.34), (0.57, 0.56), glow, 0.8)
    c.line((0.43, 0.56), (0.57, 0.56), glow, 0.8)
    c.rect(0.44, 0.145, 0.56, 0.17, (240, 240, 244), 0.3)                        # ماسك الأنف
    c.sym([(0.38, 0.065), (0.47, 0.03), (0.47, 0.045), (0.38, 0.085)], c.head)
    c.srect(0.18, 0.50, 0.23, 0.62, (14, 14, 18), 0.5)                           # مداخل
    # زعنفتين ذيل
    for x in (0.30, 0.70):
        c.poly([(x - 0.015, 0.74), (x + 0.015, 0.74), (x + 0.02, 0.98), (x - 0.02, 0.98)], c.dark)
        c.poly([(x - 0.005, 0.74), (x + 0.005, 0.74), (x + 0.008, 0.98), (x - 0.008, 0.98)], glow)
    c.sym([(0.0, 0.62), (0.07, 0.56), (0.07, 0.70), (0.0, 0.74)], c.dark)       # أجنحة صغيرة
    c.rect(0.16, 0.975, 0.84, 0.99, glow, 0.4)                                   # شريط ضوء ذيل
    c.exhaust(0.40, 0.985, 0.04, True)
    c.exhaust(0.60, 0.985, 0.04, True)
    c.number(0.5, 0.80, "1", 0.10, glow)


# ================================================================ 10) Volt GT - Formula E
def _draw_formula_e(c):
    pods = 0.29
    tub = [(0.43, 0.0), (0.57, 0.0), (0.61, 0.09), (0.64, 0.20), (0.5 + pods, 0.34), (0.5 + pods, 0.64), (0.5 + 0.22, 0.84),
           (0.5 + 0.14, 0.96), (0.5 + 0.09, 1.0), (0.5 - 0.09, 1.0), (0.5 - 0.14, 0.96), (0.5 - 0.22, 0.84),
           (0.5 - pods, 0.64), (0.5 - pods, 0.34), (0.36, 0.20), (0.39, 0.09)]
    c.shadow(tub)
    c.tires((0.19,), (10, 19), 0.48, disc=True)
    c.tires((0.80,), (11, 21), 0.48, disc=True)
    for sx in (-1, 1):
        c.line((0.5 + sx * 0.14, 0.19), (0.5 + sx * 0.42, 0.19), c.metal, 1.2)
        c.line((0.5 + sx * 0.18, 0.80), (0.5 + sx * 0.42, 0.80), c.metal, 1.2)
    # جناح أمامي على شكل U
    c.rect(0.04, 0.0, 0.96, 0.035, c.metal, 0.3)
    c.rect(0.08, 0.008, 0.92, 0.026, c.acc)
    c.srect(0.0, -0.0, 0.09, 0.11, c.color, 0.4)
    c.srect(0.0, 0.0, 0.035, 0.11, c.acc)
    c.rect(0.30, 0.04, 0.70, 0.058, c.metal, 0.2)
    c.body(tub)
    c.poly([(0.5, 0.0), (0.56, 0.1), (0.5, 0.2), (0.44, 0.1)], shade(c.color, 1.3))
    # خلايا البطارية
    c.rect(0.40, 0.46, 0.60, 0.80, (18, 20, 26), 0.5)
    for k in range(7):
        c.rect(0.43, 0.48 + k * 0.045, 0.57, 0.505 + k * 0.045, c.acc, 0.3)
    c.sline((0.5 - pods + 0.03, 0.40), (0.5 - pods + 0.03, 0.66), c.acc, 1.2)
    c.srect(0.24, 0.70, 0.30, 0.77, c.dark, 0.3)                                # فتحة تبريد
    # كوكبيت وهالو سميك
    c.ellipse(0.38, 0.27, 0.62, 0.44, (16, 18, 24))
    c.circle(0.5, 0.36, 0.062, c.acc)
    c.circle(0.5, 0.365, 0.044, (236, 238, 244))
    c.rect(0.46, 0.35, 0.54, 0.372, (24, 40, 60), 0.4)
    c.sline((0.38, 0.44), (0.43, 0.28), (24, 24, 28), 2)
    c.line((0.43, 0.28), (0.57, 0.28), (24, 24, 28), 2)
    c.circle(0.5, 0.28, 0.02, c.acc)
    c.roundel(0.5, 0.135, 0.07, "4")
    c.srect(0.33, 0.30, 0.38, 0.34, c.dark, 0.4)
    c.rect(0.44, 0.045, 0.56, 0.06, (255, 255, 255))
    # كوفرات العجل الخلفي + جناح
    for sx in (-1, 1):
        e = 0.5 + sx * 0.46
        c.ellipse(min(e, e - sx * 0.14) - 0.0, 0.70, max(e, e - sx * 0.14), 0.90, shade(c.color, 0.9))
    c.rect(0.10, 0.92, 0.90, 0.99, c.metal, 0.3)
    c.rect(0.12, 0.93, 0.88, 0.965, c.color)
    c.rect(0.12, 0.968, 0.88, 0.982, c.acc)
    c.sline((0.12, 0.90), (0.12, 1.0), c.dark, 2.5)
    c.line((0.44, 0.88), (0.44, 0.94), c.metal, 2)
    c.line((0.56, 0.88), (0.56, 0.94), c.metal, 2)
    c.circle(0.5, 0.905, 0.022, c.acc)                                          # بورت الشحن
    c.rect(0.46, 0.99, 0.54, 1.0, (235, 30, 42))


_RACE_DRAW = {"gt": _draw_gt, "touring": _draw_touring, "formula": _draw_formula, "stock": _draw_stock,
              "baja": _draw_baja, "lmp": _draw_lmp, "wrc": _draw_wrc, "drifter": _draw_drifter,
              "stealth": _draw_stealth, "formula_e": _draw_formula_e}


def build_race(kind, color, stripe, player, scale):
    """بيرسم عربية السباق بتاعت الجراج (كل عربية بدالة رسم مستقلة)."""
    c = _Cv(kind, color, stripe, player)
    _RACE_DRAW[kind](c)
    return c.done(scale)


def car_surface(kind, color, stripe=None, player=False, scale=1.0):
    key = (kind, color, stripe, player, round(scale, 2))
    s = _car_cache.get(key)
    if s is None:
        if kind == "truck":
            s = build_truck(color, scale)
        elif kind == "pickup":
            s = build_pickup(color, scale)
        elif kind == "bus":
            s = build_bus(color, scale)
        elif kind == "bike":
            s = build_bike(color, stripe, scale)
        elif kind in RACE_MODELS:
            s = build_race(kind, color, stripe, player, scale)
        else:
            s = build_car(kind, color, stripe, player, scale)
        _car_cache[key] = s
    return s


_dmg_cache = {}


def damaged_surface(base, tier, kind, color):
    """نسخة مخدوشة من عربية اللاعب (خدوش + زجاج مشروخ + بقع سودا) حسب عدد الخبطات، بتتخزّن مرة واحدة."""
    if tier <= 0:
        return base
    key = (kind, color, tier)
    s = _dmg_cache.get(key)
    if s is None:
        s = base.copy()
        rnd = random.Random(len(kind) * 97 + tier * 13)
        w, h = s.get_size()
        for _ in range(tier * 4):                                  # خدوش فاتحة وغامقة
            x, y = rnd.randint(int(w * 0.24), int(w * 0.76)), rnd.randint(int(h * 0.08), int(h * 0.90))
            dx, dy = rnd.randint(-6, 6), rnd.randint(4, 12)
            pygame.draw.line(s, (26, 22, 24), (x, y), (x + dx, y + dy), 1)
            pygame.draw.line(s, (214, 214, 220), (x + 1, y), (x + 1 + dx, y + dy), 1)
        if tier >= 2:                                              # زجاج مشروخ على شكل نجمة
            cx, cy = w // 2 + rnd.randint(-5, 5), int(h * 0.38)
            for a in range(0, 360, 40):
                r = rnd.randint(4, 9)
                pygame.draw.line(s, (214, 228, 242), (cx, cy), (cx + math.cos(math.radians(a)) * r, cy + math.sin(math.radians(a)) * r), 1)
        if tier >= 3:                                              # بقع حريق/زيت + كشاف مكسور
            pygame.draw.ellipse(s, (18, 18, 22), (int(w * 0.18), int(h * 0.02), int(w * 0.26), int(h * 0.06)))
            pygame.draw.ellipse(s, (22, 20, 20), (int(w * 0.52), int(h * 0.60), int(w * 0.24), int(h * 0.14)))
        _dmg_cache[key] = s
    return s


ROAD_SIGNS = ["CAIRO  120 km", "ALEXANDRIA  80 km", "AIRPORT  35 km", "SUEZ  140 km", "GIZA  12 km", "ASWAN  880 km", "PORT SAID  90 km"]
SPEED_LIMITS = (60, 80, 100, 120)


def _helpers(surf, ox, W, H):
    def P(x, y):
        return (ox + x * W, y * H)

    def poly(pts, col):
        pygame.draw.polygon(surf, col, [P(x, y) for x, y in pts])

    def scaled(pts, sx, sy, dx=0.0, dy=0.0, c=(0.5, 0.5)):
        return [(c[0] + (x - c[0]) * sx + dx, c[1] + (y - c[1]) * sy + dy) for x, y in pts]

    return P, poly, scaled


def _wheels(surf, ox, W, H, ys, S):
    for wy in ys:
        cy = wy * H
        for lx, edge in ((ox - 5 * S, ox - 5 * S + 1), (ox + W - 4 * S, ox + W - 4 * S + 5 * S)):
            pygame.draw.rect(surf, (16, 16, 18), (lx, cy - 9 * S, 9 * S, 18 * S), border_radius=3 * S)
            pygame.draw.rect(surf, (58, 58, 66), (edge if lx < ox else edge - S, cy - 7 * S, S, 14 * S))
            pygame.draw.line(surf, (128, 132, 144), (lx + 4 * S, cy - 5 * S),
                             (lx + 4 * S, cy + 5 * S), max(1, S // 2))
            for ty in range(-8, 9, 3):                         # حزوز الكاوتش
                pygame.draw.line(surf, (34, 34, 40), (lx + S, cy + ty * S), (lx + 8 * S, cy + ty * S), max(1, S // 2))


def build_car(kind, color, stripe, player, scale):
    m = MODELS[kind]
    w, h = m["size"]
    S, pad = 4, CAR_PAD
    surf = pygame.Surface(((w + 2 * pad) * S, h * S), pygame.SRCALPHA)
    ox, W, H = pad * S, w * S, h * S
    P, poly, scaled = _helpers(surf, ox, W, H)
    feats = m["feats"]
    y0, y1, y2, y3 = m["glass"]
    i0, i1, i2, i3 = m["gi"]
    dark = shade(color, 0.5)

    out = body_outline(*m["shape"])
    # Soft cast shadow, offset down and right to lift the sprite from the road.
    shadow_pts = [(ox + x * W + 2 * S, y * H + 3 * S) for x, y in out]
    pygame.draw.polygon(surf, (8, 10, 16, 105), shadow_pts)
    _wheels(surf, ox, W, H, m["wheels"], S)

    # الهيكل بطبقات (حافة غامقة -> لون أساسي -> لمعة)
    poly(out, dark)
    poly(scaled(out, 0.94, 0.975), shade(color, 0.82))
    poly(scaled(out, 0.86, 0.95), color)
    poly(scaled(out, 0.60, 0.88, -0.05, 0.0), shade(color, 1.14))
    poly([(0.22, 0.045), (0.78, 0.045), (0.69, 0.22), (0.31, 0.22)], shade(color, 1.22))
    poly([(0.19, 0.81), (0.81, 0.81), (0.88, 0.93), (0.12, 0.93)], shade(color, 0.78))
    # السقف
    poly([(i1, y1), (1 - i1, y1), (1 - i2, y2), (i2, y2)], shade(color, 1.06))
    seam = shade(color, 0.55)
    pygame.draw.line(surf, seam, P(0.10, y0), P(0.90, y0), S)
    pygame.draw.line(surf, seam, P(0.12, y3), P(0.88, y3), S)

    # خطوط السباق
    if "stripe" in feats:
        for x in (0.40, 0.54):
            poly([(x, 0.03), (x + 0.06, 0.03), (x + 0.06, 0.97), (x, 0.97)], stripe or WHITE)

    # الزجاج
    glass, refl = (26, 40, 60), (64, 94, 130)
    poly([(i0, y0), (1 - i0, y0), (1 - i1, y1), (i1, y1)], glass)
    poly([(i0 + 0.06, y0), (i0 + 0.20, y0), (i1 + 0.12, y1), (i1 + 0.02, y1)], refl)
    poly([(i0 + 0.24, y0 + 0.018), (1 - i0 - 0.10, y0 + 0.018),
          (1 - i1 - 0.035, y1 - 0.025), (i1 + 0.17, y1 - 0.025)], (38, 56, 74))
    pygame.draw.line(surf, (14, 21, 30), P(i1, y1), P(1 - i1, y1), 2 * S)
    if y3 > y2:
        poly([(i2, y2), (1 - i2, y2), (1 - i3, y3), (i3, y3)], glass)
        poly([(i2 + 0.03, y2), (i2 + 0.14, y2), (i3 + 0.10, y3), (i3 + 0.02, y3)], (50, 76, 108))
        pygame.draw.line(surf, (14, 21, 30), P(i2, y2), P(1 - i2, y2), 2 * S)

    for yy in (0.53, 0.74):
        pygame.draw.line(surf, shade(color, 0.62), P(0.10, yy), P(0.90, yy), S)
    for x in (0.16, 0.78):
        pygame.draw.line(surf, (28, 30, 34), P(x, 0.48), P(x, 0.66), S)
        pygame.draw.line(surf, shade(color, 1.45), P(x + 0.02, 0.57), P(x + 0.09, 0.57), S)

    # تفاصيل حسب الطراز
    if "vents" in feats:
        for xs in (0.26, 0.62):
            poly([(xs, y0 - 0.12), (xs + 0.12, y0 - 0.12), (xs + 0.10, y0 - 0.07), (xs + 0.02, y0 - 0.07)],
                 (22, 22, 26))
    if "scoop" in feats:
        poly([(0.36, y0 - 0.19), (0.64, y0 - 0.19), (0.60, y0 - 0.07), (0.40, y0 - 0.07)], (20, 20, 24))
        poly([(0.40, y0 - 0.17), (0.60, y0 - 0.17), (0.57, y0 - 0.10), (0.43, y0 - 0.10)], (50, 50, 58))
    if "rack" in feats:
        for x in (0.25, 0.75):
            pygame.draw.line(surf, (36, 36, 42), P(x, y1 + 0.01), P(x, y2 - 0.01), 2 * S)
        for yy in (y1 + 0.10, y2 - 0.10):
            pygame.draw.line(surf, (36, 36, 42), P(0.22, yy), P(0.78, yy), 2 * S)
    if "ribs" in feats:
        for k in range(1, 8):
            yy = y1 + k * (0.94 - y1) / 8
            pygame.draw.line(surf, shade(color, 0.7), P(0.14, yy), P(0.86, yy), S)
    if "spoiler" in feats:
        for x in (0.25, 0.75):
            pygame.draw.line(surf, (28, 28, 32), P(x, 0.88), P(x, 0.94), 2 * S)
        poly([(-0.03, 0.93), (1.03, 0.93), (1.03, 1.0), (-0.03, 1.0)], (28, 28, 32))
        poly([(0.10, 0.945), (0.90, 0.945), (0.90, 0.98), (0.10, 0.98)], shade(color, 0.9))
    if "wing" in feats:
        poly([(0.12, 0.0), (0.88, 0.0), (0.84, 0.03), (0.16, 0.03)], (24, 24, 28))
        for x in (0.25, 0.75):
            pygame.draw.line(surf, (28, 28, 32), P(x, 0.86), P(x, 0.92), 2 * S)
        poly([(-0.06, 0.90), (1.06, 0.90), (1.06, 0.99), (-0.06, 0.99)], (24, 24, 28))
        poly([(0.08, 0.915), (0.92, 0.915), (0.92, 0.96), (0.08, 0.96)], stripe or shade(color, 0.9))

    # المرايا
    for sx in (-0.07, 1.0):
        pygame.draw.rect(surf, dark, (ox + sx * W, (y1 - 0.045) * H, 0.07 * W, 0.035 * H), border_radius=2 * S)

    # الأضواء
    head = (255, 236, 160) if player else (255, 246, 205)
    if m["head"] == "round":
        for x in (0.09, 0.72):
            pygame.draw.ellipse(surf, head, (ox + x * W, 0.012 * H, 0.19 * W, 0.05 * H))
    elif m["head"] == "square":
        for x in (0.07, 0.73):
            pygame.draw.rect(surf, head, (ox + x * W, 0.010 * H, 0.20 * W, 0.035 * H), border_radius=S)
    else:
        poly([(0.10, 0.042), (0.36, 0.012), (0.36, 0.034), (0.10, 0.062)], head)
        poly([(0.90, 0.042), (0.64, 0.012), (0.64, 0.034), (0.90, 0.062)], head)
    tail = (235, 30, 42)
    if m["tail"] == "bar":
        pygame.draw.rect(surf, tail, (ox + 0.10 * W, 0.968 * H, 0.80 * W, 0.02 * H), border_radius=S)
        pygame.draw.rect(surf, (255, 120, 120), (ox + 0.30 * W, 0.972 * H, 0.40 * W, 0.008 * H))
    else:
        for x in (0.07, 0.73):
            pygame.draw.rect(surf, tail, (ox + x * W, 0.955 * H, 0.20 * W, 0.03 * H), border_radius=S)

    pygame.draw.line(surf, shade(color, 0.48), P(0.24, 0.078), P(0.76, 0.078), 2 * S)
    for gx in (0.44, 0.50, 0.56):
        pygame.draw.line(surf, (30, 32, 38), P(gx, 0.082), P(gx, 0.103), S)
    _traffic_details(surf, P, poly, ox, W, H, S, color, stripe, m, kind, feats)

    size = (max(1, int(round((w + 2 * pad) * scale))), max(1, int(round(h * scale))))
    return pygame.transform.smoothscale(surf, size)


def _variant(color, n):
    """رقم ثابت (0..n-1) بيتحدد من لون العربية: نفس اللون = نفس الشكل دايماً."""
    return (color[0] // 7 + color[1] // 5 + color[2] // 3) % n


def _traffic_details(surf, P, poly, ox, W, H, S, color, stripe, m, kind, feats):
    """تفاصيل إضافية لعربيات الزحمة: مساحات زجاج، سقف، إضاءة، لوحات، تاكسي."""
    y0, y1, y2, y3 = m["glass"]
    _, i1, i2, _ = m["gi"]
    seam, hi = shade(color, 0.55), shade(color, 1.32)
    thin = max(1, S // 2)
    ln = pygame.draw.line
    # خطوط الكبوت (طيّات) وحواف جانبية خفيفة
    for sx in (-1, 1):
        ln(surf, hi, P(0.5 + sx * 0.15, 0.115), P(0.5 + sx * 0.20, y0 - 0.03), thin)
        ln(surf, seam, P(0.5 + sx * 0.465, m["wheels"][0] + 0.10), P(0.5 + sx * 0.465, m["wheels"][1] - 0.10), S)
    # ماسحات الزجاج الأمامي + شريط حماية الشمس
    poly([(i1 + 0.03, y1 - 0.028), (1 - i1 - 0.03, y1 - 0.028), (1 - i1, y1), (i1, y1)], (18, 28, 42))
    for sx in (-1, 1):
        ln(surf, (12, 14, 18), P(0.5 + sx * 0.03, y0 + 0.030), P(0.5 + sx * 0.27, y0 + 0.014), thin)
    # زجاج خلفي: خطوط الديفروست
    if y3 > y2 + 0.05:
        for k in (1, 2, 3):
            yy = y2 + (y3 - y2) * k / 4
            ln(surf, (96, 124, 150), P(i2 + 0.06, yy), P(1 - i2 - 0.06, yy), thin)
    # السقف: فتحة سقف لبعض العربيات + هوائي الشارك فين
    roof = y2 - y1
    if roof > 0.2 and "taxi" not in feats and _variant(color, 3) == 0 and kind not in ("van", "suv"):
        a, b = y1 + roof * 0.18, y1 + roof * 0.62
        poly([(0.34, a), (0.66, a), (0.66, b), (0.34, b)], (16, 24, 36))
        poly([(0.37, a + 0.01), (0.46, a + 0.01), (0.44, b - 0.01), (0.37, b - 0.01)], (60, 90, 124))
        ln(surf, seam, P(0.5, a), P(0.5, b), thin)
    ay = y2 - 0.045 if roof > 0.12 else y1 + 0.02
    pygame.draw.circle(surf, (24, 24, 28), P(0.5, ay), int(0.026 * W))
    pygame.draw.circle(surf, (120, 124, 136), P(0.5 - 0.006, ay - 0.004), max(1, int(0.010 * W)))
    # كشافات ضباب
    if kind in ("sport", "super", "muscle", "suv", "taxi"):
        for sx in (-1, 1):
            c = P(0.5 + sx * 0.33, 0.098)
            pygame.draw.circle(surf, (20, 22, 26), c, int(0.036 * W))
            pygame.draw.circle(surf, (255, 242, 190), c, int(0.022 * W))
    # لوحة الأرقام في الخلف
    if "spoiler" not in feats and "wing" not in feats:
        x0, x1, ya, yb = 0.37, 0.63, 0.962, 0.994
        poly([(x0 - 0.012, ya - 0.006), (x1 + 0.012, ya - 0.006), (x1 + 0.012, yb + 0.004), (x0 - 0.012, yb + 0.004)], (20, 20, 24))
        poly([(x0, ya), (x1, ya), (x1, yb), (x0, yb)], (240, 240, 232))
        poly([(x0, ya), (x0 + 0.05, ya), (x0 + 0.05, yb), (x0, yb)], (40, 90, 200))
        for k in range(4):
            xx = x0 + 0.08 + k * 0.045
            ln(surf, (30, 30, 36), P(xx, ya + 0.007), P(xx, yb - 0.007), max(1, S // 3))
    # تاكسي: لمبة السقف + شريط الشطرنج
    if "taxi" in feats:
        a = y1 + roof * 0.30
        poly([(0.33, a - 0.006), (0.67, a - 0.006), (0.67, a + 0.062), (0.33, a + 0.062)], (24, 24, 28))
        poly([(0.345, a), (0.655, a), (0.655, a + 0.052), (0.345, a + 0.052)], (255, 240, 170))
        for k in range(4):
            xx = 0.385 + k * 0.065
            poly([(xx, a + 0.012), (xx + 0.04, a + 0.012), (xx + 0.04, a + 0.040), (xx, a + 0.040)], (28, 28, 34))
        for ya, nx in ((0.185, 12), (0.800, 12)):
            for k in range(nx):
                x0 = 0.10 + 0.80 * k / nx
                poly([(x0, ya), (x0 + 0.8 / nx, ya), (x0 + 0.8 / nx, ya + 0.03), (x0, ya + 0.03)],
                     (22, 22, 26) if k % 2 == 0 else (240, 240, 244))


def _pickup_load(surf, P, poly, S, color, var):
    """حمولة صندوق البيك أب (4 أشكال)."""
    ln = pygame.draw.line
    if var == 0:                                   # صناديق خشب
        for (a, b, c, d) in ((0.14, 0.55, 0.50, 0.74), (0.52, 0.55, 0.86, 0.70), (0.30, 0.76, 0.70, 0.92)):
            poly([(a, b), (c, b), (c, d), (a, d)], (150, 104, 56))
            poly([(a + 0.02, b + 0.02), (c - 0.02, b + 0.02), (c - 0.02, d - 0.02), (a + 0.02, d - 0.02)], (186, 136, 78))
            ln(surf, (110, 74, 38), P(a, (b + d) / 2), P(c, (b + d) / 2), S)
            ln(surf, (110, 74, 38), P((a + c) / 2, b), P((a + c) / 2, d), S)
    elif var == 1:                                 # برنيل / شوالات
        for (cx, cy) in ((0.30, 0.64), (0.70, 0.64), (0.30, 0.84), (0.70, 0.84)):
            pygame.draw.circle(surf, (30, 60, 130), P(cx, cy), int(0.17 * 44 * S / 2 * 1.35))
            pygame.draw.circle(surf, (50, 100, 190), P(cx, cy), int(0.17 * 44 * S / 2 * 1.05))
            pygame.draw.circle(surf, (28, 52, 110), P(cx, cy), int(0.17 * 44 * S / 2 * 0.55), max(1, S // 2))
    elif var == 2:                                 # حمولة مغطّاة بمشمّع وحبال
        poly([(0.12, 0.54), (0.88, 0.54), (0.90, 0.95), (0.10, 0.95)], (66, 84, 70))
        poly([(0.16, 0.57), (0.84, 0.57), (0.86, 0.92), (0.14, 0.92)], (88, 110, 92))
        for yy in (0.64, 0.74, 0.84):
            ln(surf, (200, 190, 150), P(0.10, yy), P(0.90, yy), S)
        ln(surf, (60, 76, 64), P(0.5, 0.56), P(0.5, 0.93), S)
    else:                                          # فاضي + عدة أدوات
        poly([(0.16, 0.56), (0.84, 0.56), (0.84, 0.66), (0.16, 0.66)], (160, 40, 40))
        poly([(0.18, 0.575), (0.82, 0.575), (0.82, 0.625), (0.18, 0.625)], (200, 70, 66))
        pygame.draw.rect(surf, (30, 30, 34), (P(0.44, 0.585)[0], P(0.44, 0.585)[1], 0.12 * 44 * S, 0.03 * 92 * S))


def build_pickup(color, scale):
    """بيك أب: كابينة + صندوق بحمولة متغيّرة."""
    w, h = MODELS["pickup"]["size"]
    S, pad = 4, CAR_PAD
    surf = pygame.Surface(((w + 2 * pad) * S, h * S), pygame.SRCALPHA)
    ox, W, H = pad * S, w * S, h * S
    P, poly, scaled = _helpers(surf, ox, W, H)
    ln = pygame.draw.line
    thin = max(1, S // 2)
    pygame.draw.polygon(surf, (8, 10, 16, 105), [(ox + 2 * S, 3 * S), (ox + W + 2 * S, 3 * S), (ox + W + 2 * S, H + 3 * S), (ox + 2 * S, H + 3 * S)])
    _wheels(surf, ox, W, H, (0.17, 0.80), S)
    dark = shade(color, 0.5)
    cab = [(0.06, 0.0), (0.94, 0.0), (1.0, 0.03), (1.0, 0.47), (0.0, 0.47), (0.0, 0.03)]
    poly(cab, dark)
    poly(scaled(cab, 0.94, 0.97, c=(0.5, 0.235)), shade(color, 0.82))
    poly(scaled(cab, 0.86, 0.94, c=(0.5, 0.235)), color)
    poly([(0.20, 0.04), (0.80, 0.04), (0.72, 0.20), (0.28, 0.20)], shade(color, 1.22))
    for sx in (-1, 1):
        ln(surf, shade(color, 1.35), P(0.5 + sx * 0.15, 0.06), P(0.5 + sx * 0.20, 0.20), thin)
    # الزجاج + الماسحات + السقف + الزجاج الخلفي
    poly([(0.12, 0.22), (0.88, 0.22), (0.80, 0.30), (0.20, 0.30)], (26, 40, 60))
    poly([(0.18, 0.22), (0.32, 0.22), (0.28, 0.30), (0.22, 0.30)], (64, 94, 130))
    for sx in (-1, 1):
        ln(surf, (12, 14, 18), P(0.5 + sx * 0.03, 0.245), P(0.5 + sx * 0.28, 0.232), thin)
    poly([(0.20, 0.30), (0.80, 0.30), (0.80, 0.40), (0.20, 0.40)], shade(color, 1.06))
    poly([(0.26, 0.32), (0.74, 0.32), (0.74, 0.38), (0.26, 0.38)], shade(color, 1.16))
    poly([(0.20, 0.40), (0.80, 0.40), (0.84, 0.46), (0.16, 0.46)], (26, 40, 60))
    ln(surf, (14, 21, 30), P(0.20, 0.30), P(0.80, 0.30), 2 * S)
    # المرايات
    for sx in (-0.07, 1.0):
        pygame.draw.rect(surf, dark, (ox + sx * W, 0.24 * H, 0.07 * W, 0.04 * H), border_radius=2 * S)
    # الشبكة والأضواء والبامبر
    pygame.draw.rect(surf, (28, 30, 36), (ox + 0.28 * W, 0.006 * H, 0.44 * W, 0.04 * H), border_radius=S)
    for k in range(1, 5):
        ln(surf, (96, 100, 112), P(0.28 + k * 0.088, 0.012), P(0.28 + k * 0.088, 0.04), thin)
    for x in (0.05, 0.75):
        pygame.draw.rect(surf, (255, 246, 205), (ox + x * W, 0.006 * H, 0.20 * W, 0.036 * H), border_radius=S)
    # الصندوق
    bed = [(0.0, 0.48), (1.0, 0.48), (1.0, 1.0), (0.0, 1.0)]
    poly(bed, dark)
    poly([(0.04, 0.50), (0.96, 0.50), (0.96, 0.985), (0.04, 0.985)], shade(color, 0.78))
    poly([(0.11, 0.54), (0.89, 0.54), (0.89, 0.965), (0.11, 0.965)], (44, 46, 52))
    for k in range(1, 9):
        ln(surf, (62, 64, 72), P(0.11, 0.54 + k * 0.047), P(0.89, 0.54 + k * 0.047), thin)
    _pickup_load(surf, P, poly, S, color, _variant(color, 4))
    # قفص خلف الكابينة + الباب الخلفي + الأضواء + اللوحة
    ln(surf, (150, 154, 166), P(0.10, 0.505), P(0.90, 0.505), 2 * S)
    for x in (0.12, 0.88):
        ln(surf, (150, 154, 166), P(x, 0.47), P(x, 0.54), 2 * S)
    ln(surf, shade(color, 0.6), P(0.0, 0.975), P(1.0, 0.975), S)
    for x in (0.02, 0.80):
        pygame.draw.rect(surf, (235, 30, 42), (ox + x * W, 0.968 * H, 0.18 * W, 0.026 * H), border_radius=S)
    poly([(0.38, 0.968), (0.62, 0.968), (0.62, 0.992), (0.38, 0.992)], (240, 240, 232))
    poly([(0.38, 0.968), (0.43, 0.968), (0.43, 0.992), (0.38, 0.992)], (40, 90, 200))
    size = (max(1, int(round((w + 2 * pad) * scale))), max(1, int(round(h * scale))))
    return pygame.transform.smoothscale(surf, size)


def build_bus(color, scale):
    """أتوبيس نقل عام: تكييفات على السقف، لافتة وجهة، صفوف شبابيك."""
    w, h = MODELS["bus"]["size"]
    S, pad = 4, CAR_PAD
    surf = pygame.Surface(((w + 2 * pad) * S, h * S), pygame.SRCALPHA)
    ox, W, H = pad * S, w * S, h * S
    P, poly, scaled = _helpers(surf, ox, W, H)
    ln = pygame.draw.line
    thin = max(1, S // 2)
    pygame.draw.polygon(surf, (8, 10, 16, 105), [(ox + 2 * S, 3 * S), (ox + W + 2 * S, 3 * S), (ox + W + 2 * S, H + 3 * S), (ox + 2 * S, H + 3 * S)])
    _wheels(surf, ox, W, H, (0.10, 0.80), S)
    body = [(0.04, 0.0), (0.96, 0.0), (1.0, 0.02), (1.0, 1.0), (0.0, 1.0), (0.0, 0.02)]
    poly(body, (96, 100, 112))
    poly(scaled(body, 0.95, 0.985, c=(0.5, 0.5)), (232, 235, 243))
    poly(scaled(body, 0.80, 0.97, c=(0.5, 0.5)), (246, 248, 252))
    # شرايط اللون على الجنبين + صفوف الشبابيك
    for x0, x1 in ((0.0, 0.13), (0.87, 1.0)):
        poly([(x0, 0.07), (x1, 0.07), (x1, 0.97), (x0, 0.97)], color)
    for x0, x1 in ((0.025, 0.08), (0.92, 0.975)):
        k = 0
        yy = 0.12
        while yy < 0.90:
            poly([(x0, yy), (x1, yy), (x1, yy + 0.05), (x0, yy + 0.05)], (26, 40, 60))
            ln(surf, (96, 124, 150), P(x0, yy + 0.008), P(x1, yy + 0.008), thin)
            yy += 0.072
            k += 1
    # الزجاج الأمامي + لافتة الوجهة
    poly([(0.08, 0.030), (0.92, 0.030), (0.88, 0.105), (0.12, 0.105)], (26, 40, 60))
    poly([(0.14, 0.030), (0.30, 0.030), (0.26, 0.105), (0.18, 0.105)], (64, 94, 130))
    poly([(0.10, 0.006), (0.90, 0.006), (0.90, 0.028), (0.10, 0.028)], (16, 16, 20))
    for k in range(10):
        xx = 0.14 + k * 0.072
        poly([(xx, 0.012), (xx + 0.04, 0.012), (xx + 0.04, 0.022), (xx, 0.022)], (255, 160, 30))
    for sx in (-1, 1):
        ln(surf, (12, 14, 18), P(0.5 + sx * 0.03, 0.090), P(0.5 + sx * 0.36, 0.044), thin)
    # السقف: ألواح + تكييفات + فتحات
    for k in range(1, 12):
        ln(surf, (206, 210, 222), P(0.20, 0.12 + k * 0.072), P(0.80, 0.12 + k * 0.072), thin)
    for a, b in ((0.20, 0.36), (0.44, 0.60), (0.68, 0.84)):
        poly([(0.24, a), (0.76, a), (0.76, b), (0.24, b)], (150, 156, 170))
        poly([(0.26, a + 0.012), (0.74, a + 0.012), (0.74, b - 0.012), (0.26, b - 0.012)], (200, 206, 218))
        pygame.draw.circle(surf, (40, 42, 50), P(0.5, (a + b) / 2), int(0.15 * W))
        pygame.draw.circle(surf, (96, 100, 112), P(0.5, (a + b) / 2), int(0.10 * W))
        for ang in range(0, 180, 45):
            r = 0.10 * W
            dx, dy = math.cos(math.radians(ang)) * r, math.sin(math.radians(ang)) * r
            c = P(0.5, (a + b) / 2)
            ln(surf, (30, 32, 38), (c[0] - dx, c[1] - dy), (c[0] + dx, c[1] + dy), thin)
    # المؤخرة: غطا المحرك + أضواء + لوحة
    poly([(0.12, 0.90), (0.88, 0.90), (0.88, 0.975), (0.12, 0.975)], (60, 64, 74))
    for k in range(6):
        ln(surf, (30, 32, 38), P(0.16, 0.915 + k * 0.011), P(0.84, 0.915 + k * 0.011), thin)
    for x in (0.02, 0.84):
        pygame.draw.rect(surf, (235, 30, 42), (ox + x * W, 0.978 * H, 0.14 * W, 0.018 * H), border_radius=S)
    poly([(0.40, 0.980), (0.60, 0.980), (0.60, 0.996), (0.40, 0.996)], (240, 240, 232))
    # الأضواء الأمامية
    for x in (0.03, 0.77):
        pygame.draw.rect(surf, (255, 246, 205), (ox + x * W, 0.002 * H, 0.20 * W, 0.016 * H), border_radius=S)
    for sx in (-0.07, 1.0):
        pygame.draw.rect(surf, (30, 30, 36), (ox + sx * W, 0.06 * H, 0.07 * W, 0.03 * H), border_radius=2 * S)
    size = (max(1, int(round((w + 2 * pad) * scale))), max(1, int(round(h * scale))))
    return pygame.transform.smoothscale(surf, size)


def build_bike(color, stripe, scale):
    """موتوسيكل من فوق: عجلات بحزوز، موتور وشكمان، عدادات، سواق بجاكيت وخوذة، وبعضهم توصيل بصندوق."""
    w, h = 16, 46          # أبعاد الرسم الأصلية (بتتكبّر في الآخر لحجم الموتوسيكل الحقيقي)
    S, pad = 6, CAR_PAD
    SW, SH = (w + 2 * pad) * S, h * S
    surf = pygame.Surface((SW, SH), pygame.SRCALPHA)
    cx = SW // 2
    dark = shade(color, 0.5)
    helmet = stripe or (240, 240, 245)
    jacket = shade(color, 0.42) if sum(color) > 330 else (34, 36, 46)
    delivery = _variant(color, 4) == 0
    chrome, metal = (186, 192, 206), (60, 62, 72)
    ln, ell, circ = pygame.draw.line, pygame.draw.ellipse, pygame.draw.circle

    def rr(x0, y0, x1, y1, col, r=2):
        pygame.draw.rect(surf, col, (cx + x0 * S, y0 * S, (x1 - x0) * S, (y1 - y0) * S), border_radius=int(r * S))

    # ظل تحت الموتوسيكل
    ell(surf, (8, 10, 16, 105), (cx - 5 * S + 2 * S, 3 * S, 10 * S, (h - 5) * S))
    # العجلات: كاوتش بحزوز + جنط معدن (الخلفية أعرض)
    for y0, y1, hw in ((2.0, 13.0, 2.4), (33.0, 45.0, 2.9)):
        rr(-hw, y0, hw, y1, (14, 14, 16), 2)
        t = y0 + 1.2
        while t < y1 - 0.8:
            ln(surf, (40, 40, 46), (cx - hw * S + S, t * S), (cx + hw * S - S, t * S), max(1, S // 3))
            t += 1.3
        rr(-0.55, y0 + 1.5, 0.55, y1 - 1.5, (110, 114, 126), 0.5)
        ln(surf, (170, 176, 190), (cx, (y0 + 2) * S), (cx, (y1 - 2) * S), max(1, S // 3))
    # الشوكة الأمامية + الرفرف (بخط ملوّن) + دسك الفرامل
    rr(-1.4, 7.0, -0.7, 18.0, chrome, 0.5)
    rr(0.7, 7.0, 1.4, 18.0, chrome, 0.5)
    rr(-2.8, 4.5, 2.8, 8.5, shade(color, 0.85), 1.5)
    rr(-0.4, 4.9, 0.4, 8.1, stripe or (240, 240, 245), 0.3)
    circ(surf, (200, 40, 44), (cx + int(2.0 * S), int(10.5 * S)), int(0.8 * S))
    # ذراع التعليق الخلفي + السلسلة + المساعد
    for sx in (-1, 1):
        rr(sx * 2.7 - 0.35, 33.5, sx * 2.7 + 0.35, 41.5, metal, 0.3)
        rr(sx * 1.6 - 0.45, 29.0, sx * 1.6 + 0.45, 36.0, (200, 40, 44), 0.3)
    ln(surf, (90, 92, 102), (cx, 36 * S), (cx, 41 * S), max(1, S // 2))
    # الموتور + ماسورة العادم الكروم (يمين)
    rr(-3.4, 24.5, 3.4, 33.0, (36, 38, 46), 1.5)
    for k in range(5):
        ln(surf, (74, 78, 90), (cx - 3.0 * S, (25.5 + k * 1.5) * S), (cx + 3.0 * S, (25.5 + k * 1.5) * S), max(1, S // 3))
    rr(3.3, 27.0, 4.5, 41.5, (150, 154, 166), 0.6)
    rr(3.5, 27.4, 3.9, 41.0, (230, 234, 244), 0.2)
    rr(3.3, 40.5, 4.5, 42.0, (24, 24, 28), 0.5)
    # الجسم والتانك (خط + غطا بنزين + ركب السواق)
    ell(surf, dark, (cx - 4.6 * S, 15.5 * S, 9.2 * S, 18 * S))
    ell(surf, color, (cx - 4.0 * S, 16.0 * S, 8.0 * S, 16.5 * S))
    ell(surf, shade(color, 1.28), (cx - 2.4 * S, 17.0 * S, 3.4 * S, 8.0 * S))
    rr(-0.45, 16.6, 0.45, 25.5, stripe or (240, 240, 245), 0.2)
    circ(surf, (30, 32, 38), (cx, int(18.6 * S)), int(1.1 * S))
    circ(surf, chrome, (cx, int(18.6 * S)), int(0.7 * S))
    for sx in (-1, 1):
        ell(surf, shade(jacket, 0.9), (cx + sx * 3.1 * S - 1.1 * S, 21.6 * S, 2.2 * S, 5.6 * S))
    # الكرسي الخلفي والذيل
    if delivery:                                   # صندوق توصيل على الشنطة الخلفية
        bc = ((222, 70, 40), (245, 196, 35), (40, 150, 200), (60, 170, 90))[(color[0] + color[1] + color[2]) % 4]
        rr(-4.9, 29.8, 4.9, 42.4, (24, 24, 28), 1.4)
        rr(-4.5, 30.2, 4.5, 42.0, bc, 1.2)
        rr(-4.5, 30.2, 4.5, 32.6, shade(bc, 1.2), 1.0)
        ln(surf, shade(bc, 0.6), (cx - 4.4 * S, 36.2 * S), (cx + 4.4 * S, 36.2 * S), max(1, S // 2))
        circ(surf, (250, 250, 250), (cx, int(38.9 * S)), int(1.7 * S))
        circ(surf, shade(bc, 0.7), (cx, int(38.9 * S)), int(1.1 * S))
    else:
        rr(-3.0, 31.0, 3.0, 40.0, shade(color, 0.7), 2.5)
        rr(-1.8, 40.0, 1.8, 43.0, shade(color, 0.55), 1.2)
        rr(-1.5, 41.2, 1.5, 42.8, (240, 240, 232), 0.3)
    # الدريكسيون: مقابض + ريّزر + عدّادات + مرايات بذراع
    ln(surf, (30, 32, 38), (cx - 8.5 * S, 15.4 * S), (cx + 8.5 * S, 15.4 * S), int(1.6 * S))
    for sx in (-1, 1):
        ln(surf, (18, 18, 22), (cx + sx * 6.4 * S, 15.4 * S), (cx + sx * 8.8 * S, 15.4 * S), int(2.0 * S))
        ln(surf, chrome, (cx + sx * 7.0 * S, 14.6 * S), (cx + sx * 7.0 * S, 12.8 * S), max(1, S // 2))
        ln(surf, (200, 200, 212), (cx + sx * 4.4 * S, 14.4 * S), (cx + sx * 8.0 * S, 14.0 * S), max(1, S // 3))
        ell(surf, (24, 24, 30), (cx + sx * 7.0 * S - 1.7 * S, 11.9 * S, 3.4 * S, 2.6 * S))
        ell(surf, (150, 190, 226), (cx + sx * 7.0 * S - 1.2 * S, 12.2 * S, 2.4 * S, 1.8 * S))
    rr(-1.7, 12.6, 1.7, 14.9, (18, 18, 22), 0.8)
    circ(surf, (90, 220, 255), (cx - int(0.6 * S), int(13.7 * S)), int(0.45 * S))
    circ(surf, (255, 170, 40), (cx + int(0.7 * S), int(13.7 * S)), int(0.35 * S))
    # السواق: دراعات + قفازات + ضهر + حقيبة + خوذة بفيزور
    for sx in (-1, 1):
        ln(surf, jacket, (cx + sx * 3.6 * S, 21 * S), (cx + sx * 7.8 * S, 15.6 * S), int(2.6 * S))
        ln(surf, shade(jacket, 1.4), (cx + sx * 3.8 * S, 20.6 * S), (cx + sx * 7.4 * S, 15.4 * S), max(1, S // 2))
        circ(surf, (20, 20, 24), (cx + int(sx * 8.2 * S), int(15.4 * S)), int(1.4 * S))
        circ(surf, (60, 60, 68), (cx + int(sx * 8.2 * S) - sx, int(15.0 * S)), max(1, int(0.6 * S)))
    ell(surf, jacket, (cx - 5.4 * S, 19.0 * S, 10.8 * S, 9.5 * S))
    ell(surf, shade(jacket, 1.35), (cx - 3.6 * S, 20.0 * S, 4.2 * S, 5.0 * S))
    ln(surf, shade(jacket, 0.6), (cx - 4.6 * S, 24.0 * S), (cx + 4.6 * S, 24.0 * S), max(1, S // 2))
    rr(-1.8, 23.6, 1.8, 26.4, shade(jacket, 0.75), 1.0)
    circ(surf, shade(helmet, 0.7), (cx, int(23.2 * S)), int(3.9 * S))
    circ(surf, helmet, (cx - int(0.3 * S), int(22.7 * S)), int(3.4 * S))
    pygame.draw.polygon(surf, (22, 30, 44), [(cx - 2.6 * S, 20.2 * S), (cx + 2.2 * S, 20.2 * S), (cx + 1.7 * S, 21.9 * S), (cx - 2.1 * S, 21.9 * S)])
    circ(surf, (255, 255, 255), (cx - int(1.2 * S), int(21.5 * S)), max(1, int(0.9 * S)))
    ln(surf, color, (cx, 22.6 * S), (cx, 26.2 * S), int(0.9 * S))
    for k in (-1, 1):
        ln(surf, shade(helmet, 0.75), (cx + k * 1.2 * S, 24.2 * S), (cx + k * 1.2 * S, 25.8 * S), max(1, S // 3))
    # الأضواء: كشاف أمامي بحلقة + نور فرامل
    ell(surf, (50, 52, 60), (cx - 2.1 * S, 0.2 * S, 4.2 * S, 3.0 * S))
    ell(surf, (255, 246, 205), (cx - 1.8 * S, 0.4 * S, 3.6 * S, 2.6 * S))
    ell(surf, (255, 255, 255), (cx - 0.8 * S, 0.7 * S, 1.6 * S, 1.1 * S))
    pygame.draw.rect(surf, (235, 30, 42), (cx - 1.7 * S, 43.6 * S, 3.4 * S, 1.3 * S), border_radius=S // 2)
    k = MODELS["bike"]["size"][1] / h
    size = (max(1, int(round((w + 2 * pad) * k * scale))), max(1, int(round(h * k * scale))))
    return pygame.transform.smoothscale(surf, size)


def build_truck(color, scale):
    """تريلا بـ 3 أنواع: صندوق مغلق / كونتينر / تانكر بنزين."""
    w, h = MODELS["truck"]["size"]
    S, pad = 4, CAR_PAD
    surf = pygame.Surface(((w + 2 * pad) * S, h * S), pygame.SRCALPHA)
    ox, W, H = pad * S, w * S, h * S
    P, poly, scaled = _helpers(surf, ox, W, H)
    ln = pygame.draw.line
    thin = max(1, S // 2)
    var = _variant(color, 3)
    pygame.draw.polygon(surf, (8, 10, 16, 105),
                        [(ox + 2 * S, 0.27 * H + 3 * S), (ox + W + 2 * S, 0.27 * H + 3 * S),
                         (ox + W + 2 * S, H + 3 * S), (ox + 2 * S, H + 3 * S)])
    _wheels(surf, ox, W, H, (0.10, 0.70, 0.82, 0.93), S)

    trailer = [(0.0, 0.27), (1.0, 0.27), (1.0, 1.0), (0.0, 1.0)]
    if var == 0:                                    # صندوق مغلق (زي الأول + شعار)
        poly(trailer, (112, 116, 128))
        poly(scaled(trailer, 0.94, 0.97, c=(0.5, 0.635)), (212, 216, 226))
        poly([(0.91, 0.30), (0.98, 0.27), (0.98, 0.98), (0.91, 0.97)], (132, 136, 148))
        poly([(0.10, 0.30), (0.30, 0.30), (0.30, 0.97), (0.10, 0.97)], (232, 235, 243))
        for k in range(9):
            yy = 0.31 + k * 0.075
            ln(surf, (170, 174, 188), P(0.06, yy), P(0.94, yy), S)
        poly([(0.0, 0.60), (1.0, 0.60), (1.0, 0.66), (0.0, 0.66)], color)
        pygame.draw.circle(surf, (250, 250, 252), P(0.5, 0.45), int(0.20 * W))
        pygame.draw.circle(surf, color, P(0.5, 0.45), int(0.16 * W))
        poly([(0.42, 0.50), (0.50, 0.38), (0.58, 0.50), (0.54, 0.50), (0.50, 0.43), (0.46, 0.50)], (250, 250, 252))
    elif var == 1:                                  # كونتينر مضلّع بلون مختلف
        cc = ((190, 60, 50), (48, 104, 176), (60, 142, 92), (206, 152, 40))[(color[0] + color[2]) % 4]
        poly(trailer, shade(cc, 0.5))
        poly(scaled(trailer, 0.95, 0.975, c=(0.5, 0.635)), cc)
        for k in range(14):
            xx = 0.06 + k * 0.066
            ln(surf, shade(cc, 0.72), P(xx, 0.29), P(xx, 0.975), S)
            ln(surf, shade(cc, 1.18), P(xx + 0.026, 0.29), P(xx + 0.026, 0.975), max(1, S // 3))
        poly([(0.0, 0.27), (1.0, 0.27), (1.0, 0.30), (0.0, 0.30)], shade(cc, 0.45))
        for yy in (0.40, 0.62, 0.84):
            poly([(0.0, yy), (1.0, yy), (1.0, yy + 0.02), (0.0, yy + 0.02)], shade(cc, 0.55))
        poly([(0.32, 0.47), (0.68, 0.47), (0.68, 0.55), (0.32, 0.55)], (240, 240, 244))
        poly([(0.35, 0.49), (0.65, 0.49), (0.65, 0.53), (0.35, 0.53)], shade(cc, 0.6))
    else:                                           # تانكر معدن بحلقات وفتحات
        poly(trailer, (70, 74, 84))
        pygame.draw.rect(surf, (120, 126, 140), (ox + 0.02 * W, 0.28 * H, 0.96 * W, 0.71 * H), border_radius=int(0.30 * W))
        pygame.draw.rect(surf, (186, 192, 206), (ox + 0.07 * W, 0.29 * H, 0.86 * W, 0.69 * H), border_radius=int(0.26 * W))
        pygame.draw.rect(surf, (226, 230, 240), (ox + 0.12 * W, 0.30 * H, 0.30 * W, 0.67 * H), border_radius=int(0.14 * W))
        for k in range(1, 7):
            ln(surf, (110, 116, 130), P(0.08, 0.28 + k * 0.10), P(0.92, 0.28 + k * 0.10), S)
        for yy in (0.40, 0.62, 0.84):
            pygame.draw.circle(surf, (70, 74, 84), P(0.5, yy), int(0.12 * W))
            pygame.draw.circle(surf, (150, 156, 170), P(0.5, yy), int(0.085 * W))
            pygame.draw.circle(surf, (230, 60, 50), P(0.5, yy), int(0.035 * W))
        poly([(0.02, 0.50), (0.98, 0.50), (0.98, 0.56), (0.02, 0.56)], (230, 60, 50))
        ln(surf, (250, 250, 252), P(0.04, 0.53), P(0.96, 0.53), thin)
    ln(surf, (90, 94, 106), P(0.04, 0.985), P(0.96, 0.985), S)
    poly([(0.10, 0.245), (0.90, 0.245), (0.90, 0.285), (0.10, 0.285)], (35, 35, 40))
    for xx, col in ((0.38, (220, 50, 50)), (0.48, (240, 200, 40)), (0.58, (50, 120, 220))):   # خراطيم الهوا
        ln(surf, col, P(xx, 0.248), P(xx + 0.02, 0.283), thin)

    cab = [(0.08, 0.0), (0.92, 0.0), (0.98, 0.04), (0.98, 0.25), (0.02, 0.25), (0.02, 0.04)]
    c = (0.5, 0.125)
    poly(cab, shade(color, 0.5))
    poly(scaled(cab, 0.92, 0.94, c=c), color)
    poly(scaled(cab, 0.55, 0.80, -0.06, 0.0, c=c), shade(color, 1.15))
    poly([(0.13, 0.035), (0.87, 0.035), (0.80, 0.105), (0.20, 0.105)], (26, 40, 60))
    poly([(0.20, 0.035), (0.34, 0.035), (0.30, 0.105), (0.24, 0.105)], (64, 94, 130))
    for sx in (-1, 1):                              # ماسحات
        ln(surf, (12, 14, 18), P(0.5 + sx * 0.04, 0.095), P(0.5 + sx * 0.30, 0.056), thin)
    poly([(0.12, 0.105), (0.88, 0.105), (0.88, 0.122), (0.12, 0.122)], (22, 24, 30))     # بيزور (ضل الشمس)
    for k in range(5):                              # لمبات السقف البرتقاني
        pygame.draw.circle(surf, (255, 176, 36), P(0.30 + k * 0.10, 0.113), int(0.018 * W))
    poly([(0.14, 0.13), (0.86, 0.13), (0.86, 0.23), (0.14, 0.23)], shade(color, 1.1))
    poly([(0.35, 0.15), (0.65, 0.15), (0.65, 0.20), (0.35, 0.20)], shade(color, 0.7))
    for k in range(4):
        ln(surf, shade(color, 0.55), P(0.38, 0.162 + k * 0.011), P(0.62, 0.162 + k * 0.011), thin)
    for sx in (0.045, 0.955):                       # مواسير العادم الكروم
        pygame.draw.circle(surf, (24, 24, 28), P(sx, 0.215), int(0.040 * W))
        pygame.draw.circle(surf, (190, 196, 210), P(sx, 0.215), int(0.032 * W))
        pygame.draw.circle(surf, (30, 30, 34), P(sx, 0.215), int(0.018 * W))
    for sx in (-0.07, 1.0):
        pygame.draw.rect(surf, (30, 30, 36), (ox + sx * W, 0.05 * H, 0.07 * W, 0.045 * H), border_radius=2 * S)
    for x in (0.06, 0.74):
        pygame.draw.rect(surf, (255, 246, 205), (ox + x * W, 0.004 * H, 0.20 * W, 0.022 * H), border_radius=S)
    poly([(0.30, 0.004), (0.70, 0.004), (0.70, 0.024), (0.30, 0.024)], (28, 30, 36))     # جريل
    for k in range(1, 6):
        ln(surf, (110, 114, 126), P(0.30 + k * 0.0667, 0.006), P(0.30 + k * 0.0667, 0.022), thin)
    # مؤخرة: شريط عاكس + لوحة + أضواء
    for k in range(12):
        x0 = 0.06 + k * 0.074
        poly([(x0, 0.950), (x0 + 0.074, 0.950), (x0 + 0.074, 0.968), (x0, 0.968)], (225, 40, 44) if k % 2 == 0 else (244, 244, 246))
    for x in (0.02, 0.84):
        pygame.draw.rect(surf, (235, 30, 42), (ox + x * W, 0.975 * H, 0.14 * W, 0.02 * H), border_radius=S)
    poly([(0.38, 0.972), (0.62, 0.972), (0.62, 0.994), (0.38, 0.994)], (240, 240, 232))
    poly([(0.38, 0.972), (0.43, 0.972), (0.43, 0.994), (0.38, 0.994)], (40, 90, 200))

    size = (max(1, int(round((w + 2 * pad) * scale))), max(1, int(round(h * scale))))
    return pygame.transform.smoothscale(surf, size)


# ============================================================ إنارة الشارع (سبرايتات مترسّمة مرة واحدة)
_LAMP_POLES, _LAMP_POOLS = {}, {}
LAMP_GAP = 260                       # المسافة بين كل عمودين (بالبكسل)
LAMP_REACH = 34                      # طول دراع العمود فوق الطريق


def lamp_pole(side):
    """عمود إنارة كامل (ظل + قاعدة + دراع + راس اللمبة) بيتحسب مرة واحدة ويتخزّن."""
    spr = _LAMP_POLES.get(side)
    if spr is None:
        w, h, m = LAMP_REACH + 28, 24, 14
        spr = pygame.Surface((w, h), pygame.SRCALPHA)
        cy = h // 2
        bx = m if side == -1 else w - m          # القاعدة
        hx = bx + (LAMP_REACH if side == -1 else -LAMP_REACH)
        pygame.draw.circle(spr, (22, 23, 28), (bx + 2, cy + 3), 8)
        pygame.draw.circle(spr, (52, 54, 64), (bx, cy), 7)
        pygame.draw.circle(spr, (96, 100, 114), (bx, cy), 7, 1)
        pygame.draw.circle(spr, (30, 31, 38), (bx, cy), 3)
        pygame.draw.line(spr, (24, 25, 30), (bx + 1, cy + 2), (hx + 1, cy + 2), 5)
        pygame.draw.line(spr, (66, 69, 80), (bx, cy), (hx, cy), 4)
        pygame.draw.line(spr, (122, 128, 146), (bx, cy - 1), (hx, cy - 1), 1)
        pygame.draw.ellipse(spr, (60, 62, 74), (hx - 10, cy - 6, 20, 12))
        pygame.draw.ellipse(spr, (255, 240, 195), (hx - 7, cy - 3, 14, 7))
        pygame.draw.ellipse(spr, (255, 255, 240), (hx - 4, cy - 2, 8, 4))
        _LAMP_POLES[side] = spr
    return spr


def lamp_pool(level, ghost=False):
    """بقعة نور بيضاوية على الأسفلت. level من 0 لـ 12 (مقسّمة عشان الكاش يفضل صغير)."""
    key = (level, ghost)
    spr = _LAMP_POOLS.get(key)
    if spr is None:
        f = level / 12.0
        base = glow(48, (int(255 * f), int(236 * f), int(170 * f)))
        w, h = (170, 150) if ghost else (235, 200)
        spr = pygame.transform.smoothscale(base, (w, h))
        _LAMP_POOLS[key] = spr
    return spr


# ============================================================ بيئة الطريق
def build_road_tile():
    h = 256
    t = pygame.Surface((ROAD_W, h))
    t.fill(ASPHALT)
    rnd = random.Random(7)
    # تدرّج خفيف: الأسفلت أفتح في النص وأغمق عند الأطراف (إحساس بتحدّب الطريق)
    shade_layer = pygame.Surface((ROAD_W, h), pygame.SRCALPHA)
    for x in range(ROAD_W):
        d = abs(x - ROAD_W / 2) / (ROAD_W / 2)
        pygame.draw.line(shade_layer, (0, 0, 0, int(40 * d ** 2)), (x, 0), (x, h))
    for lane in range(LANES):
        for frac in (0.30, 0.70):
            cx = lane * LANE_W + int(LANE_W * frac)
            pygame.draw.rect(t, (45, 45, 50), (cx - 7, 0, 14, h))
            pygame.draw.rect(t, (41, 41, 46), (cx - 3, 0, 6, h))
    for _ in range(2600):
        x, y, v = rnd.randrange(ROAD_W), rnd.randrange(h), rnd.randint(-16, 24)
        c = clamp(56 + v, 0, 255)
        pygame.draw.rect(t, (c, c, clamp(c + 4, 0, 255)), (x, y, rnd.choice((1, 2)), rnd.choice((1, 2))))
    # بقع أسفلت أغمق/أفتح كبيرة (ترقيع الطريق)
    patch = pygame.Surface((ROAD_W, h), pygame.SRCALPHA)
    for _ in range(9):
        w, hh = rnd.randint(30, 90), rnd.randint(14, 40)
        x, y = rnd.randrange(0, ROAD_W - w), rnd.randrange(0, h - hh)
        v = 0 if rnd.random() < 0.6 else 255
        pygame.draw.rect(patch, (v, v, v, rnd.randint(6, 13)), (x, y, w, hh), border_radius=6)
    for _ in range(3):                           # بقع زيت قديمة
        ox, oy = rnd.randrange(10, ROAD_W - 40), rnd.randrange(10, h - 30)
        pygame.draw.ellipse(patch, (0, 0, 0, 34), (ox, oy, rnd.randint(18, 34), rnd.randint(10, 18)))
    t.blit(patch, (0, 0))
    for _ in range(2):                           # غطا بلاعة
        mx, my = rnd.randrange(16, ROAD_W - 16), rnd.randrange(16, h - 16)
        pygame.draw.circle(t, (28, 28, 32), (mx + 1, my + 1), 9)
        pygame.draw.circle(t, (66, 66, 72), (mx, my), 9)
        pygame.draw.circle(t, (46, 46, 52), (mx, my), 7)
        for off in (-4, 0, 4):
            pygame.draw.line(t, (74, 74, 80), (mx - 6, my + off), (mx + 6, my + off), 1)
        pygame.draw.circle(t, (92, 92, 98), (mx, my), 9, 1)
    for _ in range(8):
        x, y = rnd.randrange(8, ROAD_W - 8), rnd.randrange(20, h - 40)
        pts = [(x, y)]
        for _k in range(3):
            pts.append((pts[-1][0] + rnd.randint(-6, 6), pts[-1][1] + rnd.randint(6, 12)))
        pygame.draw.lines(t, (30, 30, 34), False, pts, 1)
        pygame.draw.lines(t, (68, 68, 74), False, [(px + 1, py) for px, py in pts], 1)
    t.blit(shade_layer, (0, 0))
    # خطوط الحارات: ظل + خط أبيض بحافة مضيئة
    for i in range(1, LANES):
        x = i * LANE_W - 2
        for y in range(0, h, 64):
            pygame.draw.rect(t, (28, 28, 32), (x - 1, y + 6, 6, 36))
            pygame.draw.rect(t, (236, 236, 228), (x, y + 6, 4, 34), border_radius=1)
            pygame.draw.rect(t, (255, 255, 250), (x + 1, y + 6, 1, 34))
            pygame.draw.rect(t, (180, 180, 172), (x + 3, y + 6, 1, 34))
    # خط الحافة: أبيض مزدوج مع ظل داخلي
    for ex in (3, ROAD_W - 7):
        pygame.draw.rect(t, (24, 24, 28), (ex - 2 if ex < 10 else ex - 1, 0, 8, h))
        pygame.draw.rect(t, (238, 238, 232), (ex, 0, 4, h))
        pygame.draw.rect(t, (255, 255, 252), (ex + 1, 0, 1, h))
    # تحديد الحافة الخارجية بتدرّج غامق صغير
    for i in range(6):
        al = 90 - i * 15
        edge = pygame.Surface((1, h), pygame.SRCALPHA)
        edge.fill((0, 0, 0, al))
        t.blit(edge, (i, 0))
        t.blit(edge, (ROAD_W - 1 - i, 0))
    return t


def build_curb_tile():
    t = pygame.Surface((12, 256))
    for y in range(0, 256, 64):
        pygame.draw.rect(t, (238, 238, 238), (0, y, 12, 32))
        pygame.draw.rect(t, (208, 42, 42), (0, y + 32, 12, 32))
    # إضاءة من فوق ويسار وظل تحت ويمين = شكل بارز
    hi, lo = pygame.Surface((12, 256), pygame.SRCALPHA), pygame.Surface((12, 256), pygame.SRCALPHA)
    pygame.draw.rect(hi, (255, 255, 255, 70), (0, 0, 4, 256))
    pygame.draw.rect(lo, (0, 0, 0, 80), (8, 0, 4, 256))
    for y in range(0, 256, 32):
        pygame.draw.rect(lo, (0, 0, 0, 60), (0, y + 29, 12, 3))
    t.blit(hi, (0, 0))
    t.blit(lo, (0, 0))
    pygame.draw.rect(t, (0, 0, 0), (0, 0, 1, 256))
    pygame.draw.rect(t, (0, 0, 0), (11, 0, 1, 256))
    return t


def build_edge_shadow():
    """ظل ناعم متدرّج على الأرض جنب الرصيف (عمق أكتر للشارع)."""
    g = pygame.Surface((24, HEIGHT), pygame.SRCALPHA)
    for i in range(24):
        pygame.draw.line(g, (0, 0, 0, int(46 * (1 - i / 24) ** 2)), (i, 0), (i, HEIGHT))
    return g


_DARK_CACHE = {}


def dark_of(spr, cached=True):
    if cached:
        d = _DARK_CACHE.get(id(spr))
        if d is not None and d[0] is spr:
            return d[1]
    dk = spr.copy()
    dk.fill((100, 104, 122, 255), special_flags=pygame.BLEND_RGBA_MULT)
    if cached:
        _DARK_CACHE[id(spr)] = (spr, dk)
    return dk


def blit_3d(surf, spr, x, y, lift=1.0, cached=True, sway=0.0):
    """شكل مجسّم: طبقات غامقة ورا الجسم بتتزحزح بعيد عن مركز الشاشة (زي كاميرا من فوق بمنظور)."""
    ox = (x + spr.get_width() / 2 - WIDTH / 2) / (WIDTH / 2) * 4.0 * lift
    oy = 2.2 * lift + (y + spr.get_height() / 2 - HEIGHT / 2) / (HEIGHT / 2) * 2.0 * lift
    dk = dark_of(spr, cached)
    for f in (1.0, 0.66, 0.33):
        surf.blit(dk, (int(x - ox * f + sway * (1.0 - f)), int(y - oy * f)))
    surf.blit(spr, (int(x + sway), int(y)))


_CLOUD_CACHE = {}


def cloud_blob(r):
    """بقعة ضل ناعمة (تدرّج دايري) لظل السحاب."""
    spr = _CLOUD_CACHE.get(r)
    if spr is None:
        spr = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        for i in range(28, 0, -1):
            f = i / 28
            pygame.draw.circle(spr, (6, 14, 10, int(58 * (1 - f) ** 1.1)), (r, r), max(1, int(r * f)))
        _CLOUD_CACHE[r] = spr
    return spr


_SKID_CACHE = {}


def skid_sprite(h):
    spr = _SKID_CACHE.get(h)
    if spr is None:
        spr = pygame.Surface((5, h), pygame.SRCALPHA)
        pygame.draw.rect(spr, (6, 6, 8, 70), (0, 0, 5, h), border_radius=2)
        pygame.draw.rect(spr, (4, 4, 6, 95), (1, 0, 3, h))
        _SKID_CACHE[h] = spr
    return spr


def build_haze():
    """ضباب خفيف في آخر الطريق (فوق) يدّي إحساس بالعمق."""
    hz = pygame.Surface((WIDTH, 190), pygame.SRCALPHA)
    for y in range(190):
        pygame.draw.line(hz, (170, 185, 205, int(62 * (1 - y / 190) ** 2)), (0, y), (WIDTH, y))
    return hz


def build_ground_tile(w):
    t = pygame.Surface((w, 256), pygame.SRCALPHA)
    rnd = random.Random(3)
    for _ in range(int(w * 256 / 1500)):
        x, y, r = rnd.randrange(w), rnd.randrange(24, 232), rnd.randint(4, 16)
        a = rnd.randint(8, 22)
        col = (0, 0, 0, a) if rnd.random() < 0.55 else (255, 255, 255, a)
        pygame.draw.ellipse(t, col, (x - r, y - r // 2, r * 2, r))
    return t


def build_vignette():
    v = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    n, d = 14, 12
    for i in range(n):
        a = int(105 * (1 - i / n) ** 2)
        pygame.draw.rect(v, (0, 0, 0, a), (i * d, i * d, WIDTH - 2 * i * d, HEIGHT - 2 * i * d), d)
    return v


def build_cine_grade():
    """تدرّج لوني سينمائي: تيل بارد من فوق ودفا برتقالي من تحت (طبقة واحدة بتتخزّن)."""
    g = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    for y in range(HEIGHT):
        k = y / (HEIGHT - 1)
        if k < 0.5:
            col, a = (10, 74, 100), int(40 * (1 - k / 0.5) ** 1.5)
        else:
            col, a = (130, 56, 10), int(34 * ((k - 0.5) / 0.5) ** 1.5)
        pygame.draw.line(g, col + (a,), (0, y), (WIDTH, y))
    return g


def build_cine_vignette(peak=150):
    """فينييت بيضاوي بيغمّق الأطراف والأركان (أقوى من العادي)."""
    v = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    v.fill((0, 0, 0, peak))
    steps = 20
    for i in range(steps):
        k = 1.06 - i * (1.06 - 0.42) / steps                 # من برّه لجوّه
        a = int(peak * clamp((k - 0.42) / 0.58, 0.0, 1.0) ** 2.2)
        hw, hh = WIDTH * 0.5 * k * 1.414, HEIGHT * 0.5 * k * 1.414
        pygame.draw.ellipse(v, (0, 0, 0, a), (WIDTH / 2 - hw, HEIGHT / 2 - hh, hw * 2, hh * 2))
    return v


def _over(src, dst):
    """دمج 'over' صحيح لبكسلين RGBA (عشان الحبيبات تتدمج في الطبقة الجاهزة من غير ما تضعف)."""
    sa, da = src[3] / 255.0, dst[3] / 255.0
    oa = sa + da * (1.0 - sa)
    if oa <= 0.0:
        return (0, 0, 0, 0)
    k = da * (1.0 - sa)
    return (int((src[0] * sa + dst[0] * k) / oa), int((src[1] * sa + dst[1] * k) / oa),
            int((src[2] * sa + dst[2] * k) / oa), int(oa * 255 + 0.5))


CINE_GRAIN_FRAMES, CINE_GRAIN_HOLD = 4, 3        # 4 أشكال للحبيبات، كل واحد بيثبت 3 فريمات (~20 مرة في الثانية زي الفيلم)


def build_cine_overlays(n=CINE_GRAIN_FRAMES):
    """طبقة السينما الجاهزة: (فينييت + تدرّج لوني + حبيبات فيلم) متدمجين مسبقًا في سطح واحد لكل فريم حبيبات.
    كده الرسم كل فريم blit واحد بس بدل 3 طبقات بحجم الشاشة كلها (ده اللي كان بيعلّق اللعبة).
    فيه نسختين: ui (القوائم - فينييت أقوى) و play (اللعب / الإيقاف / النهاية)."""
    grade = build_cine_grade()
    rnd = random.Random(2026)
    grain = []                                    # لكل فريم: قايمة (x, y, لون RGBA)
    for _ in range(n):
        pts = []
        for _p in range(max(2500, WIDTH * HEIGHT // 80)):
            x, y = rnd.randrange(WIDTH - 1), rnd.randrange(HEIGHT - 1)
            col = (255, 255, 255, rnd.randint(8, 22)) if rnd.random() < 0.5 else (0, 0, 0, rnd.randint(10, 26))
            pts.append((x, y, col))
        grain.append(pts)
    out = {}
    for name, peak in (("ui", 105), ("play", 125)):
        base = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        base.blit(build_cine_vignette(peak), (0, 0))
        base.blit(grade, (0, 0))                  # التدرّج فوق الفينييت: الأطراف الغامقة بتفضل غامقة
        frames = []
        for pts in grain:
            f = base.copy()
            for x, y, col in pts:
                f.fill(_over(col, f.get_at((x, y))), (x, y, 2, 2))
            frames.append(f.convert_alpha())
        out[name] = frames
    return out


def build_cine_band(w, h=128):
    """شريط عنوان سينمائي: غامق في النص وبيتلاشى ناحية الأطراف."""
    b = pygame.Surface((w, h), pygame.SRCALPHA)
    m = w / 2
    for x in range(w):
        a = int(175 * (1 - abs(x - m) / m) ** 0.55)
        pygame.draw.line(b, (4, 6, 12, a), (x, 0), (x, h))
    return b


_streak_cache, _streak_base = {}, {}


def streak(length, color):
    """خط لمعان أفقي (anamorphic flare). القالب الرمادي بيتبني مرة، واللون بيتطبّق بـ blend سريع (من غير set_at)."""
    key = (length, color)
    s = _streak_cache.get(key)
    if s is None:
        base = _streak_base.get(length)
        if base is None:
            h = 9
            base = pygame.Surface((length, h))
            base.fill((0, 0, 0))
            half = length / 2
            for x in range(length):
                kx = (1 - abs(x - half) / half) ** 1.7
                for y in range(h):
                    f = kx * (1 - abs(y - (h - 1) / 2) / (h / 2)) ** 1.4
                    if f > 0.01:
                        v = int(255 * f)
                        base.set_at((x, y), (v, v, v))
            _streak_base[length] = base
        s = base.copy()
        s.fill(color, special_flags=pygame.BLEND_RGB_MULT)
        _streak_cache[key] = s
    return s


def add_streak(surf, cx, cy, length, color):
    sp = streak(int(length), color)
    surf.blit(sp, (int(cx - sp.get_width() / 2), int(cy - sp.get_height() / 2)), special_flags=pygame.BLEND_RGB_ADD)


_HAUNT_DECOR, _HAUNT_FAR = {}, {}


_BEAM_CACHE = {}


def beam_mask(level, side, steer, ghost=False):
    """مخروط ضوء ناعم: بيتّسع ويخفت مع المسافة وحوافه متدرّجة (بيتخصم من طبقة الضلمة)."""
    key = (level, side, steer, ghost)
    m = _BEAM_CACHE.get(key)
    if m is not None:
        return m
    HW, L = 82, 340
    base = pygame.Surface((HW * 2, L * 2), pygame.SRCALPHA)
    prof = pygame.Surface((128, 2), pygame.SRCALPHA)
    for x in range(128):
        u = abs((x + 0.5) / 64.0 - 1.0)
        prof.fill((0, 0, 0, int(255 * (1.0 - u * u) ** 1.7)), (x, 0, 1, 2))
    for y in range(L):
        t = y / L
        hw = max(3, int(4 + 74 * t ** 0.72))
        if ghost:       # طور الأشباح: نفس شكل المخروط بس أقوى وبيوصل أبعد
            a = int(255 * min(1.0, 1.0 * level) * (1.0 - t) ** 0.8)
        else:
            a = int(255 * 0.92 * level * (1.0 - t) ** 1.25)
        if a <= 0:
            continue
        row = pygame.transform.smoothscale(prof, (hw * 2, 1))
        row.fill((255, 255, 255, a), special_flags=pygame.BLEND_RGBA_MULT)
        base.blit(row, (HW - hw, L - y - 1))
    m = pygame.transform.rotate(base, -side * 3.0 - steer * 2.0)
    _BEAM_CACHE[key] = m
    return m


def build_red_vignette():
    """حواف حمرا غامقة بتنبض مع دقات القلب."""
    v = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    n, d = 18, 14
    for i in range(n):
        a = int(230 * (1 - i / n) ** 2)
        pygame.draw.rect(v, (110, 0, 8, a), (i * d, i * d, WIDTH - 2 * i * d, HEIGHT - 2 * i * d), d)
    return v


def haunted_decor(variant, size):
    """ديكور مقابر على جنب الطريق: شجرة ميتة، شاهد قبر، فانوس أرواح."""
    key = (variant, size)
    spr = _HAUNT_DECOR.get(key)
    if spr is not None:
        return spr
    k = (0.8, 1.0, 1.3)[size]
    R = int(18 * k)
    dim = R * 2 + 14
    rnd = random.Random(variant * 977 + size * 31)

    def paint(s, S):
        c = dim * S // 2
        pygame.draw.ellipse(s, (150, 190, 175, 34), (c - int(R * 1.0 * S), c - int(R * 0.7 * S), int(R * 2 * S), int(R * 1.4 * S)))
        if variant == 0:       # شجرة ميتة
            pygame.draw.circle(s, (0, 0, 0, 70), (c + 4 * S, c + 5 * S), int(R * 0.5 * S))
            for _ in range(9):
                a = rnd.uniform(0, 6.283)
                ln = rnd.uniform(0.55, 1.0) * R * S
                ex, ey = c + math.cos(a) * ln, c + math.sin(a) * ln
                mx, my = c + math.cos(a + 0.25) * ln * 0.5, c + math.sin(a + 0.25) * ln * 0.5
                pygame.draw.lines(s, (30, 26, 26), False, [(c, c), (mx, my), (ex, ey)], 3 * S)
                pygame.draw.lines(s, (72, 64, 60), False, [(c - S, c - S), (mx - S, my - S), (ex - S, ey - S)], S)
                for b in (-0.5, 0.6):
                    pygame.draw.line(s, (36, 30, 30), (mx, my), (mx + math.cos(a + b) * ln * 0.35,
                                                                    my + math.sin(a + b) * ln * 0.35), S + 1)
            pygame.draw.circle(s, (38, 32, 32), (c, c), int(4 * S))
            pygame.draw.circle(s, (84, 74, 70), (c - S, c - S), int(2 * S))
        elif variant == 1:     # شاهد قبر
            w2, h2 = int(R * 0.8 * S), int(R * 0.42 * S)
            pygame.draw.ellipse(s, (22, 18, 16), (c - w2 - 3 * S, c - h2 // 2 + 5 * S, w2 * 2 + 6 * S, h2 * 2))
            pygame.draw.rect(s, (0, 0, 0, 80), (c - w2 + 3 * S, c - h2 + 4 * S, w2 * 2, h2 * 2), border_radius=3 * S)
            pygame.draw.rect(s, (74, 78, 88), (c - w2, c - h2, w2 * 2, h2 * 2), border_radius=3 * S)
            pygame.draw.rect(s, (112, 118, 130), (c - w2 + S, c - h2 + S, w2 * 2 - 2 * S, h2 - S), border_radius=2 * S)
            for _ in range(5):
                pygame.draw.circle(s, (40, 78, 52), (c + rnd.randint(-w2, w2), c + rnd.randint(-h2, h2)), rnd.randint(S, 2 * S))
            pygame.draw.line(s, (36, 38, 44), (c - w2 // 2, c - h2), (c, c + h2 // 2), S)
            pygame.draw.line(s, (36, 38, 44), (c, c - h2 // 2), (c, c + h2 // 2 + S), 2 * S)
        else:                  # فانوس أرواح بلهب أخضر
            pygame.draw.circle(s, (0, 0, 0, 70), (c + 3 * S, c + 4 * S), int(R * 0.4 * S))
            pygame.draw.circle(s, (34, 34, 42), (c, c), int(R * 0.34 * S))
            pygame.draw.circle(s, (90, 94, 108), (c, c), int(R * 0.34 * S), S)
            for rr, al in ((R * 0.95, 26), (R * 0.7, 46), (R * 0.45, 80)):
                pygame.draw.circle(s, (90, 255, 170, al), (c, c), int(rr * S))
            pygame.draw.circle(s, (205, 255, 230), (c, c), int(R * 0.2 * S))

    spr = render_sprite(dim, dim, paint)
    _HAUNT_DECOR[key] = spr
    return spr


def haunted_far(variant):
    """سطوح بعيدة: بيت مهجور، مقبرة (ضريح)، وتاج شجرة ميتة."""
    v = variant % 3
    spr = _HAUNT_FAR.get(v)
    if spr is not None:
        return spr
    w, h = 96, 120 + 18 * variant
    rnd = random.Random(v * 53 + 5)

    def paint(s, S):
        if v == 0:             # سطح بيت مهجور
            pygame.draw.rect(s, (0, 0, 0, 90), (12 * S, 14 * S, (w - 12) * S, (h - 14) * S), border_radius=3 * S)
            pygame.draw.rect(s, (26, 28, 36), (0, 0, (w - 10) * S, (h - 10) * S), border_radius=3 * S)
            pygame.draw.rect(s, (46, 50, 62), (3 * S, 3 * S, (w - 16) * S, (h - 16) * S))
            for y in range(6, h - 18, 9):
                pygame.draw.line(s, (30, 32, 42), (4 * S, y * S), ((w - 14) * S, y * S), S)
            pygame.draw.ellipse(s, (4, 4, 8), (18 * S, (h // 2 - 10) * S, 30 * S, 20 * S))      # سقف مكسور
            pygame.draw.ellipse(s, (70, 255, 170, 40), (22 * S, (h // 2 - 6) * S, 22 * S, 12 * S))
            pygame.draw.rect(s, (22, 22, 28), ((w - 34) * S, 8 * S, 12 * S, 12 * S))              # مدخنة
        elif v == 1:           # ضريح
            pygame.draw.rect(s, (0, 0, 0, 90), (10 * S, 12 * S, (w - 14) * S, (h - 18) * S), border_radius=2 * S)
            pygame.draw.rect(s, (86, 90, 100), (0, 0, (w - 18) * S, (h - 22) * S), border_radius=2 * S)
            pygame.draw.rect(s, (130, 136, 148), (4 * S, 4 * S, (w - 26) * S, (h - 30) * S))
            pygame.draw.rect(s, (60, 64, 74), (w // 2 * S - 14 * S, 10 * S, 6 * S, (h - 44) * S))
            pygame.draw.rect(s, (60, 64, 74), (w // 2 * S - 28 * S, (h // 3) * S, 34 * S, 6 * S))   # صليب
            for _ in range(10):
                pygame.draw.circle(s, (46, 84, 58), (rnd.randint(4, w - 24) * S, rnd.randint(4, h - 30) * S), rnd.randint(S, 3 * S))
        else:                  # تاج شجرة ميتة كبيرة
            pygame.draw.ellipse(s, (0, 0, 0, 90), (10 * S, 14 * S, (w - 14) * S, (h - 18) * S))
            cx, cy = (w // 2 - 6) * S, (h // 2 - 6) * S
            for _ in range(16):
                a = rnd.uniform(0, 6.283)
                ln = rnd.uniform(0.5, 1.0) * min(w, h) * 0.44 * S
                pygame.draw.line(s, (26, 22, 24), (cx, cy), (cx + math.cos(a) * ln, cy + math.sin(a) * ln), 4 * S)
                pygame.draw.line(s, (60, 54, 54), (cx - S, cy - S), (cx - S + math.cos(a) * ln, cy - S + math.sin(a) * ln), S)
            pygame.draw.circle(s, (32, 28, 30), (cx, cy), 8 * S)

    spr = render_sprite(w, h, paint)
    _HAUNT_FAR[v] = spr
    return spr


def decor_sprite(theme, variant, size):
    key = (theme, variant, size)
    spr = _decor_cache.get(key)
    if spr is not None:
        return spr
    k = (0.8, 1.0, 1.3)[size]
    R = int(18 * k)
    dim = R * 2 + 14
    rnd = random.Random(hash(key) & 0xFFFF)

    def paint(s, S):
        c = dim * S // 2
        sh = (0, 0, 0, 55)
        if theme in (0, 3):
            if variant == 0:       # شجرة
                pygame.draw.circle(s, sh, (c + 5 * S, c + 7 * S), R * S)
                for rad, off, col in ((1.0, 0, (22, 84, 32)), (0.88, -2, (34, 114, 44)),
                                      (0.60, -5, (52, 146, 62)), (0.28, -8, (96, 180, 94))):
                    pygame.draw.circle(s, col, (c + off * S, c + off * S), int(R * rad * S))
                for _ in range(14):
                    a, d = rnd.uniform(0, 6.28), rnd.uniform(0.2, 0.9) * R * S
                    pygame.draw.circle(s, (20, 80, 30), (c + math.cos(a) * d, c + math.sin(a) * d), S)
            elif variant == 1:     # شجيرة بزهور
                r2 = int(R * 0.55)
                pygame.draw.circle(s, sh, (c + 3 * S, c + 4 * S), r2 * S)
                for dx, dy in ((-4, 2), (4, 3), (0, -4)):
                    pygame.draw.circle(s, (28, 100, 40), (c + dx * S, c + dy * S), int(r2 * 0.8 * S))
                    pygame.draw.circle(s, (46, 134, 56), (c + (dx - 1) * S, c + (dy - 1) * S), int(r2 * 0.5 * S))
                for _ in range(5):
                    pygame.draw.circle(s, rnd.choice(((240, 120, 160), (250, 220, 80), (240, 240, 240))),
                                       (c + rnd.randint(-7, 7) * S, c + rnd.randint(-7, 7) * S), S + 1)
            else:                  # شجرة بيضاوية
                pygame.draw.ellipse(s, sh, (c - (R - 6) * S + 5 * S, c - R * S + 8 * S, (R - 4) * 2 * S, R * 2 * S))
                for sc, col in ((1.0, (26, 92, 40)), (0.78, (40, 122, 54)), (0.5, (66, 160, 78))):
                    pygame.draw.ellipse(s, col, (c - int((R - 5) * sc * S), c - int(R * sc * S),
                                                 int((R - 5) * 2 * sc * S), int(R * 2 * sc * S)))
        elif theme == 1:
            if variant == 0:       # صبار
                pygame.draw.circle(s, sh, (c + 4 * S, c + 5 * S), int(R * 0.55 * S))
                for dx, dy, rr in ((-7, 1, 4), (7, -2, 4), (0, 0, 7)):
                    pygame.draw.circle(s, (34, 110, 52), (c + dx * S, c + dy * S), int(rr * k * S))
                    pygame.draw.circle(s, (66, 150, 78), (c + (dx - 1) * S, c + (dy - 1) * S), int(rr * 0.55 * k * S))
            elif variant == 1:     # صخرة
                pts = [(c + math.cos(a) * R * 0.7 * rnd.uniform(0.8, 1.1) * S,
                        c + math.sin(a) * R * 0.55 * rnd.uniform(0.8, 1.1) * S) for a in
                       [i * 6.283 / 9 for i in range(9)]]
                pygame.draw.polygon(s, sh, [(x + 4 * S, y + 5 * S) for x, y in pts])
                pygame.draw.polygon(s, (120, 100, 82), pts)
                pygame.draw.polygon(s, (158, 136, 112), [(c + (x - c) * 0.6 - 2 * S, c + (y - c) * 0.6 - 2 * S) for x, y in pts])
            else:                  # شجيرة جافة
                for _ in range(7):
                    a = rnd.uniform(0, 6.28)
                    pygame.draw.line(s, (122, 96, 52), (c, c), (c + math.cos(a) * R * 0.7 * S, c + math.sin(a) * R * 0.7 * S), 2 * S)
                pygame.draw.circle(s, (150, 120, 66), (c, c), int(R * 0.28 * S))
        else:
            if variant == 0:       # صنوبر بالثلج
                pygame.draw.circle(s, (40, 60, 100, 70), (c + 5 * S, c + 7 * S), R * S)
                for rad, col in ((1.0, (20, 76, 54)), (0.74, (28, 98, 68)), (0.46, (40, 120, 84))):
                    pygame.draw.circle(s, col, (c, c), int(R * rad * S))
                for _ in range(10):
                    a, d = rnd.uniform(0, 6.28), rnd.uniform(0.3, 0.95) * R * S
                    pygame.draw.circle(s, (235, 245, 255), (c + math.cos(a) * d, c + math.sin(a) * d), int(2.4 * S))
                pygame.draw.circle(s, (240, 248, 255), (c - 2 * S, c - 2 * S), int(R * 0.22 * S))
            elif variant == 1:     # كومة ثلج
                pygame.draw.ellipse(s, (60, 80, 130, 60), (c - R * S + 4 * S, c - R * S // 2 + 6 * S, R * 2 * S, R * S))
                pygame.draw.ellipse(s, (205, 218, 238), (c - R * S, c - int(R * 0.6 * S), R * 2 * S, int(R * 1.2 * S)))
                pygame.draw.ellipse(s, (246, 250, 255), (c - int(R * 0.8 * S), c - int(R * 0.5 * S), int(R * 1.3 * S), int(R * 0.8 * S)))
            else:                  # صخرة مثلجة
                pygame.draw.circle(s, (60, 80, 130, 60), (c + 4 * S, c + 5 * S), int(R * 0.6 * S))
                pygame.draw.circle(s, (110, 118, 135), (c, c), int(R * 0.6 * S))
                pygame.draw.circle(s, (240, 247, 255), (c - 2 * S, c - 3 * S), int(R * 0.38 * S))

    spr = render_sprite(dim, dim, paint)
    _decor_cache[key] = spr
    return spr


def far_sprite(theme, variant):
    key = (theme, variant)
    spr = _far_cache.get(key)
    if spr is not None:
        return spr
    w, h = 96, 120 + 18 * variant
    rnd = random.Random(variant * 31 + theme)

    def paint(s, S):
        if theme in (0, 3):    # أسطح مباني
            pygame.draw.rect(s, (0, 0, 0, 70), (12 * S, 14 * S, (w - 12) * S, (h - 14) * S), border_radius=3 * S)
            base = [(122, 128, 140), (156, 144, 130), (104, 116, 132), (138, 122, 118)][variant]
            pygame.draw.rect(s, shade(base, 0.7), (0, 0, (w - 10) * S, (h - 10) * S), border_radius=3 * S)
            pygame.draw.rect(s, base, (3 * S, 3 * S, (w - 16) * S, (h - 16) * S), border_radius=2 * S)
            pygame.draw.rect(s, shade(base, 1.12), (6 * S, 6 * S, (w - 22) * S, (h - 22) * S))
            for _ in range(3 + variant):
                x, y = rnd.randint(10, w - 46), rnd.randint(10, h - 42)
                pygame.draw.rect(s, shade(base, 0.8), (x * S, y * S, 24 * S, 18 * S), border_radius=2 * S)
                pygame.draw.rect(s, shade(base, 1.25), ((x + 2) * S, (y + 2) * S, 20 * S, 14 * S))
                pygame.draw.circle(s, (60, 64, 72), ((x + 12) * S, (y + 9) * S), 6 * S)
                pygame.draw.circle(s, (110, 116, 128), ((x + 12) * S, (y + 9) * S), 3 * S)
            if theme == 3:
                for x, y in ((8, 8), (w - 24, 8), (8, h - 24), (w - 24, h - 24)):
                    pygame.draw.circle(s, (255, 200, 90), (x * S, y * S), 2 * S + 1)
        elif theme == 1:       # تكوين صخري
            pts = [((w / 2 + math.cos(a) * w * 0.42 * rnd.uniform(0.75, 1.05)) * S,
                    (h / 2 + math.sin(a) * h * 0.42 * rnd.uniform(0.75, 1.05)) * S)
                   for a in [i * 6.283 / 11 for i in range(11)]]
            pygame.draw.polygon(s, (60, 40, 20, 70), [(x + 8 * S, y + 10 * S) for x, y in pts])
            pygame.draw.polygon(s, (150, 92, 54), pts)
            for f, col in ((0.78, (178, 114, 68)), (0.52, (204, 140, 88)), (0.28, (222, 164, 108))):
                pygame.draw.polygon(s, col, [(w * S / 2 + (x - w * S / 2) * f - 3 * S,
                                              h * S / 2 + (y - h * S / 2) * f - 4 * S) for x, y in pts])
        else:                  # تلال ثلجية
            pygame.draw.ellipse(s, (60, 80, 130, 60), (10 * S, 14 * S, (w - 10) * S, (h - 14) * S))
            pygame.draw.ellipse(s, (196, 210, 232), (0, 0, (w - 8) * S, (h - 10) * S))
            pygame.draw.ellipse(s, (232, 240, 252), (6 * S, 5 * S, (w - 26) * S, (h - 30) * S))
            pygame.draw.ellipse(s, (250, 252, 255), (16 * S, 12 * S, (w - 52) * S, (h - 56) * S))

    spr = render_sprite(w, h, paint)
    _far_cache[key] = spr
    return spr


# ============================================================ الكيانات
class Entity:
    def __init__(self, cx, y, w, h):
        self.w, self.h = w, h
        self.cx, self.y = float(cx), float(y)
        self.rect = pygame.Rect(0, 0, w, h)
        self.sync()

    def sync(self):
        self.rect.centerx = int(round(self.cx))
        self.rect.y = int(round(self.y))

    def move(self, dx, dy):
        self.cx += dx
        self.y += dy
        self.sync()


class Enemy(Entity):
    def __init__(self, lane, kind, speed, color):
        w, h = CAR_SIZES[kind]
        super().__init__(lane_center(lane), -h - 10, w, h)
        self.kind, self.speed, self.color, self.passed = kind, speed, color, False

    def update(self, road_speed):
        p = getattr(self, "push", 0.0)
        if p:                                    # دفعة من تصادم: بتتلاشى بالتدريج
            self.cx = clamp(self.cx + p, ROAD_X + self.w / 2, ROAD_X + ROAD_W - self.w / 2)
            self.push = p * 0.9 if abs(p) > 0.1 else 0.0
        elif getattr(self, "sig", 0) == 0 and hasattr(self, "tx"):   # بعد الدفعة ترجع لنص حارتها
            self.cx += (lane_center(_lane_of(self.cx)) - self.cx) * 0.04
        self.move(0, (road_speed - self.speed) * WORLD_K)

    def draw(self, surf):
        img = car_surface(self.kind, self.color, accent_for(self.color))
        # ميلان خفيف مع تغيير الحارة (بيتسلّس مع الحركة الجانبية)
        vx = self.cx - getattr(self, "_pcx", self.cx)
        self._pcx = self.cx
        tl = getattr(self, "tilt", 0.0)
        tl += (clamp(vx * 5.0, -9.0, 9.0) - tl) * 0.25
        self.tilt = tl
        sp = getattr(self, "spin", 0.0)
        if sp:
            self.spin = sp = (sp * 0.93 if abs(sp) > 1.0 else 0.0)
        if self.kind != "barrier" and abs(tl) + abs(sp) > 0.6:
            rot = pygame.transform.rotozoom(img, -(tl + sp), 1.0)
            rc = rot.get_rect(center=(self.rect.centerx, self.rect.centery))
            blit_3d(surf, rot, rc.x, rc.y, 1.0, False)
        else:
            blit_3d(surf, img, self.rect.x - CAR_PAD, self.rect.y, 1.0, True)
        if getattr(self, "braking", False):      # أنوار الفرامل الحمرا
            for fx in (0.22, 0.78):
                add_glow(surf, self.rect.x + self.rect.w * fx, self.rect.bottom - 3, 13, (190, 28, 28))
        if getattr(self, "sig", 0) and blink_on():
            draw_blinkers(surf, self.rect, self.sig, self.kind)


class Bike(Enemy):
    """موتوسيكل بيتعرّج جوه حارته وبيميل مع الحركة."""
    def __init__(self, lane, speed, color):
        super().__init__(lane, "bike", speed, color)
        self.home = float(lane_center(lane))
        self.t = random.uniform(0, 6.28)
        self.freq = random.uniform(0.035, 0.07)
        self.amp = 2.5          # بدل التعرّج الواسع: اهتزاز خفيف جداً، والحركة الأساسية بتغيير الحارة زي العربيات
        self.vx = 0.0

    def update(self, road_speed):
        p = getattr(self, "push", 0.0)
        if p:
            self.home = clamp(self.home + p, ROAD_X + 14, ROAD_X + ROAD_W - 14)
            self.push = p * 0.88 if abs(p) > 0.1 else 0.0
        self.t += self.freq
        nx = self.home + math.sin(self.t) * self.amp
        self.vx = nx - self.cx
        self.cx = nx
        self.move(0, (road_speed - self.speed) * WORLD_K)

    def draw(self, surf):
        img = car_surface("bike", self.color, accent_for(self.color))
        rotated = abs(self.vx) > 0.05
        if rotated:
            img = pygame.transform.rotozoom(img, -clamp(self.vx * 6, -16, 16), 1.0)
        rc = img.get_rect(center=(self.rect.centerx, self.rect.centery))
        blit_3d(surf, img, rc.x, rc.y, 1.0, True)
        if getattr(self, "sig", 0) and blink_on():
            draw_blinkers(surf, self.rect, self.sig, "bike")


def settle_bikes(enemies):
    """الموتوسيكل ما يعدّيش من جوه عربية قدامه في نفس الحارة: يهدّي لسرعتها."""
    for b in enemies:
        if not isinstance(b, Bike):
            continue
        for o in enemies:
            if o is b or isinstance(o, Bike) or o.kind == "barrier":
                continue
            if abs(o.rect.centerx - b.home) < LANE_W * 0.6 and o.rect.bottom > b.rect.top - 70 \
                    and o.rect.top < b.rect.bottom + 10 and o.speed < b.speed:
                b.speed = o.speed


def draw_star(surf, cx, cy, r, color):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    pygame.draw.polygon(surf, color, pts)
    pygame.draw.polygon(surf, (18, 18, 24), pts, 1)


def blink_on():
    return (pygame.time.get_ticks() // 330) % 2 == 0


def draw_blinkers(surf, rect, side, kind):
    """إشارة يمين/شمال برتقانية بتنوّر وتطفي (أمام وخلف الجنب المطلوب)."""
    amber = (255, 168, 20)
    if kind == "bike":
        pts = [(rect.centerx + side * 10.2, rect.y + 18.5), (rect.centerx + side * 3.1, rect.y + rect.h - 3)]
    else:
        fx = rect.x + rect.w * (0.07 if side < 0 else 0.93)
        pts = [(fx, rect.y + 5), (fx, rect.bottom - 5)]
    for x, y in pts:
        pygame.draw.rect(surf, (255, 205, 70), (int(x) - 2, int(y) - 2, 5, 4), border_radius=1)
        add_glow(surf, x, y, 11, amber)


def traffic_react(enemies, hazards, player_rect):
    """العربيات بتتفاعل مع الطريق: بتفرمل لو في عربية أبطأ قدامها، وبتفادى الزيت والمخروطات (بإشارة وتغيير حارة أو فرملة)."""
    for e in enemies:
        if e.kind == "barrier" or isinstance(e, Bike):
            continue
        if not hasattr(e, "base_speed"):
            e.base_speed, e.braking = e.speed, False
        target = e.base_speed
        # عربية أبطأ قدامي في نفس الحارة؟
        for o in enemies:
            if o is e or o.kind == "barrier":
                continue
            if abs(o.cx - e.cx) < LANE_W * 0.6 and o.rect.bottom <= e.rect.top + 4 \
                    and e.rect.top - o.rect.bottom < 120 and o.speed < e.speed + 0.2:
                target = min(target, o.speed)
        # عائق على الطريق قدامي؟
        for hz in hazards:
            if hz.kind not in ("oil", "cone"):
                continue
            if abs(hz.rect.centerx - e.cx) < LANE_W * 0.55 and hz.rect.bottom <= e.rect.top + 4 \
                    and e.rect.top - hz.rect.bottom < 150:
                if getattr(e, "sig", 0) == 0 and hasattr(e, "tx"):
                    lane = _lane_of(e.cx)
                    for d in random.sample((-1, 1), 2):
                        nl = lane + d
                        tx = lane_center(nl) if 0 <= nl < LANES else None
                        if tx is None or abs(player_rect.centerx - tx) < LANE_W * 0.8 and \
                                e.rect.bottom > player_rect.top - 160 and e.rect.top < player_rect.bottom + 100:
                            continue
                        if any(o is not e and o.kind != "barrier" and abs(o.rect.centerx - tx) < LANE_W * 0.72
                               and o.rect.bottom > e.rect.top - 90 and o.rect.top < e.rect.bottom + 90 for o in enemies):
                            continue
                        e.sig, e.sig_t, e.tx = d, 24, float(tx)
                        break
                if getattr(e, "sig", 0) == 0:
                    target = min(target, e.base_speed * 0.6)
        diff = target - e.speed
        e.braking = diff < -0.03
        e.speed += clamp(diff, -0.14, 0.05)


def _lane_of(cx):
    return int(clamp((cx - ROAD_X) // LANE_W, 0, LANES - 1))


def update_signals(enemies, player_rect):
    """بعض العربيات والموتوسيكلات بتدّي إشارة الأول وبعدين تغيّر الحارة (لو فاضية)."""
    for e in enemies:
        if e.kind == "barrier":
            continue
        if not hasattr(e, "sig"):
            e.sig, e.sig_t, e.tx = 0, 0, 0.0
            e.cool = random.randint(60, 300) if random.random() < 0.8 else 10 ** 9
        bike = isinstance(e, Bike)
        base = e.home if bike else e.cx

        def lane_free(tx):
            for o in enemies:
                if o is e or o.kind == "barrier":
                    continue
                if abs(o.rect.centerx - tx) < LANE_W * 0.72 and \
                        o.rect.bottom > e.rect.top - 90 and o.rect.top < e.rect.bottom + 90:
                    return False
            return abs(player_rect.centerx - tx) > LANE_W * 0.8 or player_rect.top > e.rect.bottom + 150 \
                or player_rect.bottom < e.rect.top - 60

        if e.sig == 0:
            e.cool -= 1
            if e.cool <= 0:
                ahead = 30 < e.rect.centery < HEIGHT * 0.85 and (e.rect.bottom < player_rect.top - 130 or e.rect.top > player_rect.bottom + 160)
                if ahead:
                    lane = _lane_of(base)
                    opts = [d for d in (-1, 1) if 0 <= lane + d < LANES and lane_free(lane_center(lane + d))]
                    if opts:
                        d = random.choice(opts)
                        e.sig, e.sig_t, e.tx = d, 60, float(lane_center(lane + d))
                        continue
                e.cool = random.randint(50, 160)
        else:
            if e.sig_t > 0:
                e.sig_t -= 1
                if e.sig_t == 0 and not lane_free(e.tx):
                    e.sig, e.cool = 0, random.randint(80, 200)
            else:
                step = 1.6 if e.tx > base else -1.6
                if abs(e.tx - base) <= 1.6:
                    step = e.tx - base
                    e.sig, e.cool = 0, (random.randint(260, 700) if random.random() < 0.4 else 10 ** 9)
                if bike:
                    e.home += step
                else:
                    e.cx += step
                    e.sync()


class Barrier(Entity):
    """حاجز طريق يغطي حارتين متجاورتين."""
    kind = "barrier"

    def __init__(self, lane, span=2):
        super().__init__(ROAD_X + (lane + span / 2) * LANE_W, -40, span * LANE_W - 16, 26)
        self.speed, self.passed = 0.0, False

    def update(self, road_speed):
        self.move(0, road_speed * WORLD_K)

    def draw(self, surf):
        r = self.rect
        for x in (r.x + 14, r.right - 22):
            pygame.draw.rect(surf, (70, 70, 78), (x, r.bottom - 4, 8, 10), border_radius=2)
        pygame.draw.rect(surf, (235, 235, 235), r, border_radius=5)
        pol = getattr(self, "pol", False)
        for x in range(r.x + 2, r.right - 16, 30):
            pygame.draw.polygon(surf, (40, 80, 210) if pol else (210, 45, 45), [(x, r.bottom - 2), (x + 14, r.bottom - 2),
                                                      (x + 24, r.y + 2), (x + 10, r.y + 2)])
        pygame.draw.rect(surf, (255, 255, 255), (r.x + 2, r.y + 2, r.w - 4, 3), border_radius=2)
        pygame.draw.rect(surf, (40, 40, 46), r, 2, border_radius=5)
        for x in (r.x + 8, r.right - 8):
            if pol:                                   # حاجز شرطة: لمبات حمرا/زرقا بتتبادل
                c = (255, 40, 50) if (pygame.time.get_ticks() // 180 + (1 if x > r.centerx else 0)) % 2 == 0 else (60, 100, 255)
                add_glow(surf, x, r.y - 3, 24, tuple(int(v * 0.8) for v in c))
                pygame.draw.circle(surf, c, (x, r.y - 3), 4)
            else:
                pygame.draw.circle(surf, (255, 170, 30), (x, r.y - 3), 4)


_GHOST_CACHE = {}
_GHOSTCAR_CACHE = {}
GHOST_GREEN = (80, 255, 170)


def ghost_sprite(size, mood=0):
    """شبح مرعب: وش مستطيل بعيون غايرة وفم مفتوح، دراعات بمخالب، وديل ممزّق بيتلاشى (mood=1: بيصرخ وعينيه حمرا)."""
    key = (size, mood)
    spr = _GHOST_CACHE.get(key)
    if spr is None:
        S = 4
        w, h = size, int(size * 1.25)
        W, H = w * S, h * S
        big = pygame.Surface((W, H), pygame.SRCALPHA)

        def P(x, y):
            return (x * W, y * H)

        pale, rim = (212, 226, 232), (96, 120, 134)
        # الجسم: راس مطوّل + كتاف + ديل ممزّق بأطراف مدببة بأطوال مختلفة
        tail = [(0.10, 0.96), (0.17, 0.80), (0.25, 1.00), (0.33, 0.84), (0.43, 0.99), (0.52, 0.82),
                (0.61, 1.00), (0.70, 0.85), (0.79, 0.98), (0.87, 0.80), (0.92, 0.94)]
        body = [(0.26, 0.10), (0.34, 0.02), (0.66, 0.02), (0.74, 0.10), (0.77, 0.30), (0.88, 0.46),
                (0.90, 0.72)] + tail[::-1] + [(0.12, 0.72), (0.12, 0.46), (0.23, 0.30)]
        pygame.draw.polygon(big, rim, [(x * W + (3 if x > 0.5 else -3) * 1, y * H) for x, y in body])
        pygame.draw.polygon(big, pale, [P(x, y) for x, y in body])
        pygame.draw.ellipse(big, (236, 244, 246), (0.34 * W, 0.04 * H, 0.22 * W, 0.16 * H))      # لمعة على الجبهة
        # دراعات طويلة بمخالب رافعاها لفوق
        aw = max(2, int(0.045 * W))
        for sx in (-1, 1):
            x0 = 0.5 + sx * 0.36
            pts = [(x0, 0.50), (0.5 + sx * 0.48, 0.38), (0.5 + sx * 0.50, 0.22)]
            pygame.draw.lines(big, pale, False, [P(x, y) for x, y in pts], aw)
            tx, ty = pts[-1]
            for dx, dy in ((-0.06, -0.10), (0.0, -0.13), (0.06, -0.10)):
                pygame.draw.line(big, (232, 240, 242), P(tx, ty), P(tx + dx * sx, ty + dy), max(1, aw // 2))
        # تغوير الخدود
        pygame.draw.ellipse(big, (120, 146, 160), (0.30 * W, 0.34 * H, 0.14 * W, 0.18 * H))
        pygame.draw.ellipse(big, (120, 146, 160), (0.56 * W, 0.34 * H, 0.14 * W, 0.18 * H))
        # العيون: تجاويف سودة مائلة (غاضبة) وفيها بؤبؤ بيلمع
        for sx in (-1, 1):
            cx = 0.5 + sx * 0.14
            eye = [(cx - sx * 0.10, 0.17), (cx + sx * 0.09, 0.24), (cx + sx * 0.07, 0.35), (cx - sx * 0.08, 0.30)]
            pygame.draw.polygon(big, (4, 6, 10), [P(x, y) for x, y in eye])
            pup = (255, 60, 50) if mood else (130, 255, 190)
            pygame.draw.circle(big, pup, P(cx + sx * 0.01, 0.285), max(2, int(0.035 * W)))
            pygame.draw.circle(big, (255, 255, 255), P(cx + sx * 0.01, 0.285), max(1, int(0.014 * W)))
        # الفم: ثقب أسود بيتمدّ لتحت (وفي الصراخ بيبقى ضخم بأسنان)
        if mood:
            mouth = [(0.35, 0.44), (0.65, 0.44), (0.62, 0.62), (0.56, 0.72), (0.5, 0.76), (0.44, 0.72), (0.38, 0.62)]
            pygame.draw.polygon(big, (3, 3, 6), [P(x, y) for x, y in mouth])
            for i in range(5):
                tx = 0.40 + i * 0.05
                pygame.draw.polygon(big, (228, 236, 238), [P(tx, 0.44), P(tx + 0.045, 0.44), P(tx + 0.0225, 0.50)])
        else:
            pygame.draw.ellipse(big, (3, 3, 6), (0.40 * W, 0.44 * H, 0.20 * W, 0.26 * H))
            pygame.draw.ellipse(big, (28, 40, 38), (0.44 * W, 0.50 * H, 0.12 * W, 0.14 * H))
        # بيتلاشى ناحية الديل (الراس أوضح حاجة)
        fade = pygame.Surface((W, H), pygame.SRCALPHA)
        for y in range(H):
            a = int(240 - 205 * max(0.0, (y / H - 0.35) / 0.65) ** 1.4) if y / H > 0.35 else 240
            pygame.draw.line(fade, (255, 255, 255, a), (0, y), (W, y))
        big.blit(fade, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        spr = pygame.transform.smoothscale(big, (w, h))
        _GHOST_CACHE[key] = spr
    return spr


def ghostcar_body(w, h):
    """عربية سودة كبيرة (شكل عربية جنازة) والمقدمة لفوق."""
    key = (w, h)
    spr = _GHOSTCAR_CACHE.get(key)
    if spr is None:
        pad = CAR_PAD
        spr = pygame.Surface((w + 2 * pad, h), pygame.SRCALPHA)
        for y in (int(h * 0.12), int(h * 0.72)):                       # الكاوتش
            pygame.draw.rect(spr, (3, 3, 5), (pad - 4, y, 8, 28), border_radius=3)
            pygame.draw.rect(spr, (3, 3, 5), (pad + w - 4, y, 8, 28), border_radius=3)
        pygame.draw.rect(spr, (6, 6, 9), (pad, 0, w, h), border_radius=16)
        pygame.draw.rect(spr, (24, 24, 33), (pad + 2, 2, w - 4, h - 4), border_radius=14)
        pygame.draw.rect(spr, (12, 12, 18), (pad + 6, 6, w - 12, h - 12), border_radius=12)
        pygame.draw.line(spr, (36, 36, 48), (pad + w // 2, 8), (pad + w // 2, int(h * 0.09)), 2)   # حرف الكبوت
        pygame.draw.polygon(spr, (16, 30, 36), [(pad + 14, int(h * 0.10)), (pad + w - 14, int(h * 0.10)),
                                                (pad + w - 8, int(h * 0.27)), (pad + 8, int(h * 0.27))])
        pygame.draw.polygon(spr, (70, 100, 110), [(pad + 14, int(h * 0.10)), (pad + w - 14, int(h * 0.10)),
                                                  (pad + w - 8, int(h * 0.27)), (pad + 8, int(h * 0.27))], 2)
        for x in (pad + 14, pad + w - 15):                                # شبكة السقف
            pygame.draw.line(spr, (60, 60, 74), (x, int(h * 0.31)), (x, int(h * 0.55)), 2)
        pygame.draw.rect(spr, (16, 30, 36), (pad + 10, int(h * 0.58), w - 20, int(h * 0.28)), border_radius=6)
        pygame.draw.rect(spr, (70, 100, 110), (pad + 10, int(h * 0.58), w - 20, int(h * 0.28)), 2, border_radius=6)
        for x in (pad + 8, pad + w - 20):                                 # الفنارات (مطفية)
            pygame.draw.rect(spr, (180, 235, 215), (x, 3, 12, 6), border_radius=2)
            pygame.draw.rect(spr, (120, 14, 14), (x, h - 9, 12, 5), border_radius=2)
        _GHOSTCAR_CACHE[key] = spr
    return spr


class GhostCar(Entity):
    """عربية سودة كبيرة مليانة أشباح بتطاردك، ولو مسكتك بتسحبك جواها."""
    kind = "ghostcar"

    def __init__(self, cx, gap):
        super().__init__(cx, 0, 80, 150)
        self.gap = float(gap)
        self.hot = 0.0                     # 0 هادي ... 1 هيجان (عيون حمرا + ابتسامة)

    def draw(self, surf, tick, night, rage=0.0):
        r = self.rect
        surf.blit(shadow_surface(r.w, r.h), (r.x - 3, r.y))
        pulse = 0.5 + 0.5 * math.sin(tick * 0.09)
        add_glow(surf, r.centerx, r.centery, 110, tint(GHOST_GREEN, 0.10 + 0.08 * pulse + 0.14 * rage))
        add_glow(surf, r.centerx, r.y - 40, 70, tint(GHOST_GREEN, 0.14 + 0.16 * rage))   # نور شبحي على الطريق قدامها
        surf.blit(ghostcar_body(r.w, r.h), (r.x - CAR_PAD, r.y))
        hot = clamp(max(self.hot, rage), 0.0, 1.0)
        eye = (int(120 + 135 * hot), int(255 - 215 * hot), int(190 - 150 * hot))
        # ابتسامة أسنان مسنّنة على الكبوت
        mx0, mx1, my = r.x + 15, r.right - 15, r.y + int(r.h * 0.052)
        pts = [(mx0 + i * (mx1 - mx0) / 12, my + (5 if i % 2 else 0)) for i in range(13)]
        add_glow(surf, r.centerx, my + 3, 26, tint(eye, 0.22 + 0.30 * hot))
        pygame.draw.lines(surf, (6, 6, 8), False, [(x, y + 1) for x, y in pts], 3)
        pygame.draw.lines(surf, (226, 238, 232), False, pts, 2)
        # --- أشباح جوه الإزاز
        old = surf.get_clip()
        windows = ((r.x + 10, r.y + int(r.h * 0.11), r.w - 20, int(r.h * 0.16), (24,), 1),
                   (r.x + 10, r.y + int(r.h * 0.58), r.w - 20, int(r.h * 0.28), (22, 22), 0))
        for wx, wy, ww, wh, sizes, mood in windows:
            surf.set_clip(pygame.Rect(wx, wy, ww, wh))
            add_glow(surf, wx + ww // 2, wy + wh // 2, 44, tint(GHOST_GREEN, 0.30 + 0.16 * pulse + 0.2 * rage))
            n = len(sizes)
            for i, sz in enumerate(sizes):
                gx = wx + ww * (i + 1) // (n + 1)
                gy = wy + wh // 2 + int(math.sin(tick * 0.12 + i * 2) * 3) + 3
                spr = ghost_sprite(sz + 4 * (wh > 30), mood or int(rage > 0.5))
                surf.blit(spr, spr.get_rect(center=(gx, gy)))
        surf.set_clip(old)
        # --- فنارات خضرا شبحية
        for x in (r.x + 14, r.right - 14):
            add_glow(surf, x, r.y + 6, 30, tint(eye, 0.55 + 0.25 * hot))
            pygame.draw.ellipse(surf, eye, (x - 6, r.y + 2, 12, 5))
        # --- أشباح بتلف حوالين العربية وفي الدنيا ورا
        for i in range(6):
            a = tick * (0.025 if i % 2 else -0.02) + i * 1.05
            gx = r.centerx + math.cos(a) * (r.w * 0.78 + 8 * math.sin(tick * 0.06 + i))
            gy = r.centery + math.sin(a) * (r.h * 0.5) + 6 * math.sin(tick * 0.1 + i * 2)
            spr = ghost_sprite(24 + (i % 3) * 5, 1 if i % 3 == 0 else 0)
            add_glow(surf, gx, gy, 20, tint(eye, 0.14 + 0.12 * hot))
            surf.blit(spr, spr.get_rect(center=(int(gx), int(gy))))
        for j, sz in enumerate((20, 16, 12)):
            gx = r.centerx + math.sin(tick * 0.05 + j * 1.7) * 30
            spr = ghost_sprite(sz, 0)
            surf.blit(spr, spr.get_rect(center=(int(gx), r.bottom + 18 + j * 26)))


class Cop(Entity):
    """سيارة شرطة بتطاردك من ورا."""
    kind = "cop"

    def __init__(self, cx, gap):
        w, h = CAR_SIZES["muscle"]
        super().__init__(cx, 0, w, h)
        self.off = 0                       # إزاحة جانبية عشان الشرطة متتلزقش فوق بعض
        self.gap = float(gap)              # المسافة (بكسل) بينها وبين اللاعب
        self.f = random.uniform(0.0, 0.04)  # فرق بسيط في قوة كل عربية
        self.surge = 0                     # اندفاعة تصادم (بتسرّعها مؤقتاً)
        self.pit_cd = random.randint(360, 700)   # تكتيك PIT: ضربة جانبية عشان تلفّك
        self.pit_t, self.pit_dir = 0, 0

    def draw(self, surf, tick, night):
        r = self.rect
        surf.blit(shadow_surface(r.w, r.h), (r.x - 3, r.y))
        red_left = (tick // 8) % 2 == 0
        lc, rc = ((255, 30, 40), (50, 90, 255)) if red_left else ((50, 90, 255), (255, 30, 40))
        cy = r.y + int(r.h * 0.50)
        bw = int(r.w * 0.30)
        # انعكاس اللمبات على الأسفلت حوالين العربية
        add_glow(surf, r.centerx - 20, cy, 62, tuple(int(v * 0.42) for v in lc))
        add_glow(surf, r.centerx + 20, cy, 62, tuple(int(v * 0.42) for v in rc))
        if night > 40:                                   # كشافات قدامية بتنوّر ناحية اللاعب
            add_glow(surf, r.centerx, r.y - 18, 46, (70, 66, 50))
        img = car_surface("muscle", (236, 238, 244), (25, 45, 120))
        blit_3d(surf, img, r.x - CAR_PAD, r.y, 1.0, True)
        pygame.draw.rect(surf, (18, 18, 26), (r.centerx - bw - 2, cy - 5, bw * 2 + 4, 10), border_radius=3)
        pygame.draw.rect(surf, lc, (r.centerx - bw, cy - 4, bw - 1, 8), border_radius=2)
        pygame.draw.rect(surf, rc, (r.centerx + 1, cy - 4, bw - 1, 8), border_radius=2)
        add_glow(surf, r.centerx - bw // 2, cy, 34, lc)
        add_glow(surf, r.centerx + bw // 2, cy, 34, rc)
        if self.pit_t > 0 and (tick // 3) % 2 == 0:      # تحذير: هتضرب من الجنب
            add_glow(surf, r.centerx + self.pit_dir * 26, r.centery, 70, (255, 50, 50))
        if self.surge > 0:                               # لهب العادم وقت الاندفاعة
            add_glow(surf, r.centerx, r.bottom + 6, 26, (200, 110, 40))
        if night > 40:
            for sx in (0.22, 0.78):
                add_glow(surf, r.x + r.w * sx, r.bottom - 3, 13, (150, 20, 20))


class Racer(Entity):
    """منافس AI في السباق."""
    kind = "racer"

    def __init__(self, name, color, kind, skill, lane, dist):
        w, h = CAR_SIZES[kind]
        super().__init__(lane_center(lane), 0, w, h)
        self.name, self.color, self.model, self.skill = name, color, kind, skill
        self.lane, self.dist = lane, float(dist)
        self.speed, self.vx, self.stun, self.finished = 0.0, 0.0, 0, None

    def draw(self, surf, tick, night):
        r = self.rect
        surf.blit(shadow_surface(r.w, r.h), (r.x - 3, r.y))
        if self.stun > 0 and (tick // 5) % 2 == 0:
            return
        base = car_surface(self.model, self.color, accent_for(self.color), True)
        img = pygame.transform.rotozoom(base, -clamp(self.vx * 1.8, -12, 12), 1.0)
        surf.blit(img, img.get_rect(center=r.center))
        hc = (r.centerx, r.y + int(r.h * 0.5))
        pygame.draw.circle(surf, (20, 20, 26), hc, 8)
        pygame.draw.circle(surf, shade(self.color, 1.25), hc, 7)
        pygame.draw.circle(surf, WHITE, hc, 2)
        if getattr(self, "hot", False):
            add_glow(surf, r.centerx, r.bottom + 6 + (tick // 3) % 3, 24, (200, 110, 40))
        if night > 40:
            for sx in (0.22, 0.78):
                add_glow(surf, r.x + r.w * sx, r.bottom - 3, 13, (150, 20, 20))


class Hazard(Entity):
    """بقعة زيت (تنزلق) أو مخروط (يبطئ)."""

    def __init__(self, kind, lane, y):
        w, h = (56, 36) if kind == "oil" else (LANE_W - 26, 64) if kind == "pad" else (44, 30) if kind == "pothole" else (22, 26)
        super().__init__(lane_center(lane), y, w, h)
        self.kind = kind
        self.used = False

    def update(self, road_speed):
        self.move(0, road_speed * WORLD_K)

    def draw(self, surf):
        r = self.rect
        if self.kind == "pad":                        # لوحة نيترو: أسهم بتتحرك لقدام
            t = pygame.time.get_ticks() // 16
            pygame.draw.rect(surf, (10, 22, 52), r.inflate(6, 6), border_radius=8)
            pygame.draw.rect(surf, (24, 70, 150), r, border_radius=7)
            pygame.draw.rect(surf, (90, 210, 255), r, 2, border_radius=7)
            add_glow(surf, r.centerx, r.centery, 46, (22, 80, 110) if self.used else (30, 120, 160))
            for i in range(3):
                yy = r.bottom - 10 - ((t + i * 18) % 54)
                if r.y + 4 < yy < r.bottom - 6:
                    cx = r.centerx
                    pygame.draw.lines(surf, (200, 245, 255), False,
                                      [(cx - 12, yy + 7), (cx, yy - 5), (cx + 12, yy + 7)], 4)
            return
        if self.kind == "pothole":                    # حفرة: حافة مكسّرة + عمق + شروخ
            cx, cy = r.center
            rim = [(r.x + 3, cy + 2), (r.x + 9, r.y + 6), (cx - 4, r.y + 1), (cx + 8, r.y + 4), (r.right - 4, cy - 4),
                   (r.right - 1, cy + 5), (r.right - 10, r.bottom - 3), (cx, r.bottom - 1), (r.x + 12, r.bottom - 5)]
            pygame.draw.polygon(surf, (30, 30, 34), rim)
            pygame.draw.polygon(surf, (12, 12, 16), [(x + (cx - x) * 0.20, y + (cy - y) * 0.20) for x, y in rim])
            pygame.draw.polygon(surf, (4, 4, 6), [(x + (cx - x) * 0.55, y + (cy - y) * 0.55) for x, y in rim])
            pygame.draw.lines(surf, (92, 92, 100), False, rim[:4], 2)
            for dx, dy in ((-1.0, -0.4), (1.0, -0.5), (0.9, 0.7), (-0.8, 0.8)):
                pygame.draw.line(surf, (34, 34, 38), (cx + dx * r.w * 0.45, cy + dy * r.h * 0.45),
                                 (cx + dx * r.w * 0.68, cy + dy * r.h * 0.85), 1)
            for dx, dy in ((-24, 4), (22, -8), (18, 12), (-14, -14)):
                pygame.draw.circle(surf, (70, 70, 78), (cx + dx, cy + dy), 1)
            return
        if self.kind == "oil":
            pygame.draw.ellipse(surf, (8, 8, 12), r)
            pygame.draw.ellipse(surf, (30, 28, 50), r.inflate(-10, -8))
            pygame.draw.ellipse(surf, (72, 62, 122), pygame.Rect(r.x + 8, r.y + 7, r.w - 28, r.h - 18))
            pygame.draw.ellipse(surf, (46, 100, 120), pygame.Rect(r.x + 22, r.y + 14, r.w - 38, r.h - 26))
            pygame.draw.ellipse(surf, (170, 170, 215), pygame.Rect(r.x + 12, r.y + 9, 9, 4))
        else:
            pygame.draw.ellipse(surf, (0, 0, 0), pygame.Rect(r.x - 1, r.bottom - 7, r.w + 4, 9))
            pygame.draw.rect(surf, (36, 36, 40), (r.x - 2, r.bottom - 6, r.w + 4, 6), border_radius=2)
            pygame.draw.polygon(surf, (235, 110, 20), [(r.centerx, r.y), (r.right - 1, r.bottom - 5),
                                                       (r.x + 1, r.bottom - 5)])
            pygame.draw.polygon(surf, (255, 165, 70), [(r.centerx - 1, r.y + 2), (r.centerx - 4, r.bottom - 6),
                                                       (r.x + 3, r.bottom - 6)])
            pygame.draw.rect(surf, WHITE, (r.x + 5, r.y + 12, r.w - 10, 5))


class Item(Entity):
    """coin / fuel / shield / magnet / heart"""

    def __init__(self, kind, lane, y):
        w, h = (26, 32) if kind == "fuel" else (24, 24)
        super().__init__(lane_center(lane), y, w, h)
        self.kind = kind
        self.t = random.random() * 6

    def update(self, road_speed, target=None):
        self.t += 0.12
        dx = dy = 0.0
        if target and self.kind == "coin":
            vx, vy = target[0] - self.cx, target[1] - (self.y + self.h / 2)
            d = math.hypot(vx, vy)
            if 1 < d < 190:
                dx, dy = vx / d * 8, vy / d * 8
        self.move(dx, road_speed * WORLD_K + dy)

    def badge(self, surf, color, letter):
        cx, cy = self.rect.center
        pulse = 30 + int(3 * math.sin(self.t))
        add_glow(surf, cx, cy, pulse, shade(color, 0.7))
        pygame.draw.circle(surf, shade(color, 0.6), (cx, cy), 14)
        pygame.draw.circle(surf, color, (cx, cy), 12)
        pygame.draw.circle(surf, shade(color, 1.35), (cx - 3, cy - 4), 6)
        pygame.draw.circle(surf, WHITE, (cx, cy), 14, 2)
        img = FONTS["tiny"].render(letter, True, WHITE)
        surf.blit(img, img.get_rect(center=(cx, cy)))

    def draw(self, surf):
        r = self.rect
        cx, cy = r.center
        if self.kind == "coin":
            add_glow(surf, cx, cy, 24, (110, 80, 14))
            w = max(4, int(20 * abs(math.cos(self.t))))
            pygame.draw.ellipse(surf, (190, 120, 10), pygame.Rect(cx - w // 2 - 1, cy - 11, w + 2, 22))
            pygame.draw.ellipse(surf, YELLOW, pygame.Rect(cx - w // 2, cy - 10, w, 20))
            if w > 10:
                pygame.draw.ellipse(surf, (255, 240, 140), pygame.Rect(cx - w // 2 + 3, cy - 7, w - 8, 14), 2)
        elif self.kind == "fuel":
            add_glow(surf, cx, cy, 26, (90, 20, 10))
            pygame.draw.rect(surf, (120, 24, 20), (r.x - 1, r.y - 1, r.w + 2, r.h + 2), border_radius=6)
            pygame.draw.rect(surf, (214, 52, 42), r, border_radius=5)
            pygame.draw.rect(surf, (240, 100, 84), (r.x + 3, r.y + 3, 5, r.h - 8), border_radius=2)
            pygame.draw.rect(surf, (70, 70, 76), (r.x + 4, r.y - 6, 10, 7), border_radius=2)
            pygame.draw.rect(surf, (60, 60, 66), (r.right - 11, r.y - 3, 8, 4), border_radius=2)
            img = FONTS["tiny"].render("F", True, WHITE)
            surf.blit(img, img.get_rect(center=(cx + 1, cy + 2)))
        elif self.kind == "shield":
            self.badge(surf, (50, 130, 230), "S")
        elif self.kind == "magnet":
            self.badge(surf, (200, 60, 150), "M")
        elif self.kind == "double":
            self.badge(surf, (232, 160, 20), "x2")
        elif self.kind == "nitro":
            add_glow(surf, cx, cy, 28, (14, 60, 120))
            pygame.draw.rect(surf, (14, 40, 90), (cx - 9, cy - 13, 18, 27), border_radius=6)
            pygame.draw.rect(surf, (36, 120, 225), (cx - 8, cy - 12, 16, 25), border_radius=5)
            pygame.draw.rect(surf, (110, 190, 255), (cx - 6, cy - 10, 4, 21), border_radius=2)
            pygame.draw.rect(surf, (170, 176, 190), (cx - 4, cy - 17, 8, 6), border_radius=2)
            pygame.draw.polygon(surf, (255, 240, 120), [(cx + 2, cy - 9), (cx - 4, cy + 1), (cx, cy + 1), (cx - 2, cy + 10), (cx + 5, cy - 1), (cx + 1, cy - 1)])
        else:
            add_glow(surf, cx, cy, 26, (120, 20, 50))
            draw_heart(surf, cx, cy, 11, (255, 90, 120))
            draw_heart(surf, cx - 2, cy - 2, 5, (255, 190, 205))


class Particle:
    def __init__(self, x, y, color, vx, vy, life, size=5, mode="glow", grow=0.0):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.color, self.life, self.max, self.size = color, life, life, size
        self.mode, self.grow = mode, grow

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, surf):
        f = self.life / self.max
        if self.mode == "glow":
            add_glow(surf, self.x, self.y, max(3, int(self.size * f * 2.2)), self.color)
        elif self.mode == "smoke":
            r = self.size * (1 + self.grow * (1 - f))
            img = soft_circle(r, self.color, 150 * f)
            surf.blit(img, (int(self.x - r - 1), int(self.y - r - 1)))
        else:
            pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), max(1, int(self.size * f)))


class Decor:
    def __init__(self, x, y, far, side, period):
        self.x, self.y, self.far, self.side, self.period = x, y, far, side, period
        self.theme, self.variant, self.size = 0, 0, 1


# ============================================================ اللعبة

# ============================================================ الصوت (Audio System)
# <AUDIO-BEGIN>
# نظام صوت كامل مولّد بالكود (من غير أي ملفات صوت خارجية):
#   1) إعدادات الصوت            : AUDIO_* + BUS_*         (تحت)
#   2) DSP                      : أدوات توليد الصوت (فلاتر، أظرف، ريفرب...)
#   3) @sound(...) recipes      : وصفة كل مؤثر صوتي (محرك، تصادم، قوائم، ...)
#   4) الموسيقى                 : مقطوعة لكل طور بـ 3 طبقات (stems) بتتغير حسب حماس اللعب
#   5) SoundBank                : بيبني الأصوات تدريجيًا في الخلفية ويحفظها كملفات WAV (كاش) عشان التشغيل التاني يبقى فوري
#   6) Sfx                      : المشغّل: قنوات + أولويات + بَنّ + دَكّنج + مراقبة حالة اللعبة (محرك/كاوتش/شرطة/أشباح/قوائم...)
# أي خطأ في الصوت بيتعزل ومبيوقفش اللعبة (لو الجهاز مفيهوش كارت صوت اللعبة بتشتغل صامتة).
import wave
import zlib
from array import array

AUDIO_ENABLED = True            # False = مفيش mixer بيتفتح خالص (اللعبة صامتة تمامًا)
AUDIO_RATE = 22050              # معدل العيّنات (Hz)
AUDIO_BUFFER = 512              # حجم البفر: أقل = تأخير أقل (ممكن يقطّع على أجهزة ضعيفة، جرّب 1024)
AUDIO_CHANNELS = 56             # عدد قنوات المكسر
AUDIO_CACHE = True              # حفظ الأصوات المولّدة كملفات WAV في مجلد بيانات اللعبة
AUDIO_VERSION = 4               # ارفعه لو غيّرت وصفات الصوت وعايز تمسح الكاش القديم (بيتمسح تلقائي لو الكود اتغيّر)
AUDIO_BUILD_MS = 5.0            # أقصى وقت (ms) في الفريم لتوليد الأصوات في الخلفية
AUDIO_SEED = 8071               # بذرة العشوائية (نفس الصوت دايمًا)

# مستويات الصوت (٪) — القنوات: كل قناة ليها سلايدر في SETTINGS > AUDIO
BUS_ORDER = ("master", "music", "sfx", "engine", "amb", "ui")
BUS_DEFAULT = {"master": 85, "music": 60, "sfx": 90, "engine": 80, "amb": 80, "ui": 80}
BUS_LABEL = {"master": "Master volume", "music": "Music", "sfx": "Sound effects",
             "engine": "Engine", "amb": "Ambience", "ui": "Menu sounds"}
BUS_STEP = 10                   # خطوة السلايدر (٪)

_TAU = math.tau


def bus_pct_ok(v, default):
    """قيمة سلايدر سليمة (0..100) أو الافتراضي."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return default
    return int(max(0, min(100, round(v))))


def clean_volumes(raw):
    """بيرجّع قاموس مستويات صالح (للحفظ والتحميل)."""
    raw = raw if isinstance(raw, dict) else {}
    return {b: bus_pct_ok(raw.get(b), BUS_DEFAULT[b]) for b in BUS_ORDER}


def pct_gain(p):
    """من ٪ للسلايدر لمعامل صوت: منحنى تربيعي (أقرب لإحساس الأذن من الخطي)."""
    p = max(0.0, min(100.0, float(p))) / 100.0
    return p * p


# ============================================================ DSP: أدوات توليد الصوت (قوائم أرقام -1..1)
class DSP:
    """كل الدوال هنا نقية (بدون pygame): بتاخد وترجّع قوائم float. بتتستخدم في وصفات الأصوات."""

    @staticmethod
    def n(sec):
        return max(1, int(sec * AUDIO_RATE))

    @staticmethod
    def noise(n, rng):
        r = rng.random
        return [r() * 2.0 - 1.0 for _ in range(n)]

    @staticmethod
    def lp(x, fc):
        a = 1.0 - math.exp(-_TAU * fc / AUDIO_RATE)
        y, out = 0.0, []
        ap = out.append
        for v in x:
            y += a * (v - y)
            ap(y)
        return out

    @staticmethod
    def hp(x, fc):
        a = 1.0 - math.exp(-_TAU * fc / AUDIO_RATE)
        y, out = 0.0, []
        ap = out.append
        for v in x:
            y += a * (v - y)
            ap(v - y)
        return out

    @staticmethod
    def bp(x, f, q=3.0):
        """Band-pass (Chamberlin SVF). f أقل من R/6 عشان يفضل مستقر."""
        ff = 2.0 * math.sin(math.pi * min(f, AUDIO_RATE / 6.5) / AUDIO_RATE)
        qq = 1.0 / q
        low = band = 0.0
        out = []
        ap = out.append
        for v in x:
            low += ff * band
            high = v - low - qq * band
            band += ff * high
            ap(band)
        return out

    @staticmethod
    def bp_sweep(x, f0, f1, q=3.0):
        """Band-pass بتردد بيتحرك من f0 لـ f1 (للووش والانتقالات)."""
        n = len(x)
        low = band = 0.0
        out = []
        ap = out.append
        lim = AUDIO_RATE / 6.5
        for i, v in enumerate(x):
            f = f0 + (f1 - f0) * i / n
            ff = 2.0 * math.sin(math.pi * min(f, lim) / AUDIO_RATE)
            low += ff * band
            high = v - low - band / q
            band += ff * high
            ap(band)
        return out

    @staticmethod
    def sine(f, n, ph=0.0):
        w = _TAU * f / AUDIO_RATE
        return [math.sin(w * i + ph) for i in range(n)]

    @staticmethod
    def sweep(f0, f1, n, power=1.0):
        """جيب بتردد بينزلق من f0 لـ f1 (power>1: بداية بطيئة)."""
        out, ph = [], 0.0
        k = _TAU / AUDIO_RATE
        ap = out.append
        for i in range(n):
            ph += k * (f0 + (f1 - f0) * (i / n) ** power)
            ap(math.sin(ph))
        return out

    @staticmethod
    def saw(f, n, ph0=0.0):
        k = f / AUDIO_RATE
        return [((i * k + ph0) % 1.0) * 2.0 - 1.0 for i in range(n)]

    @staticmethod
    def square(f, n, pw=0.5):
        k = f / AUDIO_RATE
        return [1.0 if (i * k) % 1.0 < pw else -1.0 for i in range(n)]

    @staticmethod
    def decay(n, tau, atk=0.002):
        """ظرف: أتاك خطي قصير ثم هبوط أُسّي."""
        na = max(1, int(atk * AUDIO_RATE))
        k = 1.0 / (tau * AUDIO_RATE)
        ex = math.exp
        return [min(1.0, (i + 1) / na) * ex(-i * k) for i in range(n)]

    @staticmethod
    def hann(n):
        return [0.5 - 0.5 * math.cos(_TAU * (i + 0.5) / n) for i in range(n)]

    @staticmethod
    def mul(a, b):
        return [p * q for p, q in zip(a, b)]

    @staticmethod
    def scale(x, k):
        return [v * k for v in x]

    @staticmethod
    def fade(x, a_ms=2.0, r_ms=10.0):
        """فيد دخول/خروج (عشان مفيش طقة) - بيعدّل في نفس القائمة."""
        n = len(x)
        na = min(n, max(1, int(a_ms * AUDIO_RATE / 1000.0)))
        nr = min(n, max(1, int(r_ms * AUDIO_RATE / 1000.0)))
        for i in range(na):
            x[i] *= i / na
        for i in range(nr):
            x[n - 1 - i] *= i / nr
        return x

    @staticmethod
    def add(dst, src, pos=0, g=1.0, wrap=False):
        """بيضيف src جوه dst من الموضع pos (wrap=True: اللي يعدّي النهاية يلف للأول - للّوبات)."""
        n, m = len(dst), len(src)
        if m == 0 or n == 0:
            return dst
        if wrap:
            pos %= n
            first = min(m, n - pos)
            dst[pos:pos + first] = [a + b * g for a, b in zip(dst[pos:pos + first], src[:first])]
            rest = m - first
            while rest > 0:
                seg = min(rest, n)
                dst[0:seg] = [a + b * g for a, b in zip(dst[0:seg], src[m - rest:m - rest + seg])]
                rest -= seg
            return dst
        lo, hi = max(0, pos), min(n, pos + m)
        if hi > lo:
            dst[lo:hi] = [a + b * g for a, b in zip(dst[lo:hi], src[lo - pos:hi - pos])]
        return dst

    @staticmethod
    def peak(x):
        return max(max(x), -min(x)) if x else 0.0

    @staticmethod
    def norm(x, pk=0.9):
        m = DSP.peak(x)
        if m < 1e-9:
            return x
        k = pk / m
        return [v * k for v in x]

    @staticmethod
    def sat(x, drive=1.5):
        th = math.tanh
        return [th(drive * v) for v in x]

    @staticmethod
    def loopify(x, fade_n):
        """بيحوّل نويز/صوت عادي للوب بدون طقة: آخره بيتداخل في أوله. الطول الناتج = len(x)-fade_n."""
        n = len(x) - fade_n
        out = x[:n]
        for i in range(fade_n):
            b = i / fade_n
            out[i] = x[i] * b + x[n + i] * (1.0 - b)
        return out

    @staticmethod
    def comb(x, d, fb):
        buf = [0.0] * d
        out = []
        j = 0
        ap = out.append
        for v in x:
            y = buf[j]
            buf[j] = v + y * fb
            ap(y)
            j += 1
            if j == d:
                j = 0
        return out

    @staticmethod
    def space_job(x, mix=0.25, tail=0.35, size=1.0):
        """ريفرب خفيف (4 combs) بنص معدل العيّنات (الذيل أصلاً ناعم). generator: بيدّي فرصة للبناء التدريجي (yield بين كل comb)."""
        x = x + [0.0] * DSP.n(tail)
        if len(x) % 2:
            x.append(0.0)
        h = [(x[i] + x[i + 1]) * 0.5 for i in range(0, len(x), 2)]
        wet = [0.0] * len(h)
        yield
        for ms, fb in ((29.7, 0.72), (37.1, 0.70), (41.1, 0.68), (43.7, 0.66)):
            c = DSP.comb(h, max(2, int(ms * size * AUDIO_RATE / 2000.0)), fb)
            wet = [p + q for p, q in zip(wet, c)]
            yield
        up, prev = [], 0.0
        ap = up.append
        for v in wet:
            ap((prev + v) * 0.5)
            ap(v)
            prev = v
        g = mix * 0.30
        k = 1.0 - mix * 0.35
        return [a * k + b * g for a, b in zip(x, up)]

    @staticmethod
    def space(x, mix=0.25, tail=0.35, size=1.0):
        """نفس space_job لكن مرة واحدة (للأصوات القصيرة)."""
        job = DSP.space_job(x, mix, tail, size)
        try:
            while True:
                next(job)
        except StopIteration as stop:
            return stop.value

    @staticmethod
    def echo(x, delay, fb=0.35, repeats=3):
        d = DSP.n(delay)
        out = x + [0.0] * (d * repeats)
        for r in range(1, repeats + 1):
            DSP.add(out, x, d * r, fb ** r)
        return out

    @staticmethod
    def tone(f, dur, tau=0.18, harm=(1.0, 0.3, 0.1), atk=0.003):
        """نغمة بسيطة بأظرف (للتنبيهات والجينجلز)."""
        n = DSP.n(dur)
        w = _TAU * f / AUDIO_RATE
        out = [0.0] * n
        sn = math.sin
        for h, a in enumerate(harm, 1):
            if f * h >= AUDIO_RATE * 0.45:
                break
            wh = w * h
            out = [o + a * sn(wh * i) for i, o in enumerate(out)]
        env = DSP.decay(n, tau, atk)
        return DSP.fade([o * e for o, e in zip(out, env)], 0.5, 8.0)

    @staticmethod
    def bell(f, dur, ratio=3.5, idx=2.0, tau=0.25):
        """جرس FM: رنّة معدنية."""
        n = DSP.n(dur)
        w, wm = _TAU * f / AUDIO_RATE, _TAU * f * ratio / AUDIO_RATE
        sn, ex = math.sin, math.exp
        k = 1.0 / (tau * AUDIO_RATE)
        out = []
        ap = out.append
        for i in range(n):
            e = ex(-i * k)
            ap(sn(w * i + idx * e * sn(wm * i)) * e)
        return DSP.fade(out, 0.5, 8.0)

    @staticmethod
    def seq(notes, total, tau=0.2, harm=(1.0, 0.3, 0.1), atk=0.003):
        """notes = [(تردد, بداية_ث, مدة_ث, قوة)] بتتجمع في بفر واحد."""
        buf = [0.0] * DSP.n(total)
        for f, t0, dur, g in notes:
            DSP.add(buf, DSP.tone(f, dur, tau, harm, atk), DSP.n(t0), g)
        return buf

    @staticmethod
    def pack(data, pk=0.9):
        """data = قائمة (مونو) أو (L, R). بيرجّع array('h') ستيريو متداخل ومتطبّع على pk."""
        if isinstance(data, tuple):
            left, right = data
        else:
            left = right = data
        m = max(DSP.peak(left), DSP.peak(right), 1e-9)
        k = 32767.0 * pk / m
        n = len(left)
        out = array("h", bytes(4 * n))
        out[0::2] = array("h", [int(v * k) for v in left])
        out[1::2] = out[0::2] if right is left else array("h", [int(v * k) for v in right])
        return out


def midi_hz(n):
    return 440.0 * 2.0 ** ((n - 69) / 12.0)


# ============================================================ وصفات الأصوات (@sound)
# كل وصفة: دالة (rng, v) بترجّع قائمة (مونو) أو (L, R). v = رقم النسخة لو الصوت ليه نسخ متعددة.
#   bus    : قناة المستوى (ui / sfx / engine / amb / music)      prio : أولوية الاستبدال لو القنوات اتملّت (أعلى = أهم)
#   peak   : أعلى ذروة للصوت بعد التطبيع (بيحدد قوته النسبية)    cd   : أقل فاصل (ث) بين تشغيلين لنفس الصوت
#   voices : أقصى عدد نسخ شغّالة مع بعض                          build: ترتيب البناء (0 = القوائم أولًا، 1 = محرك وأصوات اللعب الأساسية، 2 = موسيقى القوائم، 3 = باقي المؤثرات، 4 = باقي الموسيقى)
SOUNDS = {}
FAMILY = {}
D = DSP


def sound(name, bus="sfx", loop=False, peak=0.85, prio=5, cd=0.0, voices=3, build=3, variants=1):
    def deco(fn):
        names = [name] if variants == 1 else [f"{name}{k}" for k in range(variants)]
        for k, nm in enumerate(names):
            SOUNDS[nm] = dict(name=nm, fn=fn, v=k, bus=bus, loop=loop, peak=peak, prio=prio, cd=cd,
                              voices=voices, build=build)
        if variants > 1:
            FAMILY[name] = names
        return fn
    return deco


def _env(x, tau, atk=0.002):
    return D.mul(x, D.decay(len(x), tau, atk))


def _gap(parts, total):
    """بيحط أجزاء [(بداية_ث, قائمة, قوة)] في بفر واحد."""
    buf = [0.0] * D.n(total)
    for t0, x, g in parts:
        D.add(buf, x, D.n(t0), g)
    return buf


# ------------------------------------------------------------ القوائم (UI)
@sound("ui_nav", bus="ui", peak=0.40, prio=2, cd=0.035, voices=2, build=0, variants=2)
def _ui_nav(rng, v):
    n = D.n(0.05)
    f0 = (2100.0, 1750.0)[v]
    return D.fade(_env(D.sweep(f0, f0 * 0.78, n), 0.012, 0.0006), 0.3, 6.0)


@sound("ui_select", bus="ui", peak=0.55, prio=3, cd=0.05, build=0)
def _ui_select(rng, v):
    return D.seq([(784, 0.0, 0.10, 1.0), (1175, 0.055, 0.17, 0.9)], 0.25, 0.07, (1, 0.35, 0.12))


@sound("ui_back", bus="ui", peak=0.50, prio=3, cd=0.05, build=0)
def _ui_back(rng, v):
    return D.seq([(932, 0.0, 0.09, 0.9), (622, 0.05, 0.16, 1.0)], 0.24, 0.07, (1, 0.35, 0.12))


@sound("ui_deny", bus="ui", peak=0.55, prio=4, cd=0.15, voices=1, build=0)
def _ui_deny(rng, v):
    n = D.n(0.07)
    b = D.fade(_env(D.lp(D.square(140, n), 1100.0), 0.06, 0.002), 1.0, 10.0)
    return _gap([(0.0, b, 1.0), (0.105, b, 0.9)], 0.21)


@sound("ui_on", bus="ui", peak=0.50, prio=3, cd=0.05, build=0)
def _ui_on(rng, v):
    return D.seq([(660, 0.0, 0.08, 0.9), (990, 0.06, 0.14, 1.0)], 0.22, 0.06, (1, 0.3, 0.1))


@sound("ui_off", bus="ui", peak=0.50, prio=3, cd=0.05, build=0)
def _ui_off(rng, v):
    return D.seq([(990, 0.0, 0.08, 0.9), (660, 0.06, 0.14, 1.0)], 0.22, 0.06, (1, 0.3, 0.1))


@sound("ui_tab", bus="ui", peak=0.45, prio=2, cd=0.06, voices=2, build=0)
def _ui_tab(rng, v):
    return D.seq([(1400, 0.0, 0.05, 0.9), (1900, 0.04, 0.07, 1.0)], 0.14, 0.03, (1, 0.25))


@sound("ui_swap", bus="ui", peak=0.50, prio=2, cd=0.05, voices=2, build=0, variants=3)
def _ui_swap(rng, v):
    n = D.n(0.12)
    sw = D.bp_sweep(D.noise(n, rng), (700, 2800, 1200)[v], (2600, 900, 3000)[v], 2.5)
    sw = D.mul(sw, D.hann(n))
    tick = D.fade(_env(D.sine((420, 520, 470)[v], D.n(0.05)), 0.02), 0.3, 8)
    return D.fade(_gap([(0.0, D.norm(sw, 0.8), 0.9), (0.0, tick, 0.5)], 0.14), 0.5, 10)


@sound("ui_forward", bus="ui", peak=0.50, prio=2, cd=0.1, voices=1, build=0)
def _ui_forward(rng, v):
    n = D.n(0.26)
    x = D.bp_sweep(D.noise(n, rng), 400.0, 3200.0, 1.8)
    return D.fade(D.mul(D.norm(x, 0.9), D.hann(n)), 4, 30)


@sound("ui_backward", bus="ui", peak=0.45, prio=2, cd=0.1, voices=1, build=0)
def _ui_backward(rng, v):
    n = D.n(0.24)
    x = D.bp_sweep(D.noise(n, rng), 3000.0, 380.0, 1.8)
    return D.fade(D.mul(D.norm(x, 0.9), D.hann(n)), 4, 30)


@sound("ui_start", bus="ui", peak=0.80, prio=6, cd=0.5, voices=1, build=0)
def _ui_start(rng, v):
    n = D.n(0.95)
    rev = D.sat(D.sweep(70.0, 430.0, n, 1.7), 2.0)
    air = D.mul(D.lp(D.noise(n, rng), 1800.0), [math.sin(math.pi * i / n) ** 2 for i in range(n)])
    out = [a * 0.8 + b * 0.5 for a, b in zip(rev, air)]
    out = D.mul(out, [min(1.0, i / (0.05 * AUDIO_RATE)) * (1.0 - (i / n) ** 4) for i in range(n)])
    D.add(out, D.tone(1175, 0.4, 0.15, (1, 0.4, 0.15)), D.n(0.5), 0.55)
    return D.fade(out, 2, 40)


@sound("ui_pause", bus="ui", peak=0.50, prio=4, cd=0.2, voices=1, build=0)
def _ui_pause(rng, v):
    return D.lp(D.seq([(660, 0.0, 0.10, 0.9), (440, 0.07, 0.20, 1.0)], 0.3, 0.09, (1, 0.35, 0.15)), 2600.0)


@sound("ui_resume", bus="ui", peak=0.50, prio=4, cd=0.2, voices=1, build=0)
def _ui_resume(rng, v):
    return D.seq([(440, 0.0, 0.10, 0.9), (740, 0.07, 0.20, 1.0)], 0.3, 0.09, (1, 0.35, 0.15))


@sound("ui_purchase", bus="ui", peak=0.75, prio=6, cd=0.3, voices=1, build=0)
def _ui_purchase(rng, v):
    parts = [(0.0, D.bell(1568, 0.5, 3.5, 1.6, 0.18), 0.8), (0.09, D.bell(2093, 0.7, 3.5, 1.4, 0.26), 0.8)]
    for k in range(7):                                    # فكّة عملات
        t0 = 0.16 + k * 0.045
        burst = D.fade(_env(D.bp(D.noise(D.n(0.05), rng), 5200.0 + 300 * k, 6.0), 0.015, 0.0005), 0.2, 6)
        parts.append((t0, D.norm(burst, 0.8), 0.45))
    return D.space(_gap(parts, 1.0), 0.2, 0.25)


@sound("ui_unlock", bus="ui", peak=0.75, prio=7, cd=0.5, voices=1, build=0)
def _ui_unlock(rng, v):
    return D.space(D.seq([(523, 0.0, 0.3, 0.8), (659, 0.09, 0.3, 0.8), (784, 0.18, 0.3, 0.8), (1046, 0.27, 0.6, 1.0),
                          (1318, 0.27, 0.6, 0.5)], 1.1, 0.22, (1, 0.4, 0.15)), 0.25, 0.3)


@sound("ui_intro", bus="ui", peak=0.70, prio=8, cd=1.0, voices=1, build=0)
def _ui_intro(rng, v):
    n = D.n(1.35)
    pad = [0.0] * n
    for f, g in ((110, 1.0), (165, 0.8), (220, 0.7), (330, 0.45)):
        x = D.sine(f, n)
        pad = [a + b * g for a, b in zip(pad, x)]
    sw = [math.sin(math.pi * min(1.0, i / (0.85 * n))) ** 1.5 for i in range(n)]
    riser = D.mul(D.hp(D.noise(n, rng), 2500.0), [(i / n) ** 2 * 0.5 for i in range(n)])
    out = [a * s * 0.5 + b for a, s, b in zip(pad, sw, riser)]
    D.add(out, D.bell(880, 0.9, 3.0, 1.5, 0.3), D.n(0.62), 0.6)
    D.add(out, D.bell(1320, 0.7, 3.0, 1.2, 0.25), D.n(0.66), 0.35)
    return D.space(D.fade(out, 5, 40), 0.3, 0.45)


@sound("ui_warn", bus="ui", peak=0.50, prio=4, cd=0.4, voices=1, build=0)
def _ui_warn(rng, v):
    b = D.fade(_env(D.lp(D.square(900, D.n(0.08)), 3000.0), 0.08, 0.002), 1, 12)
    return _gap([(0.0, b, 1.0), (0.12, b, 1.0)], 0.22)


# ------------------------------------------------------------ عملات وعناصر
@sound("coin", peak=0.45, prio=3, cd=0.0, voices=4, build=1, variants=5)
def _coin(rng, v):
    f = (1319.0, 1480.0, 1661.0, 1865.0, 2093.0)[v]
    return D.seq([(f, 0.0, 0.10, 0.9), (f * 1.5, 0.055, 0.2, 1.0)], 0.3, 0.07, (1, 0.25, 0.08))


@sound("pickup_fuel", peak=0.70, prio=5, cd=0.2, voices=1, build=1)
def _pickup_fuel(rng, v):
    n = D.n(0.4)
    bub = D.mul(D.bp(D.noise(n, rng), 500.0, 3.0), [0.5 + 0.5 * math.sin(_TAU * 15 * i / AUDIO_RATE) for i in range(n)])
    bub = D.mul(D.norm(bub, 0.8), D.hann(n))
    return D.fade(_gap([(0.0, bub, 0.8), (0.18, D.tone(988, 0.25, 0.1), 0.6), (0.27, D.tone(1319, 0.3, 0.14), 0.7)], 0.6),
                  1, 15)


@sound("pickup_shield", peak=0.70, prio=5, cd=0.2, voices=1, build=1)
def _pickup_shield(rng, v):
    n = D.n(0.7)
    sw = D.mul(D.sweep(300.0, 900.0, n, 1.3), D.hann(n))
    sh = D.mul(D.hp(D.noise(n, rng), 5000.0), D.hann(n))
    out = _gap([(0.0, sw, 0.7), (0.0, sh, 0.12), (0.3, D.bell(1175, 0.5, 2.0, 1.0, 0.3), 0.7)], 0.8)
    return D.fade(out, 2, 30)


@sound("pickup_magnet", peak=0.70, prio=5, cd=0.2, voices=1, build=1)
def _pickup_magnet(rng, v):
    n = D.n(0.35)
    x = D.sat(D.sweep(1800.0, 320.0, n, 0.7), 2.5)
    x = D.mul(x, [0.6 + 0.4 * math.sin(_TAU * 38 * i / AUDIO_RATE) for i in range(n)])
    crack = D.mul(D.hp(D.noise(n, rng), 4000.0), D.decay(n, 0.1))
    return D.fade([a * 0.7 + b * 0.25 for a, b in zip(_env(x, 0.25), crack)], 1, 20)


@sound("pickup_nitro", peak=0.75, prio=5, cd=0.2, voices=1, build=1)
def _pickup_nitro(rng, v):
    n = D.n(0.45)
    w = D.mul(D.norm(D.bp_sweep(D.noise(n, rng), 500.0, 4200.0, 1.6), 0.9), D.hann(n))
    return D.fade(_gap([(0.0, w, 0.8), (0.18, D.bell(1760, 0.5, 3.0, 1.4, 0.25), 0.6),
                        (0.24, D.bell(2349, 0.4, 3.0, 1.2, 0.2), 0.45)], 0.7), 1, 25)


@sound("pickup_double", peak=0.70, prio=5, cd=0.2, voices=1, build=1)
def _pickup_double(rng, v):
    return D.space(_gap([(0.0, D.bell(880, 0.6, 3.5, 1.5, 0.3), 0.8), (0.1, D.bell(1319, 0.6, 3.5, 1.5, 0.3), 0.8),
                         (0.1, D.bell(1760, 0.5, 3.5, 1.2, 0.2), 0.4)], 0.8), 0.2, 0.2)


@sound("pickup_life", peak=0.75, prio=6, cd=0.3, voices=1, build=1)
def _pickup_life(rng, v):
    notes = [(f, 0.07 * k, 0.4, 0.8) for k, f in enumerate((523, 659, 784, 1046, 1318))]
    return D.space(D.seq(notes, 0.9, 0.2, (1, 0.35, 0.12)), 0.25, 0.3)


@sound("shield_down", peak=0.55, prio=4, cd=0.3, voices=1, build=3)
def _shield_down(rng, v):
    n = D.n(0.5)
    return D.fade(_env(D.sweep(900.0, 180.0, n, 0.8), 0.28, 0.003), 1, 40)


@sound("power_warn", peak=0.45, prio=3, cd=0.2, voices=1, build=3)
def _power_warn(rng, v):
    t = D.tone(1200, 0.07, 0.04, (1, 0.2))
    return _gap([(0.0, t, 1.0), (0.1, t, 0.9)], 0.2)


# ------------------------------------------------------------ كومبو ونقط
@sound("tier", peak=0.70, prio=5, cd=0.05, voices=2, build=1, variants=5)
def _tier(rng, v):
    base = (523, 587, 659, 784, 880)[v]
    ratios = (1.0, 1.26, 1.5, 2.0, 2.52, 3.0, 4.0)
    notes = [(base * ratios[k], 0.065 * k, 0.3, 0.8) for k in range(3 + v)]
    out = D.seq(notes, 0.35 + 0.065 * (3 + v), 0.12 + 0.02 * v, (1, 0.4, 0.15))
    return D.space(out, 0.15 + 0.05 * v, 0.2) if v >= 2 else out


@sound("mission", peak=0.75, prio=6, cd=0.3, voices=1, build=1)
def _mission(rng, v):
    notes = [(f, 0.075 * k, 0.28, 0.8) for k, f in enumerate((523, 659, 784, 1046, 1318, 1568))]
    notes += [(1046, 0.5, 0.7, 0.6), (1318, 0.5, 0.7, 0.5), (1568, 0.5, 0.7, 0.45)]
    return D.space(D.seq(notes, 1.3, 0.25, (1, 0.35, 0.12)), 0.25, 0.35)


@sound("whoosh", peak=0.60, prio=3, cd=0.08, voices=3, build=1, variants=3)
def _whoosh(rng, v):
    n = D.n((0.34, 0.42, 0.38)[v])
    f0, f1 = ((500.0, 2600.0), (2800.0, 600.0), (900.0, 1800.0))[v]
    x = D.bp_sweep(D.noise(n, rng), f0, f1, 1.7)
    return D.fade(D.mul(D.norm(x, 0.9), [math.sin(math.pi * i / n) ** 2 for i in range(n)]), 3, 30)


@sound("passby_car", peak=0.42, prio=2, cd=0.07, voices=3, build=1, variants=2)
def _passby_car(rng, v):
    n = D.n(0.65)
    hann = D.hann(n)
    hiss = D.mul(D.lp(D.noise(n, rng), 2400.0 - 700 * v), hann)
    tone = D.mul(D.sat(D.sweep(210.0 + 25 * v, 120.0 + 15 * v, n), 1.6), hann)
    return D.fade([a * 0.9 + b * 0.5 for a, b in zip(hiss, tone)], 5, 60)


@sound("passby_big", peak=0.50, prio=2, cd=0.1, voices=2, build=1)
def _passby_big(rng, v):
    n = D.n(0.9)
    hann = D.hann(n)
    hiss = D.mul(D.lp(D.noise(n, rng), 1100.0), hann)
    tone = D.mul(D.sat(D.sweep(95.0, 55.0, n), 2.0), hann)
    return D.fade([a * 0.9 + b * 0.8 for a, b in zip(hiss, tone)], 8, 80)


@sound("passby_bike", peak=0.40, prio=2, cd=0.07, voices=2, build=1)
def _passby_bike(rng, v):
    n = D.n(0.5)
    saw, ph = [], 0.0
    for i in range(n):                                      # صوت موتور حاد: منشار بتردد بينزل (دوبلر)
        ph += (430.0 - 180.0 * i / n) / AUDIO_RATE
        saw.append((ph % 1.0) * 2.0 - 1.0)
    hiss = D.lp(D.noise(n, rng), 3000.0)
    return D.fade(D.mul([a * 0.55 + b * 0.35 for a, b in zip(D.lp(saw, 2600.0), hiss)], D.hann(n)), 5, 50)


# ------------------------------------------------------------ نيترو وسرعة
@sound("boost", peak=0.85, prio=6, cd=0.15, voices=2, build=1)
def _boost(rng, v):
    n = D.n(0.9)
    flame = D.mul(D.lp(D.noise(n, rng), 2500.0), [min(1.0, i / (0.12 * AUDIO_RATE)) * (1.0 - i / n) ** 0.8 for i in range(n)])
    whine = D.mul(D.sat(D.sweep(180.0, 900.0, n, 1.5), 1.8), [(1.0 - i / n) ** 0.6 for i in range(n)])
    sw = D.mul(D.norm(D.bp_sweep(D.noise(n, rng), 600.0, 3600.0, 1.4), 0.9), D.hann(n))
    return D.fade([a * 0.9 + b * 0.45 + c * 0.4 for a, b, c in zip(flame, whine, sw)], 2, 40)


@sound("nitro_end", peak=0.55, prio=4, cd=0.2, voices=1, build=1)
def _nitro_end(rng, v):
    n = D.n(0.3)
    pop = D.mul(D.lp(D.noise(n, rng), 1800.0), D.decay(n, 0.04, 0.0005))
    ts = D.mul(D.hp(D.noise(n, rng), 3500.0), D.decay(n, 0.1, 0.01))
    thump = _env(D.sweep(120.0, 50.0, n), 0.06)
    return D.fade([a * 0.8 + b * 0.35 + c * 0.6 for a, b, c in zip(pop, ts, thump)], 0.5, 25)


@sound("nitro_empty", peak=0.50, prio=3, cd=0.4, voices=1, build=3)
def _nitro_empty(rng, v):
    n = D.n(0.01)
    click = D.fade(_env(D.noise(n, rng), 0.004, 0.0003), 0.1, 2)
    low = D.tone(180, 0.1, 0.04, (1, 0.4))
    return _gap([(0.0, click, 1.0), (0.09, click, 0.8), (0.0, low, 0.5)], 0.22)


@sound("pad", peak=0.75, prio=5, cd=0.2, voices=1, build=1)
def _pad(rng, v):
    n = D.n(0.45)
    zap = D.mul(D.sat(D.sweep(300.0, 1900.0, n, 2.0), 1.6), D.hann(n))
    sp = D.mul(D.hp(D.noise(n, rng), 4500.0), D.hann(n))
    return D.fade([a * 0.8 + b * 0.25 for a, b in zip(zap, sp)], 2, 35)


@sound("shift", peak=0.45, prio=2, cd=0.15, voices=1, build=1)
def _shift(rng, v):
    n = D.n(0.2)
    pop = D.mul(D.lp(D.noise(n, rng), 3200.0), D.decay(n, 0.035, 0.0005))
    tone = _env(D.sweep(260.0, 170.0, n), 0.06)
    air = D.mul(D.hp(D.noise(n, rng), 3000.0), D.decay(n, 0.07, 0.003))
    return D.fade([a * 0.8 + b * 0.5 + c * 0.2 for a, b, c in zip(pop, tone, air)], 0.5, 30)


@sound("downshift", peak=0.35, prio=1, cd=0.15, voices=1, build=3)
def _downshift(rng, v):
    n = D.n(0.11)
    return D.fade(_env(D.sat(D.sweep(140.0, 220.0, n), 1.5), 0.05), 1, 20)


@sound("bov", peak=0.50, prio=2, cd=0.5, voices=1, build=3)
def _bov(rng, v):
    n = D.n(0.45)
    x = D.hp(D.noise(n, rng), 1800.0)
    flutter = [0.65 + 0.35 * math.sin(_TAU * 28 * i / AUDIO_RATE) for i in range(n)]
    return D.fade(D.mul(D.mul(x, flutter), D.decay(n, 0.16, 0.01)), 3, 60)


@sound("pop", peak=0.45, prio=1, cd=0.12, voices=2, build=3, variants=3)
def _pop(rng, v):
    n = D.n(0.18)
    buf = [0.0] * n
    for k in range(2 + v % 2):
        t0 = D.n(0.045 * k + rng.uniform(0.0, 0.02))
        m = D.n(0.04)
        D.add(buf, D.mul(D.lp(D.noise(m, rng), 2800.0), D.decay(m, 0.012, 0.0004)), t0, 1.0 - 0.25 * k)
    return D.fade(buf, 0.3, 10)


# ------------------------------------------------------------ تصادمات
@sound("bump", peak=0.75, prio=5, cd=0.08, voices=2, build=1, variants=2)
def _bump(rng, v):
    n = D.n(0.26)
    body = _env(D.sweep((120.0, 100.0)[v], 48.0, n), 0.07, 0.001)
    nz = D.mul(D.lp(D.noise(n, rng), 700.0), D.decay(n, 0.04, 0.0005))
    return D.fade([a + b * 0.6 for a, b in zip(body, nz)], 0.3, 25)


@sound("scrape", peak=0.60, prio=4, cd=0.1, voices=2, build=1, variants=2)
def _scrape(rng, v):
    n = D.n((0.32, 0.4)[v])
    gr = D.hp(D.noise(n, rng), 2600.0)
    met = D.mul(D.sine((2100.0, 1850.0)[v], n), [0.5 + 0.5 * math.sin(_TAU * (23 + 9 * v) * i / AUDIO_RATE) for i in range(n)])
    jit = [rng.uniform(0.55, 1.0) for _ in range(n // 220 + 2)]
    env = [jit[i // 220] * (1.0 - i / n) ** 1.3 for i in range(n)]
    return D.fade(D.mul([a * 0.8 + b * 0.3 for a, b in zip(gr, met)], env), 1, 40)


def _boom(rng, f0, f1, dur, tau):
    n = D.n(dur)
    return _env(D.sweep(f0, f1, n, 0.8), tau, 0.002)


@sound("crash", peak=0.90, prio=7, cd=0.1, voices=2, build=1, variants=2)
def _crash(rng, v):
    n = D.n(0.95)
    boom = _boom(rng, 115.0 - 15 * v, 38.0, 0.95, 0.20)
    nz = D.mul(D.lp(D.noise(n, rng), 4200.0), D.decay(n, 0.22, 0.001))
    metal = D.bell((330.0, 295.0)[v], 0.7, 2.76, 1.8, 0.14)
    deb = [0.0] * n
    for _ in range(9):
        t0 = D.n(rng.uniform(0.04, 0.55))
        m = D.n(0.02)
        D.add(deb, D.mul(D.hp(D.noise(m, rng), 2500.0), D.decay(m, 0.006, 0.0003)), t0, rng.uniform(0.3, 0.8))
    out = [a * 0.9 + b * 0.8 + d * 0.35 for a, b, d in zip(boom, nz, deb)]
    D.add(out, metal, 0, 0.35)
    return D.fade(D.sat(out, 1.3), 0.5, 60)


@sound("crash_big", peak=1.0, prio=9, cd=0.3, voices=1, build=1)
def _crash_big(rng, v):
    n = D.n(1.7)
    boom = _boom(rng, 90.0, 28.0, 1.7, 0.45)
    nz = D.mul(D.lp(D.noise(n, rng), 3600.0), D.decay(n, 0.45, 0.001))
    glass = [0.0] * n
    for _ in range(26):
        t0 = D.n(rng.uniform(0.03, 1.1))
        m = D.n(0.05)
        D.add(glass, D.mul(D.bp(D.noise(m, rng), rng.uniform(4500.0, 7500.0), 7.0), D.decay(m, 0.014, 0.0003)),
              t0, rng.uniform(0.3, 0.9))
    yield
    metal = D.bell(262.0, 1.2, 2.76, 2.2, 0.3)
    out = [a + b * 0.9 + g * 0.5 for a, b, g in zip(boom, nz, glass)]
    D.add(out, metal, 0, 0.35)
    D.add(out, D.bell(411.0, 0.8, 3.1, 1.8, 0.2), D.n(0.05), 0.2)
    yield
    return (yield from D.space_job(D.fade(D.sat(out, 1.2), 0.5, 80), 0.2, 0.35))


@sound("cone", peak=0.60, prio=4, cd=0.1, voices=2, build=3)
def _cone(rng, v):
    n = D.n(0.26)
    clack = D.mul(D.bp(D.noise(n, rng), 1300.0, 4.0), D.decay(n, 0.05, 0.0004))
    knock = D.tone(310, 0.18, 0.05, (1, 0.5, 0.2))
    return D.fade(_gap([(0.0, D.norm(clack, 0.9), 0.8), (0.0, knock, 0.5), (0.05, D.tone(240, 0.12, 0.04), 0.3)], 0.26), 0.3, 20)


@sound("pothole", peak=0.65, prio=4, cd=0.15, voices=1, build=3)
def _pothole(rng, v):
    n = D.n(0.45)
    thud = _env(D.sweep(95.0, 42.0, n), 0.09, 0.001)
    return D.fade(_gap([(0.0, thud, 1.0), (0.04, D.bell(260, 0.35, 2.4, 1.2, 0.12), 0.25)], 0.45), 0.3, 40)


@sound("oil_slip", peak=0.60, prio=4, cd=0.4, voices=1, build=3)
def _oil_slip(rng, v):
    n = D.n(0.55)
    sq = D.bp_sweep(D.noise(n, rng), 300.0, 1600.0, 3.0)
    sq = D.mul(sq, [0.5 + 0.5 * math.sin(_TAU * 17 * i / AUDIO_RATE) for i in range(n)])
    sk = D.mul(D.bp(D.noise(n, rng), 2400.0, 8.0), D.hann(n))
    return D.fade([a * 0.8 + b * 0.5 for a, b in zip(D.norm(sq, 0.9), D.norm(sk, 0.9))], 3, 60)


@sound("spun", peak=0.85, prio=7, cd=0.4, voices=1, build=3)
def _spun(rng, v):
    n = D.n(0.6)
    sc = D.mul(D.bp(D.noise(n, rng), 2500.0, 9.0), [math.sin(math.pi * min(1.0, i / n * 1.3)) for i in range(n)])
    thud = _env(D.sweep(110.0, 45.0, D.n(0.3)), 0.09)
    return D.fade(_gap([(0.0, D.norm(sc, 0.9), 0.8), (0.18, thud, 0.9)], 0.65), 2, 50)


@sound("horn", peak=0.55, prio=3, cd=0.2, voices=2, build=1)
def _horn(rng, v):
    n = D.n(0.4)
    x = [math.tanh(2.0 * (math.sin(_TAU * 420 * i / AUDIO_RATE) + math.sin(_TAU * 525 * i / AUDIO_RATE))) for i in range(n)]
    return D.fade(D.mul(x, [min(1.0, i * 0.02) * (1.0 - (i / n) ** 3) for i in range(n)]), 1, 30)


@sound("horn_bike", peak=0.50, prio=3, cd=0.2, voices=2, build=1)
def _horn_bike(rng, v):
    t = D.fade(D.mul(D.lp(D.square(880, D.n(0.1)), 2500.0), D.decay(D.n(0.1), 0.2, 0.002)), 1, 15)
    return _gap([(0.0, t, 1.0), (0.14, t, 1.0)], 0.26)


@sound("smash", peak=0.75, prio=6, cd=0.1, voices=2, build=3)
def _smash(rng, v):
    n = D.n(0.55)
    nz = D.mul(D.lp(D.noise(n, rng), 5000.0), D.decay(n, 0.12, 0.001))
    zap = _env(D.sat(D.sweep(2200.0, 400.0, n, 0.6), 2.0), 0.1)
    boom = _boom(rng, 130.0, 50.0, 0.55, 0.12)
    return D.fade([a * 0.8 + b * 0.4 + c * 0.8 for a, b, c in zip(nz, zap, boom)], 0.5, 40)


@sound("cop_down", peak=0.90, prio=8, cd=0.2, voices=1, build=3)
def _cop_down(rng, v):
    n = D.n(1.1)
    boom = _boom(rng, 100.0, 32.0, 1.1, 0.3)
    nz = D.mul(D.lp(D.noise(n, rng), 3800.0), D.decay(n, 0.3, 0.001))
    sq = D.mul(D.bp(D.noise(D.n(0.09), rng), 1800.0, 4.0), D.decay(D.n(0.09), 0.05, 0.001))
    out = [a + b * 0.8 for a, b in zip(boom, nz)]
    D.add(out, D.norm(sq, 0.8), D.n(0.35), 0.55)
    D.add(out, D.tone(1318, 0.1, 0.06, (1, 0.2)), D.n(0.46), 0.35)
    return D.fade(D.sat(out, 1.2), 0.5, 60)


# ------------------------------------------------------------ تقدّم وتنبيهات
@sound("go", peak=0.80, prio=7, cd=0.5, voices=1, build=1)
def _go(rng, v):
    n = D.n(0.9)
    rev = D.mul(D.sat(D.sweep(85.0, 400.0, n, 1.6), 2.0), [min(1.0, i / 800) * (1.0 - (i / n) ** 3) for i in range(n)])
    out = _gap([(0.0, rev, 0.6), (0.0, D.tone(1046, 0.28, 0.2, (1, 0.4, 0.2)), 0.8), (0.0, D.tone(1568, 0.28, 0.2), 0.35)], 0.9)
    return D.fade(out, 1, 60)


@sound("checkpoint", peak=0.70, prio=6, cd=0.3, voices=1, build=1)
def _checkpoint(rng, v):
    notes = [(784, 0.0, 0.2, 0.8), (1047, 0.07, 0.2, 0.8), (1568, 0.14, 0.5, 1.0), (2093, 0.14, 0.4, 0.3)]
    return D.space(D.seq(notes, 0.8, 0.18, (1, 0.35, 0.12)), 0.18, 0.2)


@sound("final", peak=0.70, prio=6, cd=1.0, voices=1, build=3)
def _final(rng, v):
    a, b = D.tone(1000, 0.1, 0.1, (1, 0.5, 0.25)), D.tone(780, 0.1, 0.1, (1, 0.5, 0.25))
    return _gap([(0.0, a, 1.0), (0.14, b, 1.0), (0.28, a, 1.0), (0.42, D.tone(1250, 0.3, 0.2, (1, 0.5, 0.25)), 1.0)], 0.8)


@sound("levelup", peak=0.70, prio=6, cd=0.5, voices=1, build=3)
def _levelup(rng, v):
    notes = [(f, 0.08 * k, 0.4, 0.8) for k, f in enumerate((440, 554, 659, 880))]
    return D.space(D.seq(notes, 0.9, 0.2, (1, 0.4, 0.15)), 0.2, 0.25)


@sound("level_clear", peak=0.80, prio=8, cd=1.0, voices=1, build=3)
def _level_clear(rng, v):
    notes = [(523, 0.0, 0.25, 0.8), (659, 0.12, 0.25, 0.8), (784, 0.24, 0.25, 0.8), (1046, 0.36, 0.9, 1.0),
             (784, 0.36, 0.9, 0.6), (1318, 0.5, 0.8, 0.6), (1568, 0.62, 0.8, 0.4)]
    dry = D.seq(notes, 1.7, 0.3, (1, 0.4, 0.15))
    yield
    return (yield from D.space_job(dry, 0.3, 0.45))


@sound("grip_warn", peak=0.40, prio=2, cd=1.0, voices=1, build=3)
def _grip_warn(rng, v):
    return D.bell(330, 0.5, 2.0, 0.8, 0.25)


@sound("low_fuel", peak=0.50, prio=3, cd=0.5, voices=1, build=3)
def _low_fuel(rng, v):
    return _gap([(0.0, D.tone(880, 0.1, 0.08, (1, 0.3)), 1.0), (0.14, D.tone(700, 0.14, 0.1, (1, 0.3)), 1.0)], 0.32)


@sound("trial_tick", peak=0.40, prio=2, cd=0.2, voices=1, build=3)
def _trial_tick(rng, v):
    n = D.n(0.05)
    c = D.mul(D.bp(D.noise(n, rng), 3000.0, 6.0), D.decay(n, 0.01, 0.0003))
    return D.fade(_gap([(0.0, D.norm(c, 0.9), 0.8), (0.0, D.tone(1200, 0.05, 0.02, (1,)), 0.4)], 0.06), 0.2, 6)


@sound("trial_urgent", peak=0.55, prio=4, cd=0.15, voices=1, build=3)
def _trial_urgent(rng, v):
    t = D.tone(1500, 0.06, 0.03, (1, 0.3))
    return _gap([(0.0, t, 1.0), (0.09, t, 0.9)], 0.17)


@sound("bust_tick", peak=0.45, prio=3, cd=0.1, voices=1, build=3)
def _bust_tick(rng, v):
    return D.fade(_env(D.lp(D.square(1400, D.n(0.06)), 3500.0), 0.05, 0.001), 0.5, 10)


@sound("dmg_alarm", peak=0.45, prio=3, cd=1.0, voices=1, build=3)
def _dmg_alarm(rng, v):
    t = D.tone(440, 0.12, 0.09, (1, 0.5, 0.2))
    return _gap([(0.0, t, 1.0), (0.17, t, 0.9)], 0.34)


@sound("time_gain", peak=0.60, prio=5, cd=0.3, voices=1, build=3)
def _time_gain(rng, v):
    return D.space(D.seq([(1319, 0.0, 0.2, 0.9), (1760, 0.08, 0.3, 1.0)], 0.5, 0.15, (1, 0.3, 0.1)), 0.15, 0.2)


@sound("time_loss", peak=0.60, prio=5, cd=0.3, voices=1, build=3)
def _time_loss(rng, v):
    n = D.n(0.28)
    return D.fade(_env(D.lp(D.sat(D.sweep(380.0, 200.0, n), 3.0), 1500.0), 0.2), 1, 30)


@sound("pos_lost", peak=0.45, prio=3, cd=0.3, voices=1, build=3)
def _pos_lost(rng, v):
    return D.seq([(500, 0.0, 0.08, 0.9), (380, 0.07, 0.14, 1.0)], 0.24, 0.07, (1, 0.3))


@sound("slowmo_in", peak=0.50, prio=3, cd=0.4, voices=1, build=3)
def _slowmo_in(rng, v):
    n = D.n(0.42)
    x = D.mul(D.sweep(700.0, 110.0, n, 0.7), D.hann(n))
    nz = D.mul(D.lp(D.noise(n, rng), 900.0), D.hann(n))
    return D.fade([a * 0.6 + b * 0.5 for a, b in zip(x, nz)], 5, 60)


@sound("slowmo_out", peak=0.45, prio=3, cd=0.4, voices=1, build=3)
def _slowmo_out(rng, v):
    n = D.n(0.3)
    x = D.mul(D.sweep(150.0, 650.0, n, 1.2), D.hann(n))
    return D.fade(x, 5, 40)


@sound("close_call", peak=0.65, prio=6, cd=0.5, voices=1, build=3)
def _close_call(rng, v):
    out = D.seq([(1175, 0.0, 0.5, 0.8), (1568, 0.08, 0.6, 0.8), (2349, 0.16, 0.6, 0.4)], 1.0, 0.25, (1, 0.3, 0.1))
    return D.space(out, 0.3, 0.35)


@sound("mission_toast", peak=0.4, prio=1, cd=0.5, voices=1, build=3)
def _mission_toast(rng, v):
    return D.tone(1568, 0.12, 0.06, (1, 0.3))


# ------------------------------------------------------------ شرطة
@sound("roadblock", peak=0.75, prio=7, cd=2.0, voices=1, build=3)
def _roadblock(rng, v):
    sq = D.mul(D.bp(D.noise(D.n(0.09), rng), 1800.0, 4.0), D.decay(D.n(0.09), 0.06, 0.001))
    a, b = D.tone(1318, 0.12, 0.1, (1, 0.5, 0.2)), D.tone(988, 0.12, 0.1, (1, 0.5, 0.2))
    return _gap([(0.0, D.norm(sq, 0.8), 0.7), (0.14, a, 0.9), (0.30, b, 0.9), (0.46, a, 0.9), (0.62, b, 0.9)], 0.85)


@sound("busted", peak=0.90, prio=9, cd=1.0, voices=1, build=3)
def _busted(rng, v):
    n = D.n(1.4)
    sirn = D.mul(D.sat(D.sweep(1050.0, 380.0, D.n(0.7), 1.2), 1.5), D.decay(D.n(0.7), 0.4, 0.005))
    slam = D.mul(D.lp(D.noise(D.n(0.5), rng), 2500.0), D.decay(D.n(0.5), 0.1, 0.001))
    thud = _env(D.sweep(100.0, 38.0, D.n(0.8)), 0.2)
    clank = D.bell(520, 0.6, 2.6, 1.8, 0.1)
    out = _gap([(0.0, sirn, 0.6), (0.35, slam, 0.8), (0.35, thud, 1.0), (0.4, clank, 0.4),
                (0.78, D.tone(2200, 0.03, 0.01, (1,)), 0.5), (0.86, D.tone(2200, 0.03, 0.01, (1,)), 0.5)], 1.4)
    return D.space(D.fade(out, 1, 80), 0.15, 0.3)


# ------------------------------------------------------------ أشباح
@sound("heart", peak=0.90, prio=4, cd=0.2, voices=2, build=3)
def _heart(rng, v):
    n = D.n(0.5)
    out = [0.0] * n
    D.add(out, _env(D.sine(46, D.n(0.3)), 0.05, 0.004), 0, 1.0)
    D.add(out, _env(D.sine(40, D.n(0.3)), 0.05, 0.004), D.n(0.17), 0.8)
    return D.fade(out, 2, 40)


@sound("lunge", peak=0.90, prio=8, cd=0.5, voices=1, build=3)
def _lunge(rng, v):
    n = D.n(1.0)
    gr = D.sweep(95.0, 40.0, n, 1.0)
    gr = D.sat([g + 0.5 * math.sin(2.3 * math.asin(max(-1.0, min(1.0, g)))) for g in gr], 1.4)
    nz = D.lp(D.noise(n, rng), 800.0)
    form = D.bp(D.noise(n, rng), 600.0, 6.0)
    out = [a * 1.0 + b * 0.8 + c * 0.35 for a, b, c in zip(gr, nz, D.norm(form, 0.9))]
    return D.fade(_env(out, 0.45, 0.01), 3, 120)


@sound("ghost_warn", peak=0.60, prio=6, cd=2.0, voices=1, build=3)
def _ghost_warn(rng, v):
    n = D.n(1.25)
    nz = D.mul(D.norm(D.bp_sweep(D.noise(n, rng), 300.0, 2600.0, 3.0), 0.9), [(i / n) ** 1.5 for i in range(n)])
    tn = D.mul(D.sweep(210.0, 430.0, n, 1.3), [(i / n) ** 1.8 for i in range(n)])
    return D.fade([a * 0.7 + b * 0.4 for a, b in zip(nz, tn)], 5, 60)


@sound("ghost_static", peak=0.45, prio=3, cd=0.3, voices=1, build=3)
def _ghost_static(rng, v):
    n = D.n(0.35)
    x = D.bp(D.noise(n, rng), 2200.0, 1.2)
    gate = []
    on = True
    while len(gate) < n:
        run = rng.randint(150, 900)
        gate += [1.0 if on else 0.0] * run
        on = not on
    return D.fade(D.mul(D.norm(x, 0.9), gate[:n]), 1, 40)


@sound("taken", peak=0.90, prio=9, cd=2.0, voices=1, build=3)
def _taken(rng, v):
    n = D.n(2.4)
    drop = D.mul(D.sat(D.sweep(230.0, 34.0, n, 0.6), 1.8), [math.sin(math.pi * min(1.0, i / n * 1.1)) ** 0.7 for i in range(n)])
    air = D.mul(D.norm(D.bp_sweep(D.noise(n, rng), 2800.0, 250.0, 2.0), 0.9), [(1.0 - i / n) ** 0.7 for i in range(n)])
    out = [a * 0.9 + b * 0.5 for a, b in zip(drop, air)]
    D.add(out, _env(D.sweep(70.0, 30.0, D.n(0.8)), 0.25), D.n(1.5), 0.9)
    yield
    return (yield from D.space_job(D.fade(out, 5, 120), 0.25, 0.4))


@sound("thunder", peak=0.90, prio=5, cd=1.0, voices=1, build=3, variants=2)
def _thunder(rng, v):
    n = D.n(3.4)
    x = D.noise(n, rng)
    yield
    x = D.lp(x, 380.0 + 120 * v)
    yield
    env = [0.0] * n
    for k in range(6):
        t0 = D.n(0.0 if k == 0 else rng.uniform(0.15, 1.6))
        m = min(n - t0, D.n(rng.uniform(0.7, 1.6)))
        D.add(env, D.decay(m, rng.uniform(0.25, 0.55), 0.03), t0, 1.0 if k == 0 else rng.uniform(0.3, 0.8))
    yield
    rumble = D.sine(38.0 + 5 * v, n)
    return D.fade([(a * 1.0 + r * 0.25) * e for a, r, e in zip(x, rumble, env)], 5, 200)


# ------------------------------------------------------------ نتائج
@sound("win", peak=0.85, prio=9, cd=1.0, voices=1, build=3)
def _win(rng, v):
    notes = [(392, 0.0, 0.3, 0.8), (523, 0.16, 0.3, 0.8), (659, 0.32, 0.3, 0.8), (784, 0.48, 1.0, 1.0),
             (523, 0.48, 1.0, 0.6), (659, 0.48, 1.0, 0.6), (1046, 0.64, 0.9, 0.5)]
    dry = D.seq(notes, 2.0, 0.35, (1, 0.4, 0.18))
    yield
    return (yield from D.space_job(dry, 0.3, 0.5))


@sound("win_small", peak=0.75, prio=9, cd=1.0, voices=1, build=3)
def _win_small(rng, v):
    notes = [(523, 0.0, 0.3, 0.8), (659, 0.14, 0.3, 0.8), (784, 0.28, 0.9, 1.0), (523, 0.28, 0.9, 0.5)]
    return D.space(D.seq(notes, 1.5, 0.3, (1, 0.4, 0.15)), 0.25, 0.4)


@sound("over", peak=0.80, prio=9, cd=1.0, voices=1, build=3)
def _over(rng, v):
    notes = [(392, 0.0, 0.45, 0.9), (330, 0.28, 0.45, 0.9), (262, 0.56, 0.5, 0.9), (196, 0.84, 1.1, 1.0), (98, 0.84, 1.1, 0.5)]
    dry = D.seq(notes, 2.2, 0.4, (1, 0.45, 0.2))
    yield
    return D.lp((yield from D.space_job(dry, 0.3, 0.5)), 3500.0)


@sound("timeup", peak=0.80, prio=9, cd=1.0, voices=1, build=3)
def _timeup(rng, v):
    n = D.n(0.7)
    buz = D.mul(D.lp(D.saw(220, n), 1800.0), D.decay(n, 0.5, 0.004))
    b = D.tone(880, 0.1, 0.08, (1, 0.4))
    return D.fade(_gap([(0.0, buz, 1.0), (0.0, D.tone(110, 0.7, 0.5, (1, 0.5)), 0.7), (0.75, b, 0.7), (0.9, b, 0.7)], 1.1), 1, 60)


@sound("record", peak=0.80, prio=8, cd=1.0, voices=1, build=3)
def _record(rng, v):
    freqs = (784, 988, 1175, 1480, 1760, 1480, 1760, 2349)
    parts = [(0.085 * k, D.bell(f, 0.6, 3.0, 1.3, 0.22), 0.75) for k, f in enumerate(freqs)]
    return D.space(_gap(parts, 1.5), 0.3, 0.45)


@sound("sputter", peak=0.80, prio=7, cd=1.0, voices=1, build=3)
def _sputter(rng, v):
    buf = [0.0] * D.n(1.3)
    t, gap = 0.0, 0.07
    while t < 1.1:
        m = D.n(0.12)
        pulse = D.mul(D.lp(D.sat(D.sweep(110.0, 60.0, m), 2.0), 600.0), D.decay(m, 0.04, 0.002))
        nz = D.mul(D.lp(D.noise(m, rng), 900.0), D.decay(m, 0.03, 0.001))
        D.add(buf, [a + b * 0.5 for a, b in zip(pulse, nz)], D.n(t), 1.0 - t * 0.5)
        t += gap
        gap *= 1.25
    return D.fade(buf, 1, 60)


# ------------------------------------------------------------ لوبات: المحرك (7 طبقات حسب اللفّات)
def _engine_core(rng, f_target, k, n_sec=0.5):
    """طبقة محرك: هارمونكس بتزيد مع اللفّات + رنين عادم + عدم انتظام الاحتراق + نويز السحب. بتقفل لوب بدون طقة
    (عدد دورات صحيح وزوجي في الطول)."""
    N = int(AUDIO_RATE * n_sec)
    c = 2 * max(1, round(f_target * n_sec / 2.0))
    f = c / n_sec
    w = _TAU * c / N
    acc = [0.0] * N
    h, sn = 1, math.sin
    while h <= 16 and h * f < AUDIO_RATE * 0.34:
        amp = h ** -(1.65 - 0.65 * k)
        amp *= 1.0 + 0.9 * math.exp(-(((h * f) - 850.0) / 520.0) ** 2)
        phi = (h * h * 0.37) % _TAU
        wh = w * h
        acc = [a + amp * sn(wh * i + phi) for i, a in enumerate(acc)]
        if h % 3 == 0:
            yield
        h += 1
    am, half = 0.22 + 0.10 * (1.0 - k), w * 0.5
    sig = [a * (1.0 + am * sn(half * i)) for i, a in enumerate(acc)]
    pk = D.peak(sig) or 1.0
    drive = 1.5 + 1.4 * k
    th = math.tanh
    sig = [th(drive * (a / pk) + 0.30 * (a / pk) ** 2) for a in sig]
    mean = sum(sig) / N
    sig = [a - mean for a in sig]
    yield
    sig = D.lp(sig + sig, 800.0 + 2300.0 * k)[N:]         # تنعيم (الفلتر بيستقر في النص التاني فاللوب يفضل مقفول)
    fade_n = 800
    air = D.lp(D.noise(N + fade_n, rng), 700.0 + 3200.0 * k)
    air = D.loopify(air, fade_n)
    ap = D.peak(air) or 1.0
    g = (0.06 + 0.10 * k) / ap
    return [a + b * g for a, b in zip(sig, air)]


@sound("eng", bus="engine", loop=True, peak=0.60, prio=9, build=1, variants=7)
def _eng(rng, v):
    k = v / 6.0
    return (yield from _engine_core(rng, 30.0 + 190.0 * k ** 1.15, k))


@sound("rv", bus="engine", loop=True, peak=0.50, prio=3, build=3, variants=3)
def _rv(rng, v):
    return (yield from _engine_core(rng, (74.0, 88.0, 104.0)[v], (0.45, 0.55, 0.65)[v], 0.5))


@sound("turbo_lo", bus="engine", loop=True, peak=0.40, prio=4, build=1)
def _turbo_lo(rng, v):
    n = AUDIO_RATE
    x = [math.sin(_TAU * 1700 * i / n) + 0.3 * math.sin(_TAU * 3400 * i / n) for i in range(n)]
    breath = D.loopify(D.hp(D.noise(n + 600, rng), 3000.0), 600)
    return [a + 0.25 * b for a, b in zip(x, breath)]


@sound("turbo_hi", bus="engine", loop=True, peak=0.40, prio=4, build=1)
def _turbo_hi(rng, v):
    n = AUDIO_RATE
    x = [math.sin(_TAU * 2900 * i / n) + 0.25 * math.sin(_TAU * 5800 * i / n) for i in range(n)]
    breath = D.loopify(D.hp(D.noise(n + 600, rng), 3500.0), 600)
    return [a + 0.2 * b for a, b in zip(x, breath)]


@sound("nitro_loop", bus="engine", loop=True, peak=0.60, prio=7, build=1)
def _nitro_loop(rng, v):
    n, F = AUDIO_RATE, 1200
    roar = D.lp(D.noise(n + F, rng), 1900.0)
    yield
    roar = D.loopify(roar, F)
    low = [math.tanh(2.0 * (((55.0 * i / n) % 1.0) * 2 - 1 + 0.6 * (((83.0 * i / n) % 1.0) * 2 - 1))) for i in range(n)]
    yield
    flut = [0.75 + 0.25 * math.sin(_TAU * 31 * i / n) for i in range(n)]
    hiss = D.loopify(D.hp(D.noise(n + F, rng), 3500.0), F)
    return [(a * 0.9 + b * 0.35 + c * 0.25) * f for a, b, c, f in zip(roar, low, hiss, flut)]


# ------------------------------------------------------------ لوبات: طريق وكاوتش وطقس
@sound("wind", bus="amb", loop=True, peak=0.55, build=1)
def _wind(rng, v):
    F = 1500
    x = D.noise(D.n(1.5) + F, rng)
    yield
    x = D.hp(D.lp(x, 3800.0), 250.0)
    yield
    return D.loopify(x, F)


@sound("road", bus="amb", loop=True, peak=0.55, build=1)
def _road(rng, v):
    F = 1500
    x = D.noise(D.n(1.5) + F, rng)
    yield
    a = D.lp(x, 230.0)
    b = D.bp(x, 130.0, 1.0)
    yield
    return D.loopify([p * 1.0 + q * 0.5 for p, q in zip(a, b)], F)


@sound("wet", bus="amb", loop=True, peak=0.45, build=1)
def _wet(rng, v):
    F = 1500
    x = D.noise(D.n(1.5) + F, rng)
    yield
    return D.loopify(D.hp(D.lp(x, 8500.0), 2200.0), F)


@sound("rain", bus="amb", loop=True, peak=0.50, build=1)
def _rain(rng, v):
    n, F = D.n(2.0), 1500
    x = D.noise(n + F, rng)
    yield
    bed = D.loopify(D.hp(D.lp(x, 9500.0), 1300.0), F)
    drops = [0.0] * n
    for _ in range(90):
        m = D.n(0.012)
        d = D.mul(D.hp(D.noise(m, rng), 2500.0), D.decay(m, 0.003, 0.0003))
        D.add(drops, d, rng.randrange(n), rng.uniform(0.3, 1.0), wrap=True)
    yield
    return [a + 0.55 * b for a, b in zip(bed, drops)]


@sound("screech", bus="amb", loop=True, peak=0.55, prio=6, build=1)
def _screech(rng, v):
    n, F = AUDIO_RATE, 1200
    core = D.loopify(D.bp(D.noise(n + F, rng), 2300.0, 9.0), F)
    yield
    core = D.norm(core, 0.8)
    tone = [math.sin(_TAU * 1480 * i / n + 3.0 * math.sin(_TAU * 5 * i / n)) for i in range(n)]
    return [a * 0.7 + b * 0.5 for a, b in zip(core, tone)]


@sound("squeal", bus="amb", loop=True, peak=0.45, prio=5, build=1)
def _squeal(rng, v):
    n, F = AUDIO_RATE, 1200
    tone = [math.sin(_TAU * 2650 * i / n + 2.0 * math.sin(_TAU * 3 * i / n)) * (0.75 + 0.25 * math.sin(_TAU * 2 * i / n))
            for i in range(n)]
    nz = D.loopify(D.hp(D.noise(n + F, rng), 3800.0), F)
    return [a * 0.8 + b * 0.25 for a, b in zip(tone, nz)]


@sound("wall", bus="amb", loop=True, peak=0.55, prio=6, build=1)
def _wall(rng, v):
    n, F = D.n(1.2), 1500
    x = D.noise(n + F, rng)
    yield
    a = D.loopify(D.bp(x, 900.0, 1.6), F)
    b = D.loopify(D.hp(x, 3500.0), F)
    cells = 40
    jit = [rng.uniform(0.45, 1.0) for _ in range(cells)]
    jit[-1] = jit[0]
    return [(p * 0.9 + q * 0.3) * jit[min(cells - 1, i * cells // n)] for i, (p, q) in enumerate(zip(a, b))]


@sound("draft", bus="amb", loop=True, peak=0.45, build=3)
def _draft(rng, v):
    n, F = D.n(2.0), 1500
    x = D.loopify(D.bp(D.noise(n + F, rng), 700.0, 0.9), F)
    return [a * (0.7 + 0.3 * math.sin(_TAU * i / n)) for i, a in enumerate(x)]


# ------------------------------------------------------------ لوبات: شرطة
def _siren(freq_fn, secs):
    N = int(secs * AUDIO_RATE)
    phs, ph = [], 0.0
    for k in range(N):
        ph += _TAU * freq_fn(k / N) / AUDIO_RATE
        phs.append(ph)
    kf = round(ph / _TAU) * _TAU / ph                      # تعديل الطور عشان اللوب يقفل على عدد صحيح من الدورات
    return [math.tanh(1.6 * (math.sin(kf * p) + 0.3 * math.sin(2 * kf * p) + 0.12 * math.sin(3 * kf * p))) for p in phs]


@sound("siren_a", bus="amb", loop=True, peak=0.50, prio=7, build=1)
def _siren_a(rng, v):
    return _siren(lambda u: 640 + 420 * (0.5 - 0.5 * math.cos(_TAU * u)), 1.6)


@sound("siren_b", bus="amb", loop=True, peak=0.45, prio=6, build=3)
def _siren_b(rng, v):
    return _siren(lambda u: 760 + 700 * (0.5 - 0.5 * math.cos(_TAU * 3 * u)) ** 0.8, 1.8)


@sound("heli", bus="amb", loop=True, peak=0.55, prio=6, build=3)
def _heli(rng, v):
    n, F = AUDIO_RATE, 900
    out = D.loopify(D.lp(D.noise(n + F, rng), 380.0), F)
    out = [a * 0.25 for a in out]
    m = D.n(0.11)
    chop = D.mul([x + 0.8 * math.sin(_TAU * 85 * j / AUDIO_RATE) for j, x in enumerate(D.lp(D.noise(m, rng), 600.0))],
                 D.decay(m, 0.035, 0.004))
    for k in range(8):
        D.add(out, chop, int(k * n / 8), 1.0, wrap=True)
    whine = [0.07 * math.sin(_TAU * 1250 * i / n) for i in range(n)]
    return [a + b for a, b in zip(out, whine)]


# ------------------------------------------------------------ لوبات: أشباح ووضع القدرات
@sound("drone", bus="amb", loop=True, peak=0.55, prio=6, build=3)
def _drone(rng, v):
    n = D.n(2.0)
    out = [0.0] * n
    for f, g in ((55.0, 1.0), (58.5, 0.9), (82.5, 0.35), (110.0, 0.4), (117.0, 0.3)):
        out = [a + g * math.sin(_TAU * f * i / AUDIO_RATE) for i, a in enumerate(out)]
    return [a * (0.82 + 0.18 * math.sin(_TAU * 0.5 * i / AUDIO_RATE)) for i, a in enumerate(out)]


@sound("whisper", bus="amb", loop=True, peak=0.45, prio=5, build=3)
def _whisper(rng, v):
    n, F = D.n(3.0), 2000
    x = D.noise(n + F, rng)
    yield
    a = D.loopify(D.bp(x, 900.0, 5.0), F)
    b = D.loopify(D.bp(x, 2300.0, 6.0), F)
    cells = 12
    ctl = [rng.uniform(0.1, 1.0) for _ in range(cells)]
    env = [0.0] * n
    for i in range(n):
        u = i * cells / n
        j = int(u)
        fr = u - j
        fr = fr * fr * (3 - 2 * fr)
        env[i] = ctl[j % cells] * (1 - fr) + ctl[(j + 1) % cells] * fr
    return [(p * 0.8 + q * 0.6) * e for p, q, e in zip(a, b, env)]


@sound("shield", bus="amb", loop=True, peak=0.40, prio=3, build=3)
def _shield(rng, v):
    n = D.n(2.0)
    out = [0.0] * n
    for f, g in ((220.0, 1.0), (330.0, 0.6), (440.0, 0.4), (1320.0, 0.15)):
        out = [a + g * math.sin(_TAU * f * i / AUDIO_RATE) for i, a in enumerate(out)]
    return [a * (0.8 + 0.2 * math.sin(_TAU * 4 * i / n * (n / AUDIO_RATE) / 2.0 * 2)) for i, a in enumerate(out)]


@sound("magnet", bus="amb", loop=True, peak=0.40, prio=3, build=3)
def _magnet(rng, v):
    n = AUDIO_RATE
    buzz = D.lp(D.saw(120.0, 2 * n), 2200.0)[n:]          # الفلتر بياخد وقته يستقر (النص التاني) عشان اللوب يقفل صح
    crack = [0.0] * n
    for _ in range(14):
        m = D.n(0.01)
        D.add(crack, D.mul(D.hp(D.noise(m, rng), 3000.0), D.decay(m, 0.002, 0.0002)), rng.randrange(n), rng.uniform(0.4, 1.0), wrap=True)
    return [(a * (0.65 + 0.35 * math.sin(_TAU * 50 * i / n))) * 0.7 + b * 0.5 for i, (a, b) in enumerate(zip(buzz, crack))]


# ============================================================ الموسيقى (مقطوعة لكل طور × 3 طبقات)
# كل مقطوعة = 4 مازورات بتتكرر. الطبقات: low (إيقاع + باص) دايمًا شغّالة / mid (باد + أربيجيو) / high (ليد).
# المشغّل بيطلّع طبقة ويطفّي طبقة حسب حماس اللعب (السرعة، النيترو، الكومبو، الخطر) — بدون ما الإيقاع يتقطّع.
MINOR = (0, 2, 3, 5, 7, 8, 10)
MAJOR = (0, 2, 4, 5, 7, 9, 11)
PHRYG = (0, 1, 3, 5, 7, 8, 10)

TRACKS = {
    # هادية: قوائم واختيار — باد دافي وأربيجيو بطيء
    "menu": dict(bpm=92, root=57, scale=MINOR, prog=(0, 5, 2, 6), chord=(0, 2, 4),
                 drums=dict(k="x.......x.......", s="", h="....x.......x...", o="", c=""), dvol=0.6,
                 bass="x.......o.......", bass_len=6.0, bass_cut=420.0, pad=0.9,
                 arp="0.1.2.1.0.1.2.3.", arp_gain=0.55,
                 lead_rhythm=((0, 5), (6, 3), (10, 6)), lead_rhythm_b=((0, 3), (4, 3), (8, 8)), lead_voice="pluck",
                 lead_range=(5, 11), lead_gain=0.7),
    # كلاسيك: قيادة ثابتة بإيقاع مريح
    "drive": dict(bpm=124, root=57, scale=MINOR, prog=(0, 5, 2, 6), chord=(0, 2, 4),
                  drums=dict(k="x...x...x...x...", s="....x.......x...", h="..x...x...x...x.", o="......x.......x.", c=""),
                  dvol=1.0, bass="x.x.o.x.x.x.o.x.", bass_len=1.6, bass_cut=650.0, pad=0.8,
                  arp="0.1.2.3.2.1.0.1.", arp_gain=0.6,
                  lead_rhythm=((0, 3), (4, 2), (6, 2), (8, 4), (12, 3)), lead_rhythm_b=((0, 2), (3, 3), (8, 2), (10, 2), (12, 4)),
                  lead_voice="saw", lead_range=(7, 13), lead_gain=0.7),
    # شرطة: متوتر، باص نابض على ١٦، ليد بنغمتين متبادلتين زي السرينة
    "police": dict(bpm=140, root=55, scale=PHRYG, prog=(0, 0, 5, 4), chord=(0, 2, 4),
                   drums=dict(k="x..x..x...x.x...", s="....x.......x...", h="x.x.x.x.x.x.x.xx", o="", c="............x..."),
                   dvol=1.0, bass="xxxxxxxxxxxxxxxx", bass_len=0.9, bass_cut=520.0, pad=0.6,
                   arp="0.2.0.2.0.2.0.2.", arp_gain=0.65,
                   lead_rhythm=((0, 2), (2, 2), (4, 2), (6, 2), (8, 2), (10, 2), (12, 2), (14, 2)),
                   lead_rhythm_b=((0, 2), (2, 2), (4, 2), (6, 2), (8, 4), (12, 4)), lead_voice="square",
                   lead_range=(7, 11), lead_gain=0.55, lead_alt=True),
    # سباق: ميجور مبهج وسريع، كيك على كل ربع
    "race": dict(bpm=132, root=57, scale=MAJOR, prog=(0, 4, 5, 3), chord=(0, 2, 4),
                 drums=dict(k="x...x...x...x...", s="....x.......x...", h="x.x.x.x.x.x.x.x.", o="..x...x...x...x.", c="....x.......x..."),
                 dvol=1.0, bass="x.xxo.xxx.xxo.xx", bass_len=1.2, bass_cut=720.0, pad=0.8,
                 arp="0123210301232103", arp_gain=0.55,
                 lead_rhythm=((0, 2), (2, 2), (4, 4), (8, 2), (10, 2), (12, 4)), lead_rhythm_b=((0, 4), (4, 2), (6, 2), (8, 4), (12, 4)),
                 lead_voice="saw", lead_range=(7, 14), lead_gain=0.75),
    # أشباح: مظلم، من غير إيقاع واضح — درون وجرس متباعد
    "ghost": dict(bpm=68, root=52, scale=PHRYG, prog=(0, 1, 0, 4), chord=(0, 1, 4),
                  drums=dict(k="x...............", s="", h="", o="", c=""), dvol=0.5,
                  bass="x...............", bass_len=15.0, bass_cut=240.0, pad=1.0,
                  arp="................", arp_gain=0.0,
                  lead_rhythm=((0, 8), (10, 6)), lead_rhythm_b=((4, 6), (12, 4)), lead_voice="bell",
                  lead_range=(7, 15), lead_gain=0.65),
    # سباق الوقت: سريع ومُلحّ، أربيجيو ١٦ متواصل
    "trial": dict(bpm=150, root=57, scale=MINOR, prog=(0, 6, 5, 6), chord=(0, 2, 4),
                  drums=dict(k="x.x.x.x.x.x.x.x.", s="....x.......x...", h="xxxxxxxxxxxxxxxx", o="", c=""),
                  dvol=0.9, bass="x.xxx.xxx.xxx.xx", bass_len=1.0, bass_cut=600.0, pad=0.6,
                  arp="0123012301230123", arp_gain=0.6,
                  lead_rhythm=((0, 2), (2, 2), (4, 2), (6, 2), (8, 4), (12, 2), (14, 2)), lead_rhythm_b=((0, 3), (3, 3), (6, 2), (8, 3), (11, 3)),
                  lead_voice="square", lead_range=(7, 12), lead_gain=0.55),
}
MUSIC_STEMS = ("low", "mid", "high")
MUSIC_FOR_MODE = {"classic": "drive", "police": "police", "race": "race", "ghost": "ghost", "trial": "trial"}


def _deg(sp, d):
    o, i = divmod(d, 7)
    return sp["root"] + sp["scale"][i] + 12 * o


# ---- أصوات الآلات (كل واحدة بترجّع قائمة قصيرة)
def _v_kick(rng, tune=1.0):
    n, ph, out = D.n(0.30), 0.0, []
    ex, sn = math.exp, math.sin
    for i in range(n):
        t = i / AUDIO_RATE
        ph += _TAU * (45.0 + 115.0 * ex(-t / 0.028)) * tune / AUDIO_RATE
        out.append(sn(ph) * ex(-t / 0.11))
    return D.fade(out, 0.3, 10.0)


def _v_snare(rng):
    n = D.n(0.2)
    nz = D.mul(D.hp(D.noise(n, rng), 1200.0), D.decay(n, 0.07, 0.001))
    tn = D.mul(D.sine(190.0, n), D.decay(n, 0.05, 0.001))
    return D.fade([a * 0.8 + b * 0.6 for a, b in zip(nz, tn)], 0.3, 10.0)


def _v_hat(rng, open_=False):
    n = D.n(0.22 if open_ else 0.05)
    return D.fade(D.mul(D.hp(D.noise(n, rng), 6500.0), D.decay(n, 0.09 if open_ else 0.014, 0.0005)), 0.2, 6.0)


def _v_clap(rng):
    n = D.n(0.16)
    buf = [0.0] * n
    for k in range(3):
        m = D.n(0.03)
        D.add(buf, D.mul(D.bp(D.noise(m, rng), 1500.0, 2.0), D.decay(m, 0.012, 0.0005)), D.n(0.009 * k), 1.0)
    tail = D.mul(D.bp(D.noise(n, rng), 1400.0, 2.0), D.decay(n, 0.06, 0.02))
    return D.fade([a + b * 0.5 for a, b in zip(buf, tail)], 0.3, 10.0)


def _v_bass(f, dur, cut, tau):
    n = D.n(dur)
    s = D.lp(D.saw(f, n), cut)
    sub = D.sine(f, n)
    env = D.decay(n, tau, 0.004)
    return D.fade([(a * 0.8 + b * 0.7) * e for a, b, e in zip(s, sub, env)], 0.5, 8.0)


def _v_pad(freqs, dur):
    """باد: منشارين مفكوكين لكل نغمة، بيتحسب بنص معدل العيّنات (الباد ناعم أصلًا) ثم بيتضاعف — أسرع بمرتين."""
    n2 = D.n(dur) // 2
    acc = [0.0] * n2
    for f in freqs:
        for det, g in ((1.0, 1.0), (1.005, 0.7)):
            acc = [a + g * b for a, b in zip(acc, D.saw(2.0 * f * det, n2))]
    acc = D.lp(acc, 2.0 * 1500.0)
    att, rel = int(0.18 * AUDIO_RATE / 2), int(0.35 * AUDIO_RATE / 2)
    env = [min(1.0, i / att, (n2 - i) / rel) for i in range(n2)]
    half = [a * e for a, e in zip(acc, env)]
    out = []
    ap = out.append
    prev = 0.0
    for x in half:
        ap(0.5 * (prev + x))
        ap(x)
        prev = x
    return out


def _v_pluck(f, dur):
    return D.tone(f, dur, 0.11, (1.0, 0.55, 0.3, 0.15))


def _v_lead(f, dur, kind):
    n = D.n(dur)
    if kind == "bell":
        return D.bell(f, dur, 3.0, 1.4, 0.55)
    if kind == "pluck":
        return D.tone(f, dur, 0.22, (1.0, 0.35, 0.12))
    wave_ = D.saw(f, n) if kind == "saw" else D.square(f, n, 0.5)
    wave2 = D.saw(f * 1.006, n) if kind == "saw" else D.square(f * 0.994, n, 0.35)
    sig = D.lp([a + 0.6 * b for a, b in zip(wave_, wave2)], 2600.0)
    env = [min(1.0, i / 120.0, (n - i) / 400.0) * (0.55 + 0.45 * math.exp(-i / (0.35 * AUDIO_RATE))) for i in range(n)]
    return [a * e for a, e in zip(sig, env)]


def _gen_lead(sp, rng):
    """ليد بيتولّد من قواعد: نغمات الأكورد على الأرباع القوية ونغمات عابرة بين، ضمن مدى محدد."""
    lo, hi = sp["lead_range"]
    cur = (lo + hi) // 2
    notes = []
    for bar in range(4):
        d = sp["prog"][bar]
        tones = {(d + o) % 7 for o in sp["chord"]}
        rhythm = sp["lead_rhythm"] if bar % 2 == 0 else sp["lead_rhythm_b"]
        for k, (st, ln) in enumerate(rhythm):
            if sp.get("lead_alt"):                                   # شرطة: نغمتين بالتبادل (زي السرينة)
                cur = lo if k % 2 == 0 else lo + 2
            elif st % 4 == 0:
                cand = [x for x in range(max(lo, cur - 3), min(hi, cur + 3) + 1) if x % 7 in tones]
                cur = rng.choice(cand) if cand else cur
            else:
                cur = max(lo, min(hi, cur + rng.choice((-1, 1))))
            notes.append((bar * 16 + st, cur, ln))
    return notes


def _dc_free(buf):
    """بيشيل الإزاحة (DC) ويطبّع — الموجات المربّعة بتسيب إزاحة بتاكل من الـ headroom."""
    m = sum(buf) / len(buf)
    return D.norm([v - m for v in buf], 0.85)


def _music_stem(tname, stem):
    sp = TRACKS[tname]
    rng = random.Random(AUDIO_SEED + zlib.crc32(f"{tname}{stem}".encode()))
    spb = 60.0 / sp["bpm"] / 4.0
    N = int(round(64 * spb * AUDIO_RATE))
    at = lambda step: int(round(step * spb * AUDIO_RATE))
    buf = [0.0] * N
    if stem == "low":
        dr = sp["drums"]
        dv = sp["dvol"]
        kick = _v_kick(rng, 0.62 if tname == "ghost" else 1.0)
        snare, hat, ohat, clap = _v_snare(rng), _v_hat(rng), _v_hat(rng, True), _v_clap(rng)
        for bar in range(4):
            for st in range(16):
                p = bar * 16 + st
                if dr["k"][st] == "x":
                    D.add(buf, kick, at(p), 1.0 * dv, wrap=True)
                if dr["s"] and dr["s"][st] == "x":
                    D.add(buf, snare, at(p), 0.65 * dv, wrap=True)
                if dr["h"] and dr["h"][st] == "x":
                    D.add(buf, hat, at(p), (0.22 if st % 4 else 0.3) * dv, wrap=True)
                if dr["o"] and dr["o"][st] == "x":
                    D.add(buf, ohat, at(p), 0.22 * dv, wrap=True)
                if dr["c"] and dr["c"][st] == "x":
                    D.add(buf, clap, at(p), 0.5 * dv, wrap=True)
            root = _deg(sp, sp["prog"][bar]) - 24
            for st, ch in enumerate(sp["bass"]):
                if ch == ".":
                    continue
                note = root + (12 if ch == "o" else 7 if ch == "f" else 0)
                dur = sp["bass_len"] * spb
                D.add(buf, _v_bass(midi_hz(note), dur, sp["bass_cut"], max(0.05, dur * 0.7)), at(bar * 16 + st), 0.8, wrap=True)
            yield
        return _dc_free(buf)
    if stem == "mid":
        for bar in range(4):
            d = sp["prog"][bar]
            freqs = [midi_hz(_deg(sp, d + o)) for o in sp["chord"]]
            D.add(buf, _v_pad(freqs, 16 * spb + 0.5), at(bar * 16), 0.5 * sp["pad"], wrap=True)
            yield
            if sp["arp_gain"] > 0:
                for st, ch in enumerate(sp["arp"]):
                    if ch == ".":
                        continue
                    note = _deg(sp, d + (0, 2, 4, 7)[int(ch)]) + 12
                    D.add(buf, _v_pluck(midi_hz(note), spb * 2.2), at(bar * 16 + st), sp["arp_gain"] * 0.55, wrap=True)
                yield
        buf = _dc_free(buf)
        return (buf, buf[-13:] + buf[:-13])
    # high
    for k, (st, d, ln) in enumerate(_gen_lead(sp, rng)):
        f = midi_hz(_deg(sp, d) + 12)
        D.add(buf, _v_lead(f, ln * spb + 0.1, sp["lead_voice"]), at(st), sp["lead_gain"], wrap=True)
        if k % 2 == 1:
            yield
    buf = _dc_free(buf)
    return (buf, buf[-23:] + buf[:-23])


def _register_music():
    for tn in TRACKS:
        for stem in MUSIC_STEMS:
            nm = f"m_{tn}_{stem}"
            SOUNDS[nm] = dict(name=nm, fn=(lambda rng, v, _t=tn, _s=stem: _music_stem(_t, _s)), v=0, bus="music",
                              loop=True, peak=0.85, prio=5, cd=0.0, voices=1, build=2 if tn == "menu" else 4)


_register_music()


# ============================================================ SoundBank: بناء الأصوات تدريجيًا + كاش WAV
def _wrap_job(res):
    """بيحوّل نتيجة الوصفة (قائمة جاهزة أو generator) لـ generator موحّد بيرجّع القائمة في الآخر."""
    if hasattr(res, "send"):
        return (yield from res)
    return res


def _pack_job(data, pk):
    """تحويل لـ int16 ستيريو على دفعات (عشان مفيش فريم يوقف)."""
    left, right = data if isinstance(data, tuple) else (data, data)
    m = max(DSP.peak(left), DSP.peak(right), 1e-9)
    k = 32767.0 * pk / m
    n = len(left)
    out = array("h", bytes(4 * n))
    step = 20000
    for a in range(0, n, step):
        b = min(n, a + step)
        seg = array("h", [int(v * k) for v in left[a:b]])
        out[2 * a:2 * b:2] = seg
        out[2 * a + 1:2 * b:2] = seg if right is left else array("h", [int(v * k) for v in right[a:b]])
        yield
    return out


class SoundBank:
    """بيبني كل الأصوات المعرّفة بـ @sound على دفعات صغيرة (AUDIO_BUILD_MS لكل فريم) من غير ما يعلّق اللعبة،
    وبيحفظها WAV في مجلد الكاش؛ التشغيل التالي بيحمّلها مباشرة (أسرع بكتير). تغيير كود الصوت بيمسح الكاش تلقائي."""

    def __init__(self, mixer, cache_dir=None):
        self.mixer = mixer
        self.ready = {}                       # الاسم -> pygame.mixer.Sound
        self.failed = set()
        self.queue = sorted(SOUNDS, key=lambda nm: (SOUNDS[nm]["build"], nm))
        self.job = None                       # (الاسم, generator)
        self.stats = {"built": 0, "cached": 0, "ms": 0.0}
        self.cache_dir = None
        if AUDIO_CACHE and cache_dir:
            self._init_cache(cache_dir)

    # ---------- الكاش
    @staticmethod
    def source_stamp():
        """بصمة كود الصوت: لو عدّلت أي حاجة هنا الكاش القديم بيتجاهل."""
        crc = 0
        try:
            with open(__file__, "r", encoding="utf-8") as fh:
                src = fh.read()
            a, b = src.find("# <AUDIO" + "-BEGIN>"), src.find("# <AUDIO" + "-END>")
            if a >= 0 and b > a:
                crc = zlib.crc32(src[a:b].encode("utf-8"))
        except Exception:
            crc = 0
        return f"{AUDIO_VERSION}-{AUDIO_RATE}-{crc:08x}"

    def _init_cache(self, folder):
        try:
            os.makedirs(folder, exist_ok=True)
            stamp, sp = self.source_stamp(), os.path.join(folder, "stamp.txt")
            old = ""
            try:
                with open(sp, "r", encoding="utf-8") as fh:
                    old = fh.read().strip()
            except OSError:
                pass
            if old != stamp:                                  # كود/نسخة مختلفة: امسح ملفات الكاش القديمة
                for fn in os.listdir(folder):
                    if fn.endswith(".wav") or fn.endswith(".tmp"):
                        try:
                            os.remove(os.path.join(folder, fn))
                        except OSError:
                            pass
                with open(sp, "w", encoding="utf-8") as fh:
                    fh.write(stamp)
            self.cache_dir = folder
        except Exception:
            self.cache_dir = None

    def _path(self, name):
        return os.path.join(self.cache_dir, name + ".wav")

    def _load_cached(self, name):
        if not self.cache_dir:
            return None
        p = self._path(name)
        try:
            if os.path.getsize(p) < 100:
                return None
            return self.mixer.Sound(p)
        except Exception:
            return None

    def _save_cached(self, name, arr):
        if not self.cache_dir:
            return
        p = self._path(name)
        try:
            data = array("h", arr)
            if sys.byteorder == "big":
                data.byteswap()
            with wave.open(p + ".tmp", "wb") as wf:
                wf.setnchannels(2)
                wf.setsampwidth(2)
                wf.setframerate(AUDIO_RATE)
                wf.writeframes(data.tobytes())
            os.replace(p + ".tmp", p)
        except Exception:
            pass                                              # الكاش اختياري: لو فشل الكتابة اللعبة تكمّل عادي

    # ---------- البناء
    def _job_gen(self, name):
        meta = SOUNDS[name]
        rng = random.Random(AUDIO_SEED + zlib.crc32(name.encode()))
        data = yield from _wrap_job(meta["fn"](rng, meta["v"]))
        arr = yield from _pack_job(data, meta["peak"])
        return arr

    def want(self, *names):
        """بيقدّم الأصوات دي في طابور البناء."""
        for nm in reversed(names):
            if nm in self.ready or nm in self.failed or nm not in SOUNDS:
                continue
            if self.job and self.job[0] == nm:
                continue
            if nm in self.queue:
                self.queue.remove(nm)
            self.queue.insert(0, nm)

    def get(self, name):
        return self.ready.get(name)

    @property
    def done(self):
        return not self.queue and self.job is None

    def progress(self):
        total = len(SOUNDS)
        return min(1.0, (len(self.ready) + len(self.failed)) / max(1, total))

    def pump(self, ms):
        """بيشتغل لحد ms مللي ثانية. بيرجّع عدد الأصوات اللي خلصت."""
        t0 = _time.perf_counter()
        end = t0 + ms / 1000.0
        done = 0
        while True:
            if self.job is None:
                if not self.queue:
                    break
                name = self.queue.pop(0)
                if name in self.ready:
                    continue
                snd = self._load_cached(name)
                if snd is not None:
                    self.ready[name] = snd
                    self.stats["cached"] += 1
                    done += 1
                else:
                    self.job = (name, self._job_gen(name))
            else:
                name, gen = self.job
                try:
                    next(gen)
                except StopIteration as stop:
                    self.job = None
                    try:
                        self.ready[name] = self.mixer.Sound(buffer=stop.value.tobytes())
                        self._save_cached(name, stop.value)
                        self.stats["built"] += 1
                        done += 1
                    except Exception:
                        self.failed.add(name)
                except Exception:
                    self.job = None
                    self.failed.add(name)
            if _time.perf_counter() >= end:
                break
        self.stats["ms"] += (_time.perf_counter() - t0) * 1000.0
        return done

    def finish(self, limit_s=60.0):
        """بيكمّل كل البناء فورًا (للاختبار أو لو محتاج الأصوات كلها دلوقتي)."""
        t0 = _time.perf_counter()
        while not self.done and _time.perf_counter() - t0 < limit_s:
            self.pump(50.0)


# ============================================================ الأحداث والقواعد
# حدث: (صوت, قوة, دَكّنج موسيقى, دَكّنج محرك/أجواء, مدة الدَكّنج ث)
EVENTS = {
    "crash": ("crash", 0.95, 0.35, 0.30, 0.45), "crash_big": ("crash_big", 1.0, 0.65, 0.55, 1.1),
    "bump": ("bump", 0.85, 0.15, 0.10, 0.25), "bump_soft": ("bump", 0.55, 0, 0, 0),
    "scrape": ("scrape", 0.70, 0, 0, 0), "cone": ("cone", 0.80, 0.10, 0, 0.20), "pothole": ("pothole", 0.80, 0.10, 0, 0.20),
    "oil": ("oil_slip", 0.80, 0, 0, 0), "spun": ("spun", 0.90, 0.30, 0.20, 0.50), "smash": ("smash", 0.85, 0.15, 0.10, 0.25),
    "near_miss": ("whoosh", 0.70, 0, 0, 0), "overtake": ("whoosh", 0.60, 0, 0, 0), "repelled": ("whoosh", 0.90, 0, 0, 0),
    "slingshot": ("boost", 0.70, 0, 0, 0), "boost": ("boost", 0.85, 0, 0, 0), "pad": ("pad", 0.85, 0, 0, 0),
    "horn": ("horn", 0.70, 0, 0, 0), "horn_bike": ("horn_bike", 0.65, 0, 0, 0),
    "dodged": ("tier2", 0.80, 0, 0, 0), "relief": ("close_call", 0.80, 0.20, 0, 0.50),
    "close_call": ("close_call", 0.90, 0.30, 0, 0.60), "cop_down": ("cop_down", 0.90, 0.35, 0.25, 0.60),
    "p_fuel": ("pickup_fuel", 0.85, 0, 0, 0), "p_shield": ("pickup_shield", 0.85, 0, 0, 0),
    "p_magnet": ("pickup_magnet", 0.85, 0, 0, 0), "p_nitro": ("pickup_nitro", 0.85, 0, 0, 0),
    "p_double": ("pickup_double", 0.85, 0, 0, 0), "p_life": ("pickup_life", 0.90, 0.20, 0, 0.60),
    "drift_end": ("tier0", 0.40, 0, 0, 0), "grip_warn": ("grip_warn", 0.80, 0, 0, 0), "grip_back": ("grip_warn", 0.40, 0, 0, 0),
    "time_gain": ("time_gain", 0.70, 0, 0, 0), "time_loss": ("time_loss", 0.80, 0.10, 0, 0.20), "pos_lost": ("pos_lost", 0.70, 0, 0, 0),
    "mission": ("mission", 0.90, 0.30, 0, 0.80), "roadblock": ("roadblock", 0.90, 0.20, 0, 0.80),
    "checkpoint": ("checkpoint", 0.85, 0.20, 0, 0.50), "final": ("final", 0.85, 0.15, 0, 0.60),
    "levelup": ("levelup", 0.85, 0.20, 0, 0.60), "level_clear": ("level_clear", 0.90, 0.40, 0, 1.40),
    "go": ("go", 0.90, 0.20, 0, 0.60), "lunge": ("lunge", 0.95, 0.30, 0.2, 0.70), "heart": ("heart", 0.90, 0, 0, 0),
}

# نص الـ popup -> (حدث, وسيط). أول قاعدة تنطبق. (بتتنفّذ حتى لو كتابة الأحداث على الشاشة مقفولة)
POPUP_RULES = (
    ("UNSTOPPABLE", "tier", 4), ("LEGENDARY", "tier", 3), ("INSANE", "tier", 2), ("GREAT", "tier", 1), ("NICE", "tier", 0),
    ("NEAR MISS", "near_miss", 0), ("OVERTAKE", "overtake", 0), ("REPELLED", "repelled", 0), ("SLINGSHOT", "slingshot", 0),
    ("BOOST", "pad", 0), ("CHAIN LOST", "bump_soft", 0), ("SCRAPE", "scrape", 0), ("BUMP", "bump", 0), ("SLIP", "oil", 0),
    ("SPUN", "spun", 0), ("PIT DODGED", "dodged", 0), ("PIT!", "horn", 0), ("BEEP", "horn", 0), ("PIP", "horn_bike", 0),
    ("COP DOWN", "cop_down", 0), ("SURVIVED", "relief", 0), ("CALL", "close_call", 0), ("SAVED", "close_call", 0),
    ("+FUEL", "p_fuel", 0), ("SHIELD", "p_shield", 0), ("MAGNET", "p_magnet", 0), ("NITRO", "p_nitro", 0),
    ("x2", "p_double", 0), ("+1 LIFE", "p_life", 0), ("DRIFT +", "drift_end", 0), ("ICY", "grip_warn", 0),
    ("WET ROAD", "grip_warn", 0), ("GRIP BACK", "grip_back", 0),
)
_RE_TIME_LOSS = re.compile(r"^-[\d.]+s$")
_RE_TIME_GAIN = re.compile(r"^\+[\d.]+s$")
_RE_POS = re.compile(r"^P\d$")

UI_NAMES = {"nav": "ui_nav", "select": "ui_select", "back": "ui_back", "deny": "ui_deny", "on": "ui_on", "off": "ui_off",
            "tab": "ui_tab", "swap": "ui_swap", "forward": "ui_forward", "backward": "ui_backward", "start": "ui_start",
            "pause": "ui_pause", "resume": "ui_resume", "purchase": "ui_purchase", "unlock": "ui_unlock",
            "intro": "ui_intro", "warn": "ui_warn"}
PLAY_STATES = ("play", "pause", "gameover")
IMPACT = {"scrape": 0, "bump_soft": 0, "bump": 1, "pothole": 1, "cone": 1, "crash": 2, "spun": 2, "smash": 2, "cop_down": 2, "crash_big": 3}
LIMIT = 0.92          # أقصى مستوى متوقّع للميكس (الليميتر بيخفّض كل حاجة بنعومة لو الدمج عدّى ده)
UI_SIG_ATTRS = ("focus", "mode_i", "lv_cur", "sel_driver", "sel_car", "sel_paint", "set_row")
UI_SWAP_ATTRS = ("sel_driver", "sel_car", "sel_paint")
# (صعود, هبوط) بالثانية^-1 لسرعة تغيّر مستوى اللوبات
LOOP_RATES = {"eng": (16.0, 12.0), "rv": (8.0, 8.0), "turbo": (10.0, 14.0), "nitro_loop": (22.0, 9.0), "screech": (20.0, 12.0),
              "squeal": (20.0, 12.0), "wall": (30.0, 14.0), "siren": (7.0, 5.0), "heli": (5.0, 4.0), "drone": (3.0, 2.0),
              "whisper": (4.0, 3.0), "shield": (10.0, 8.0), "magnet": (10.0, 8.0), "rain": (3.0, 2.0)}
MUSIC_STEM_GAIN = (1.0, 0.80, 0.72)
MUSIC_XFADE_IN, MUSIC_XFADE_OUT = 1.1, 0.9


def _smooth(x, a, b):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3.0 - 2.0 * t)


class _Loop:
    __slots__ = ("name", "ch", "bus", "cur", "tgt", "pan", "playing", "idle", "vl", "vr", "bl", "br", "pk", "rise", "fall")

    def __init__(self, name, ch, bus):
        self.name, self.ch, self.bus = name, ch, bus
        self.cur = self.tgt = self.pan = 0.0
        self.playing, self.idle, self.vl, self.vr, self.bl, self.br = False, 0.0, -1.0, -1.0, 0.0, 0.0
        self.pk = SOUNDS[name]["peak"]
        key = "eng" if name.startswith("eng") else "rv" if name.startswith("rv") else "turbo" if name.startswith("turbo") \
            else "siren" if name.startswith("siren") else name
        self.rise, self.fall = LOOP_RATES.get(key, (10.0, 7.0))


class _Slot:
    """مقطوعة شغّالة (3 قنوات = 3 طبقات)."""
    __slots__ = ("track", "chs", "fade", "lv", "playing", "target")

    def __init__(self, chs):
        self.chs, self.track, self.fade, self.lv, self.playing, self.target = chs, None, 0.0, [0.0, 0.0, 0.0], False, 0.0


class Sfx:
    """مشغّل الصوت الرئيسي. اللعبة بتتعامل معاه من خلال:
         update(g)                 كل فريم (بيراقب حالة اللعبة: محرك، كاوتش، شرطة، أشباح، قوائم، موسيقى...)
         play(name, vol, pan)      صوت لحظي      event(name, pan)  حدث بمعنى (crash, near_miss, ...)     popup(text, pan)
         coin() / passby(...) / result(...) / ui("select")      set_vol(bus, %) / set_enabled(bool) / toggle()
       أي استثناء جوه الصوت بيتعزل: بعد 8 أخطاء متتالية الصوت بيتقفل لوحده واللعبة تكمّل."""

    def __init__(self, save=None):
        self.save = save if isinstance(save, dict) else {}
        self.save["vol"] = clean_volumes(self.save.get("vol"))
        self.save.setdefault("sound", True)
        self.vol = self.save["vol"]
        self.ok, self.status, self.err, self.fail = False, "off", None, 0
        self.bank, self.mixer = None, None
        self.loops, self.pool, self.pinfo, self.slots = {}, [], [], []
        self.active, self.last, self.later = {}, {}, []
        self.duck, self.duck_rate = {"music": 0.0, "engine": 0.0, "amb": 0.0}, {"music": 0.0, "engine": 0.0, "amb": 0.0}
        self.rng = random.Random(AUDIO_SEED)
        self.t_last = _time.monotonic()
        self.st, self.sig, self.vsig, self.P = None, None, None, {}
        self.coin_n, self.coin_t, self.last_variant = 0, -9.0, {}
        self.t_fuel = self.t_dmg = self.t_bust = 0.0
        self.eng_prev = self.amb_prev = 0.0
        self.intro_pending = True
        self.hold_until = 0.0
        self.inten = 0.3
        self.en_prev = True
        self.nplay = 0
        self.imp_t, self.imp_lv, self.imp_ch = -9.0, -1, None
        self.lim_k, self.lim_applied, self.music_est = 1.0, 1.0, 0.0
        self.pbase, self.pidx = [], {}
        if not AUDIO_ENABLED:
            self.status = "disabled in code (AUDIO_ENABLED=False)"
            return
        try:
            self._init_mixer()
        except Exception as ex:                                   # مفيش كارت صوت / درايفر: اللعبة تكمّل صامتة
            self.ok, self.err = False, repr(ex)
            self.status = "audio unavailable: " + str(ex)

    # ---------------------------------------------------------- تهيئة
    def _init_mixer(self):
        mx = pygame.mixer
        if mx.get_init():
            mx.quit()
        try:
            mx.init(AUDIO_RATE, -16, 2, AUDIO_BUFFER, allowedchanges=0)
        except TypeError:
            mx.init(AUDIO_RATE, -16, 2, AUDIO_BUFFER)
        got = mx.get_init()
        if not got or got[0] != AUDIO_RATE or got[2] != 2 or abs(got[1]) != 16:
            raise RuntimeError(f"mixer format mismatch {got}")
        mx.set_num_channels(AUDIO_CHANNELS)
        self.mixer = mx
        loop_names = [n for n, m in SOUNDS.items() if m["loop"] and m["bus"] != "music"]
        need = len(loop_names) + 6 + 8
        if AUDIO_CHANNELS < need:
            raise RuntimeError("AUDIO_CHANNELS too small")
        for i, nm in enumerate(loop_names):
            self.loops[nm] = _Loop(nm, mx.Channel(i), SOUNDS[nm]["bus"])
        base = len(loop_names)
        self.slots = [_Slot([mx.Channel(base + k) for k in range(3)]), _Slot([mx.Channel(base + 3 + k) for k in range(3)])]
        self.act = 0
        self.pool = [mx.Channel(i) for i in range(base + 6, AUDIO_CHANNELS)]
        self.pinfo = [(0, "", 0.0)] * len(self.pool)
        self.pbase = [None] * len(self.pool)
        self.pidx = {id(c): i for i, c in enumerate(self.pool)}
        folder = None
        ud = globals().get("_USER_DIR")
        if ud:
            folder = os.path.join(ud, "audio_cache")
        self.bank = SoundBank(mx, folder)
        self.ok = True
        self.status = f"OK {AUDIO_RATE}Hz stereo, {len(self.loops)} loops, {len(self.pool)} voices"

    def _disable(self, why):
        self.ok = False
        self.status = "audio stopped: " + why
        try:
            self.mixer.stop()
        except Exception:
            pass

    # ---------------------------------------------------------- إعدادات
    @property
    def enabled(self):
        return bool(self.save.get("sound", True))

    def gain(self, bus):
        if not (self.ok and self.enabled):
            return 0.0
        g = pct_gain(self.vol["master"])
        return g if bus == "master" else g * pct_gain(self.vol.get(bus, 100))

    def set_enabled(self, flag, preview=True):
        flag = bool(flag)
        was = self.enabled
        self.save["sound"] = flag
        if flag and not was and preview:
            self.play("ui_on", 0.9)

    def toggle(self):
        self.set_enabled(not self.enabled)
        return self.enabled

    def set_vol(self, bus, pct, preview=True):
        if bus not in self.vol:
            return
        self.vol[bus] = bus_pct_ok(pct, self.vol[bus])
        if preview:
            self.preview(bus)

    def adjust_vol(self, bus, step, preview=True):
        self.set_vol(bus, self.vol.get(bus, 0) + step, preview)
        return self.vol.get(bus, 0)

    def preview(self, bus):
        if bus in ("master", "sfx"):
            self.play("coin2", 0.9)
        elif bus == "ui":
            self.play("ui_select", 1.0)
        elif bus == "engine":
            self.eng_prev = 0.9
        elif bus == "amb":
            self.amb_prev = 1.0

    def test_sound(self):
        """بيشغّل سلسلة قصيرة (محرك + عملة + ووش + تصادم) عشان تسمع التوازن."""
        self.eng_prev = 1.2
        for i, (nm, d) in enumerate((("coin1", 0.1), ("whoosh", 0.55), ("pickup_nitro", 1.0), ("crash", 1.6))):
            self.play(nm, 0.9, 0.0, delay=d)

    # ---------------------------------------------------------- تشغيل لحظي
    def _pick(self, name):
        name = {"thud": "bump", "pickup": "pickup_nitro", "siren": "siren_a"}.get(name, name)
        fam = FAMILY.get(name)
        if fam:                                                   # نسخة عشوائية غير اللي اتشغلت آخر مرة
            last = self.last_variant.get(name)
            pick = self.rng.choice([x for x in fam if x != last] or fam)
            self.last_variant[name] = pick
            name = pick
        return name

    def _alloc(self, meta, name, now):
        act = self.active.setdefault(name, [])
        act[:] = [c for c in act if c.get_busy()]
        if len(act) >= meta["voices"]:
            old = act.pop(0)
            old.stop()
            return old
        for i, ch in enumerate(self.pool):
            if not ch.get_busy():
                self.pinfo[i] = (meta["prio"], name, now)
                return ch
        best, bi = None, -1
        for i, (pr, nm, t0) in enumerate(self.pinfo):
            if pr <= meta["prio"] and (best is None or (pr, t0) < (best[0], best[2])):
                best, bi = (pr, nm, t0), i
        if bi < 0:
            return None
        self.pinfo[bi] = (meta["prio"], name, now)
        self.pool[bi].stop()
        return self.pool[bi]

    def play(self, name, vol=1.0, pan=0.0, delay=0.0):
        """بيشغّل صوت لحظي. name ممكن يبقى اسم عائلة (coin, whoosh, tier...) فيختار نسخة عشوائية."""
        if not self.ok:
            return False
        now = _time.monotonic()
        if delay > 0.0:
            self.later.append((now + delay, name, vol, pan))
            return True
        name = self._pick(name)
        meta = SOUNDS.get(name)
        if meta is None or meta["loop"]:
            return False
        g = self.gain(meta["bus"])
        if g <= 0.0005:
            return False
        if now - self.last.get(name, -9.0) < meta["cd"]:
            return False
        snd = self.bank.get(name)
        if snd is None:
            self.bank.want(name)
            return False
        ch = self._alloc(meta, name, now)
        if ch is None:
            return False
        self.last[name] = now
        self.active.setdefault(name, []).append(ch)
        v = max(0.0, min(1.5, vol)) * g
        if meta["bus"] not in ("ui",):
            v *= 0.94 + 0.12 * self.rng.random()
        pan = max(-1.0, min(1.0, pan))
        bl, br = min(1.0, v * (1.0 - 0.7 * max(0.0, pan))), min(1.0, v * (1.0 + 0.7 * min(0.0, pan)))
        ch.play(snd)
        self.pbase[self.pidx[id(ch)]] = (bl, br, meta["peak"])
        ch.set_volume(bl * self.lim_k, br * self.lim_k)
        self._limit(0.0)                                          # حماية من الكليبينج فورًا (قبل ما الصوت يوصل للسماعة)
        self.nplay += 1
        return ch

    def event(self, name, pan=0.0, vol=1.0, delay=0.0, arg=0):
        """حدث بمعنى: بيشغّل الصوت المناسب + دَكّنج للموسيقى/المحرك."""
        if not self.ok:
            return
        if name == "tier":
            self.play(f"tier{max(0, min(4, int(arg)))}", 0.9 * vol, pan, delay)
            return
        ev = EVENTS.get(name)
        if ev is None:
            return
        lv = IMPACT.get(name)
        now = _time.monotonic()
        if lv is not None and delay <= 0.0:                          # أكتر من صوت تصادم في نفس اللحظة: الأقوى بس
            if now - self.imp_t < 0.15 and lv <= self.imp_lv:
                return
            if now - self.imp_t < 0.5 and lv > self.imp_lv and self.imp_ch is not None:
                self.imp_ch.fadeout(80)                              # الأقوى بيحل محل الأضعف بدل ما يتكدّسوا
        snd, v, dm, de, dt = ev
        ch = self.play(snd, v * vol, pan, delay)
        if ch and delay <= 0.0:
            if lv is not None:
                self.imp_t, self.imp_lv, self.imp_ch = now, lv, ch
            if dt > 0.0:
                self.hit_duck(dm, de, dt)

    def popup(self, text, pan=0.0):
        """تحويل نص الـ popup لصوت (من popup() في اللعبة)."""
        if not self.ok or not text:
            return
        t = str(text)
        if _RE_TIME_LOSS.match(t):
            self.event("time_loss", pan)
        elif _RE_TIME_GAIN.match(t):
            self.event("time_gain", pan)
        elif _RE_POS.match(t):
            self.event("pos_lost", pan)
        elif t == "+25":
            self.event("smash", pan)
        else:
            for key, ev, arg in POPUP_RULES:
                if key in t:
                    self.event(ev, pan, 1.0, 0.0, arg)
                    return

    def coin(self, pan=0.0):
        """عملة: النغمة بتعلى لو بتلم عملات ورا بعض."""
        now = _time.monotonic()
        self.coin_n = self.coin_n + 1 if now - self.coin_t < 1.1 else 0
        self.coin_t = now
        self.play(f"coin{min(self.coin_n, 4)}", 0.75, pan)

    def passby(self, kind, rel, pan=0.0):
        """عربية عدّت جنبك: kind = car/big/bike، rel = فرق السرعة."""
        v = max(0.20, min(0.80, 0.2 + rel / 16.0))
        self.play({"big": "passby_big", "bike": "passby_bike"}.get(kind, "passby_car"), v, pan)

    def result(self, win, title="", place=0, mode=""):
        """جينجل نهاية الجولة حسب النتيجة."""
        t = (title or "").upper()
        if win:
            nm = "win_small" if (mode == "race" and place >= 2) else "win"
        elif "BUSTED" in t:
            nm = "busted"
        elif "TIME" in t:
            nm = "timeup"
        elif "FUEL" in t:
            nm = "sputter"
        else:
            nm = "over"
        self.hold_until = _time.monotonic() + 2.4
        if self.play(nm, 1.0):
            self.hit_duck(1.0, 0.9, 1.8)

    def ui(self, name, vol=1.0):
        return self.play(UI_NAMES.get(name, name), vol)

    def hit_duck(self, music=0.0, engine=0.0, secs=0.4):
        secs = max(0.05, secs)
        for bus, a in (("music", music), ("engine", engine), ("amb", engine * 0.5)):
            if a > 0.0:
                self.duck[bus] = max(self.duck[bus], a)
                self.duck_rate[bus] = max(self.duck_rate[bus], self.duck[bus] / secs)

    # ---------------------------------------------------------- لوبات
    def _loop(self, name, level, pan=0.0):
        L = self.loops.get(name)
        if L is not None:
            if level > L.tgt:
                L.tgt = level if level < 1.0 else 1.0
            L.pan = pan

    def _limit(self, dt):
        """ليميتر ميكس: بيقدّر ذروة مجموع كل الأصوات الشغّالة وبيخفّض الكل بنعومة لو عدّت LIMIT — مفيش كليبينج حتى لو تصادم + شرطة +
        نيترو + موسيقى مع بعض. التقدير = 1.25 × الجذر التربيعي لمجموع مربّعات ذروات الأصوات (الذروات مش بتتزامن، فالجمع الخطي
        بيبالغ) — معايَر بقياس الميكس الحقيقي في 4 أطوار. هجوم فوري وإفراج بطيء، فمفيش 'تنفّس' مسموع في الحالات العادية."""
        ss = self.music_est * self.music_est
        for L in self.loops.values():
            if L.playing and L.cur > 0.0:
                x = max(L.bl, L.br) * L.pk
                ss += x * x
        pb = self.pbase
        for i, ch in enumerate(self.pool):
            b = pb[i]
            if b is not None:
                if ch.get_busy():
                    x = max(b[0], b[1]) * b[2]
                    ss += x * x
                else:
                    pb[i] = None
        est = 1.25 * math.sqrt(ss)
        tgt = 1.0 if est <= LIMIT else LIMIT / est
        k = self.lim_k
        if tgt < k:
            k = tgt
        else:
            k += (tgt - k) * min(1.0, dt * 2.5)
        self.lim_k = k
        if abs(k - self.lim_applied) > 0.004:
            for i, ch in enumerate(self.pool):
                b = pb[i]
                if b is not None:
                    ch.set_volume(b[0] * k, b[1] * k)
            self.lim_applied = k

    def _apply_loops(self, dt):
        ex = math.exp
        k = self.lim_k
        for L in self.loops.values():
            cur, tgt = L.cur, L.tgt
            if cur != tgt:
                cur += (tgt - cur) * (1.0 - ex(-dt * (L.rise if tgt > cur else L.fall)))
                if abs(tgt - cur) < 0.003:
                    cur = tgt
                L.cur = cur
            if cur <= 0.0:
                if L.playing:
                    L.idle += dt
                    if L.idle > 2.5:
                        L.ch.stop()
                        L.playing = False
                continue
            L.idle = 0.0
            if not L.playing:
                snd = self.bank.get(L.name)
                if snd is None:
                    self.bank.want(L.name)
                    continue
                L.ch.play(snd, loops=-1, fade_ms=15)
                L.playing, L.vl, L.vr = True, -1.0, -1.0
            v = cur * self.gain(L.bus) * (1.0 - self.duck.get(L.bus, 0.0))
            p = L.pan
            L.bl = min(1.0, v * (1.0 - 0.7 * max(0.0, p)))
            L.br = min(1.0, v * (1.0 + 0.7 * min(0.0, p)))
            l, r = L.bl * k, L.br * k
            if abs(l - L.vl) > 0.002 or abs(r - L.vr) > 0.002:
                L.ch.set_volume(l, r)
                L.vl, L.vr = l, r
        for L in self.loops.values():
            L.tgt = 0.0

    # ---------------------------------------------------------- الموسيقى
    def _music(self, want, level, inten, dt):
        S = self.slots
        cur = S[self.act]
        if want != cur.track:
            if want is not None:
                names = [f"m_{want}_{s}" for s in MUSIC_STEMS]
                snds = [self.bank.get(n) for n in names]
                if all(snds):                                        # كل الطبقات جاهزة: ابدأ مقطوعة جديدة متزامنة
                    cur.target = 0.0
                    self.act ^= 1
                    new = S[self.act]
                    for c in new.chs:
                        c.stop()
                    new.track, new.fade, new.target, new.lv = want, 0.0, 1.0, [0.0, 0.0, 0.0]
                    for c, sn in zip(new.chs, snds):
                        c.play(sn, loops=-1)
                        c.set_volume(0.0, 0.0)
                    new.playing = True
                    cur = new
                else:
                    self.bank.want(*names)
            else:
                cur.target = 0.0
        elif want is not None:
            cur.target = 1.0
        mg = self.gain("music") * (1.0 - self.duck["music"])
        k, est = self.lim_k, 0.0
        tl = (1.0, _smooth(inten, 0.10, 0.38), _smooth(inten, 0.50, 0.82))
        for sl in S:
            if not sl.playing:
                continue
            rate = (1.0 / MUSIC_XFADE_IN) if sl.target > sl.fade else (1.0 / MUSIC_XFADE_OUT)
            if sl.target > sl.fade:
                sl.fade = min(sl.target, sl.fade + dt * rate)
            else:
                sl.fade = max(sl.target, sl.fade - dt * rate)
            if sl.fade <= 0.0 and sl.target <= 0.0:
                for c in sl.chs:
                    c.stop()
                sl.playing, sl.track = False, None
                continue
            for i, c in enumerate(sl.chs):
                sl.lv[i] += (tl[i] - sl.lv[i]) * (1.0 - math.exp(-dt * 1.6))
                v = min(1.0, sl.fade * sl.lv[i] * MUSIC_STEM_GAIN[i] * level * mg)
                est += v * SOUNDS["m_menu_low"]["peak"]
                c.set_volume(v * k, v * k)
        self.music_est = est

    def _music_state(self, g, st, now):
        if st in ("play", "pause"):
            return MUSIC_FOR_MODE.get(g.mode, "drive"), (0.45 if st == "pause" else 1.0)
        if st == "gameover":
            if now < self.hold_until:
                return None, 0.0
            return "menu", 0.8
        return "menu", 1.0

    def _intensity(self, g, st):
        if st != "play":
            return 0.25 if st == "pause" else 0.2
        sp = max(0.0, min(1.0, g.speed / max(1.0, g.cruise() * 1.5)))
        i = 0.15 + 0.45 * sp + (0.25 if g.boosting else 0.0) + 0.12 * min(1.0, g.combo / 8.0)
        if g.mode == "police" and g.cops:
            gap = min(c.gap for c in g.cops)
            i += 0.30 * (1.0 - max(0.0, min(1.0, (gap - 60.0) / 400.0)))
        elif g.mode == "ghost":
            i = 0.20 + 0.80 * max(0.0, min(1.0, g.threat))
        elif g.mode == "race":
            i += 0.12
        return max(0.0, min(1.0, i))

    # ---------------------------------------------------------- مراقبة القوائم
    def _observe_ui(self, g, st):
        sig = tuple(getattr(g, a, None) for a in UI_SIG_ATTRS) + (getattr(g, "set_tab", 0),)
        if self.sig is not None and sig != self.sig:
            old = self.sig
            if old[-1] != sig[-1]:
                self.ui("tab")
            elif any(old[UI_SIG_ATTRS.index(a)] != sig[UI_SIG_ATTRS.index(a)] for a in UI_SWAP_ATTRS):
                self.ui("swap")
            else:
                self.ui("nav")
        self.sig = sig
        if st == "settings":                                           # تغيّر قيمة إعداد (غير الصوت نفسه)
            vs = tuple(sorted((k, v) for k, v in g.save.items() if isinstance(v, (bool, int, float, str)) and k != "sound"))
            vs += (("rain", repr(getattr(g, "rain_override", None))),)
            if self.vsig is not None and vs != self.vsig:
                before, after = dict(self.vsig), dict(vs)
                ons = [k for k, v in after.items() if before.get(k) != v and v is True]
                offs = [k for k, v in after.items() if before.get(k) != v and v is False]
                self.ui("on" if ons and not offs else "off" if offs and not ons else "select")
            self.vsig = vs
        else:
            self.vsig = None
        lt = getattr(g, "lock_t", 0)
        if lt > 0 and self.P.get("lock", 0) == 0:
            self.ui("purchase" if "PURCHASED" in str(getattr(g, "lock_msg", "")) else "deny")
        self.P["lock"] = lt
        qa = getattr(g, "quit_arm", 0)
        if qa and not self.P.get("qa", 0):
            self.ui("warn")
        self.P["qa"] = qa
        sm = getattr(g, "set_msg", "")
        if sm and sm != self.P.get("sm", ""):
            self.ui("deny" if ("reserved" in sm or "main key" in sm or "No Arabic" in sm) else "select")
        self.P["sm"] = sm

    def _prefetch(self, g):
        """لما اللاعب يقرّب يبدأ جولة: قدّم المحرك وموسيقى الطور المختار في طابور البناء (أول تشغيل بس بيفرق)."""
        names = [f"eng{i}" for i in range(7)] + ["wind", "road", "turbo_lo", "turbo_hi", "screech", "nitro_loop", "crash0", "coin0"]
        track = MUSIC_FOR_MODE.get(getattr(g, "mode", ""), "drive")
        names += [f"m_{track}_{s}" for s in MUSIC_STEMS]
        self.bank.want(*names)

    def _on_state(self, old, new, g):
        self.sig, self.vsig = None, None
        if new in ("modes", "levels"):
            self._prefetch(g)
        if old is None:
            return
        if new == "pause":
            self.ui("pause")
        elif old == "pause" and new == "play":
            self.ui("resume")
        elif new in PLAY_STATES:
            pass                                                       # البداية بتتعامل معاها بانر GO! ونهاية الجولة بجينجل
        elif old in PLAY_STATES:
            self.ui("backward")
        else:
            self.ui("forward" if getattr(g, "ui_dir", 1) >= 0 else "backward")
        if new == "play" and old != "pause":
            self._snap(g, fresh=True)

    # ---------------------------------------------------------- مراقبة اللعب
    def _snap(self, g, fresh=False):
        P = self.P
        P.update(gear=g.gear, throttle=g.throttle, boosting=g.boosting, nitro=g.nitro, banner=0 if fresh else g.banner,
                 btext="" if fresh else g.banner_text, taken=g.taken, warn=g.warn_t, glitch=g.glitch, slowmo=g.slowmo,
                 bolt=getattr(g, "bolt", 0), shield=g.shield, magnet=g.magnet, dbl=g.dbl, sec=None)
        self.t_fuel = self.t_dmg = self.t_bust = 0.0

    def _banner(self, text):
        t = (text or "").upper()
        if t.startswith("GO"):
            return "go"
        if "CLEARED" in t:
            return "level_clear"
        if t.startswith("LEVEL"):
            return "levelup"
        if "CHECKPOINT" in t:
            return "checkpoint"
        if "FINAL" in t:
            return "final"
        return None

    def _observe_play(self, g, dt, now):
        P = self.P
        clampf = lambda v, a, b: a if v < a else b if v > b else v
        rpm = clampf(g.rpm, 0.0, 1.0)
        thr = g.throttle
        master = (0.50 + 0.50 * thr) * (0.6 if g.slowmo > 0 else 1.0) * (0.35 if g.taken else 1.0)
        for i in range(7):
            w = 1.0 - abs(rpm * 6.0 - i)
            if w > 0.0:
                self._loop(f"eng{i}", 0.62 * master * math.sqrt(w))
        spool = clampf(thr, 0.0, 1.0) * rpm ** 1.5
        hi = clampf((rpm - 0.35) / 0.5, 0.0, 1.0)
        self._loop("turbo_lo", 0.20 * spool * (1.0 - hi))
        self._loop("turbo_hi", 0.20 * spool * hi)
        sp = clampf(g.speed / max(1.0, g.cruise() * 1.5), 0.0, 1.0)
        rain = g.raining()
        self._loop("wind", 0.55 * sp ** 1.6 + (0.20 if g.boosting else 0.0))
        self._loop("wet" if rain else "road", 0.45 * sp ** 0.9)
        if rain:
            self._loop("road", 0.20 * sp)
            self._loop("rain", 0.38)
        slide = g.drifting or g.slip > 0 or abs(g.vx) > 3.8
        if g.speed > 2.5:
            if slide:
                self._loop("screech", 0.30 + 0.32 * g.drift_k)
            elif g.braking and g.speed > 5.0:
                self._loop("squeal", 0.18 + 0.20 * g.brake_p)
        half = g.player.width // 2 + 4
        lo, hi_x = ROAD_X + half, ROAD_X + ROAD_W - half
        if (g.px <= lo + 0.6 or g.px >= hi_x - 0.6) and g.speed > 2.0 and abs(g.vx) > 0.15:
            self._loop("wall", 0.28 + 0.40 * min(1.0, abs(g.vx) / 1.5), -1.0 if g.px <= lo + 0.6 else 1.0)
        if g.boosting:
            self._loop("nitro_loop", 0.62)
        elif g.pad_t > 0:
            self._loop("nitro_loop", 0.40)
        dr = max(g.draft, g.tow)
        if dr > 0.35:
            self._loop("draft", 0.45 * dr)
        if g.shield > 0:
            self._loop("shield", 0.40)
        if g.magnet > 0:
            self._loop("magnet", 0.38)
        # ---- شرطة
        if g.mode == "police":
            if g.cops:
                cs = sorted(g.cops, key=lambda c: c.gap)[:2]
                for k, c in enumerate(cs):
                    near = 1.0 - clampf((c.gap - 60.0) / 480.0, 0.0, 1.0)
                    pan = clampf((c.cx - g.player.centerx) / (ROAD_W * 0.5), -1.0, 1.0)
                    self._loop("siren_a" if k == 0 else "siren_b", (0.10 + 0.50 * near ** 1.3) * (1.0 if k == 0 else 0.75), pan)
            if g.heli_on:
                d = math.hypot(g.heli_x - g.px, g.heli_y - g.py)
                self._loop("heli", 0.25 + 0.55 * (1.0 - clampf(d / 450.0, 0.0, 1.0)) + (0.15 if g.in_spot else 0.0),
                           clampf((g.heli_x - g.px) / (ROAD_W * 0.5), -1.0, 1.0))
            if g.busted > 35.0:
                self.t_bust -= dt
                if self.t_bust <= 0.0:
                    self.play("bust_tick", 0.8)
                    self.t_bust = 0.9 - 0.72 * clampf((g.busted - 35.0) / 65.0, 0.0, 1.0)
        # ---- أشباح
        elif g.mode == "ghost":
            th = clampf(g.threat, 0.0, 1.0)
            self._loop("drone", 0.55 * th)
            self._loop("whisper", 0.45 * th ** 1.5 + (0.30 if g.warn_t > 0 else 0.0))
            if g.warn_t > 0 and P["warn"] == 0:
                self.play("ghost_warn", 0.9)
            if g.glitch > P["glitch"]:
                self.play("ghost_static", 0.7)
            if g.taken and not P["taken"]:
                self.play("taken", 1.0)
                self.hit_duck(0.9, 0.9, 2.5)
        # ---- سباق: محركات المنافسين
        elif g.mode == "race":
            for k, r in enumerate(g.racers[:3]):
                dy = abs(r.rect.centery - g.player.centery)
                near = clampf(1.0 - dy / 520.0, 0.0, 1.0)
                if near > 0.0 and r.finished is None:
                    self._loop(f"rv{k}", 0.50 * near ** 1.4, clampf((r.cx - g.player.centerx) / (ROAD_W * 0.5), -1.0, 1.0))
        # ---- أحداث لحظية
        if g.gear != P["gear"]:
            self.play("shift" if g.gear > P["gear"] else "downshift", 0.8 if g.gear > P["gear"] else 0.6)
        if P["throttle"] > 0.75 and thr < 0.5 and rpm > 0.5 and g.speed > 3.0:
            self.play("bov", 0.8)
        elif thr < 0.15 and rpm > 0.55 and g.speed > 4.0 and self.rng.random() < 0.025:
            self.play("pop", 0.7, self.rng.uniform(-0.2, 0.2))
        if P["boosting"] and not g.boosting:
            self.play("nitro_empty" if g.nitro <= 1.0 else "nitro_end", 0.8)
        if g.fuel < 20.0 and g.fuel > 0.0 and g.mode in ("classic", "police"):
            self.t_fuel -= dt
            if self.t_fuel <= 0.0:
                self.play("low_fuel", 0.8)
                self.t_fuel = 1.7 if g.fuel > 8.0 else 0.8
        if g.mode == "trial":
            left = g.trial_left / FPS
            sec = int(math.ceil(left))
            if left <= 10.0 and sec != P["sec"] and P["sec"] is not None:
                self.play("trial_urgent" if left <= 4.0 else "trial_tick", 0.8)
            P["sec"] = sec
        if g.lives <= 1 and g.max_lives > 1:
            self.t_dmg -= dt
            if self.t_dmg <= 0.0:
                self.play("dmg_alarm", 0.7)
                self.t_dmg = 2.6
        for key, snd in (("shield", "shield_down"), ("magnet", "shield_down"), ("dbl", "shield_down")):
            cur, prev = getattr(g, key), P[key]
            if prev > 0 and cur == 0:
                self.play(snd, 0.6)
            elif prev > 90 >= cur > 0 or prev > 45 >= cur > 0:
                self.play("power_warn", 0.8)
        if g.banner > 0 and (g.banner > P["banner"] or g.banner_text != P["btext"]):
            ev = self._banner(g.banner_text)
            if ev:
                self.event(ev)
        if g.slowmo > 0 and P["slowmo"] == 0:
            self.play("slowmo_in", 0.8)
        elif g.slowmo == 0 and P["slowmo"] > 0:
            self.play("slowmo_out", 0.7)
        bolt = getattr(g, "bolt", 0)
        if bolt > P["bolt"]:
            self.play("thunder", 0.9, delay=self.rng.uniform(0.25, 1.4))
        self._snap_keep(g, P)

    def _snap_keep(self, g, P):
        P.update(gear=g.gear, throttle=g.throttle, boosting=g.boosting, nitro=g.nitro, banner=g.banner,
                 btext=g.banner_text, taken=g.taken, warn=g.warn_t, glitch=g.glitch, slowmo=g.slowmo,
                 bolt=getattr(g, "bolt", 0), shield=g.shield, magnet=g.magnet, dbl=g.dbl)

    # ---------------------------------------------------------- كل فريم
    def update(self, g):
        if not self.ok:
            return
        try:
            self._update(g)
            self.fail = 0
        except Exception as ex:
            self.fail += 1
            self.err = repr(ex)
            if self.fail >= 8:
                self._disable(repr(ex))

    def stop_everything(self):
        for L in self.loops.values():
            L.cur = L.tgt = 0.0
            L.playing = False
        for sl in self.slots:
            sl.playing, sl.track, sl.fade = False, None, 0.0
        self.later.clear()
        self.mixer.stop()

    def _update(self, g):
        now = _time.monotonic()
        dt = min(0.05, max(0.001, now - self.t_last))
        self.t_last = now
        if not self.bank.done:                                       # في القوائم نبني أسرع، وأثناء اللعب نخفّف عشان الفريمات
            self.bank.pump(AUDIO_BUILD_MS * (1.6 if (g is None or g.state != "play") else 0.6))
        en = self.enabled
        if en != self.en_prev:
            self.en_prev = en
            if not en:
                self.stop_everything()
            else:
                self.sig = self.vsig = None
        if not en or g is None:
            return
        if self.later:
            keep = []
            for item in self.later:
                if item[0] <= now:
                    self.play(item[1], item[2], item[3])
                else:
                    keep.append(item)
            self.later = keep
        st = g.state
        if st != self.st:
            old, self.st = self.st, st
            self._on_state(old, st, g)
        if self.intro_pending and st not in PLAY_STATES:
            if self.bank.get("ui_intro") is not None:
                self.intro_pending = False
                self.ui("intro")
            else:
                self.bank.want("ui_intro")
        if st != "play":
            self._observe_ui(g, st)
        else:
            if "gear" not in self.P:
                self._snap(g, fresh=True)
            self._observe_play(g, dt, now)
        if st != "play":
            if self.eng_prev > 0.0:
                self.eng_prev -= dt
                self._loop("eng3", 0.55)
                self._loop("eng4", 0.30)
            if self.amb_prev > 0.0:
                self.amb_prev -= dt
                self._loop("rain", 0.45)
                self._loop("wind", 0.35)
        want, level = self._music_state(g, st, now)
        target = self._intensity(g, st)
        self.inten += (target - self.inten) * (1.0 - math.exp(-dt * 1.3))
        self._music(want, level, self.inten, dt)
        for b in self.duck:
            if self.duck[b] > 0.0:
                self.duck[b] = max(0.0, self.duck[b] - self.duck_rate[b] * dt)
                if self.duck[b] == 0.0:
                    self.duck_rate[b] = 0.0
        self._apply_loops(dt)
        self._limit(dt)

    def shutdown(self):
        try:
            if self.ok:
                self.mixer.fadeout(200)
        except Exception:
            pass
# <AUDIO-END>


class Game:
    def __init__(self):
        global LOW_FX
        pygame.display.init()
        pygame.font.init()
        self.save = load_save()
        self.touch_on = IS_MOBILE or FORCE_TOUCH      # أزرار اللمس على الشاشة (بتتفعّل لوحدها أول ما يتلمس الجهاز)
        self.fingers, self.touch_held = {}, set()
        self._finger_seen, self._touch_cache, self._events = False, {}, []
        if IS_MOBILE and not self.save.get("mobile_init"):
            # أول تشغيل على الموبايل: أخف إعدادات للأداء (ممكن تغيّرها من SETTINGS)
            self.save.update({"low_fx": True, "cinema": False, "shake": False, "mobile_init": True})
        LOW_FX = bool(self.save["low_fx"])
        self.time_mode = self.save.get("time_mode", "morning")
        if self.time_mode not in TIME_MODES:
            self.time_mode = "morning"
        self.mode = self.save.get("mode", "classic")
        if self.mode not in MODES:
            self.mode = "classic"
        setup_layout()
        flags = pygame.SCALED | (pygame.FULLSCREEN if self.save["fullscreen"] else 0)
        # SCALED: يكبّر اللعبة لتملأ الشاشة كلها (العرض تم ضبطه على نسبة شاشتك)
        try:
            self.screen = pygame.display.set_mode((WIDTH, HEIGHT), flags, vsync=1)      # vsync: حركة أنعم من غير تقطيع
        except Exception:
            self.screen = pygame.display.set_mode((WIDTH, HEIGHT), flags)
        pygame.mouse.set_visible(False)
        pygame.display.set_caption("DRIFT X8 v" + VERSION + " - by " + DEVELOPER)
        self.clock = pygame.time.Clock()
        self.sfx = Sfx(self.save)
        if not set_lang(self.save.get("lang", "en")):          # لو مفيش خط عربي في الجهاز نرجع للإنجليزي
            self.save["lang"] = "en"
            set_lang("en")
        self.toast, self.toast_t = "", 0
        self.dark = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.flash_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.siren_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.vignette = build_vignette()
        self.cine_ov = build_cine_overlays() if self.save.get("cinema", True) else None   # لو السينما مقفولة مفيش داعي نبنيها
        self.cine_band = build_cine_band(WIDTH)
        self.cine_bars = 0.0
        self._spcache = {}
        self.red_vig = build_red_vignette()
        self.vig_speed = self.vignette.copy()
        self.road_tile = build_road_tile()
        self.curb_tile = build_curb_tile()
        self.road_glow = build_edge_shadow()
        self.haze = build_haze()
        self.ground_tile = build_ground_tile(WIDTH)
        self._tcache, self._pcache = {}, {}
        self.tick = 0
        self.set_tab, self.set_row, self.set_slot, self.set_listen, self.set_msg, self.set_from = 0, 0, 0, False, "", "menu"
        self.state = "welcome"
        self.focus, self.mode_i, self.lv_cur = 0, MODES.index(self.mode), 0
        self.hots, self.mouse, self.ui_age, self.ui_dir = [], (-1, -1), 0, 1
        self.quit_arm, self.garage_from = 0, "menu"
        self.ui_last_state = None
        self.ui_transition = 0
        self.ui_fade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.welcome_t = 0
        self.wel_parts = []
        self.wel_layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.wel_stars = [(random.randint(10, WIDTH - 10), random.randint(40, HEIGHT - 40),
                           random.uniform(0, math.tau), random.uniform(2, 5)) for _ in range(40)]
        self.sel_car, self.sel_paint = self.save["car"], self.save["paint"]
        self.sel_driver = self.save["driver"]
        self.line_offset = 0.0
        self.lamp_off = 0.0
        self.skids = []
        self.bolt = 0              # عدّاد البرق
        self.fog_cache = {}
        self.ground = [float(c) for c in GROUNDS[0]]
        self.night = 0.0
        self.flash = 0
        self.drops = [[random.randint(0, WIDTH), random.randint(0, HEIGHT), random.uniform(3, 6)]
                      for _ in range(int(90 * WIDTH / 480))]
        # --- المطر: نقط سريعة + رشّات على الأسفلت + لمعة الطريق المبلول
        self.rain = [[random.randint(0, WIDTH + 40), random.randint(0, HEIGHT), random.uniform(15, 26)]
                     for _ in range(260)]
        self.splashes = []
        self.rain_k = 0.0          # شدة المطر (بتزيد وتقل بالتدريج)
        self.rain_override = None  # None = تلقائي حسب البيئة/الوقت، True/False = اللاعب شغّل/قفل المطر بزرار Y
        self.wet = pygame.Surface((ROAD_W, HEIGHT), pygame.SRCALPHA)
        self.build_decor()
        self.bg_cars = []
        for _ in range(5):
            self.bg_cars.append(self.make_bg_car(random.randint(-500, HEIGHT)))
        self.reset()

    # ---------------------------------------------------------- الزينة
    def build_decor(self):
        self.far_decor, self.near_decor = [], []
        period = HEIGHT + 200
        for side in (0, 1):
            for i in range(7):
                d = Decor(0, i * period / 7 - 100 + random.uniform(-20, 20), False, side, period)
                self.reroll_decor(d)
                self.near_decor.append(d)
            for col in range(3):
                edge = 140 + col * 150
                cx = ROAD_X - edge - 50 if side == 0 else ROAD_X + ROAD_W + edge + 50
                if cx - 50 < 6 or cx + 50 > WIDTH - 6:
                    continue
                off = random.uniform(0, 210)
                for j in range(5):
                    d = Decor(cx, off + j * 210 - 200, True, side, 1050)
                    self.reroll_decor(d)
                    self.far_decor.append(d)

    def reroll_decor(self, d):
        d.variant = random.randint(0, 3 if d.far else 2)
        d.size = random.randint(0, 2)
        if not d.far:
            if d.side == 0:
                d.x = random.randint(max(20, ROAD_X - 125), ROAD_X - 34)
            else:
                d.x = random.randint(ROAD_X + ROAD_W + 34, min(WIDTH - 20, ROAD_X + ROAD_W + 125))

    def retheme_decor(self):
        for d in self.far_decor + self.near_decor:
            d.theme = self.theme()

    def make_bg_car(self, y):
        kind = random.choice(["sedan", "hatch", "suv", "muscle", "sport", "van", "truck", "bike", "bike", "taxi", "pickup", "bus"])
        if kind == "bike":
            e = Bike(random.randint(0, LANES - 1), random.uniform(1.5, 3.8), random.choice(TRAFFIC_COLORS))
            e.y = float(y)
            e.sync()
            return e
        e = Enemy(random.randint(0, LANES - 1), kind, random.uniform(1.5, 3.8),
                  (245, 196, 35) if kind == "taxi" else random.choice(TRAFFIC_COLORS))
        e.y = float(y)
        e.sync()
        return e

    # ---------------------------------------------------------- حالة اللعبة
    def reset(self):
        self.dp = diff_params(self.mode, self.diff())
        self.cleared, self.unlocked_now = False, 0
        if not hasattr(self, "lock_t"):
            self.lock_t, self.lock_msg = 0, ""
        self.car = PLAYER_CARS[self.save["car"]]
        self.driver = DRIVERS[self.save["driver"]]
        self.paint = PAINTS[self.save["paint"]][1]
        self.stripe = accent_for(self.paint)
        self.base_speed = self.dp["speed"]
        self.level = 1
        w, h = CAR_SIZES[self.car["kind"]]
        self.player = pygame.Rect(0, 0, w, h)
        self.px, self.py, self.vx = float(lane_center((LANES - 1) // 2)), float(HEIGHT - 150), 0.0
        self.player.center = (int(round(self.px)), int(round(self.py)))
        self.speed = 0.0
        self.distance = 0.0
        self.top_kmh, self.avg_sum, self.avg_n = 0.0, 0.0, 0   # إحصائيات الرحلة
        self.bonus = 0
        self.coins = 0
        self.lives = max(1, self.car["lives"] + self.dp["lives"])
        self.fuel = 100.0
        self.nitro = 100.0
        self.invul = self.shield = self.magnet = self.slip = self.dbl = 0
        self.max_lives = self.lives
        self.slip_dir = 1
        self.combo = self.combo_timer = self.near_misses = 0
        self.boosting = self.braking = False
        self.steer = self.throttle = self.brake_p = self.tow = self.slip_ang = self.skid_amt = self.dmg = 0.0
        self.rpm, self.gear, self.shift_t = 0.30, 0, 0
        self.drifting, self.hard_drift, self.drift_t, self.drift_dir = False, False, 0, 1
        self.drift_k = 0.0                      # درجة الدرفت (0..1) بتتغير بالتدريج عشان السلاسة
        self._grip_prev = self.road_grip()
        self.enemies, self.items, self.hazards = [], [], []
        self.particles, self.texts = [], []
        self.spawn_timer = 60
        self.shake = 0
        self.flash = 0
        self.banner, self.banner_text, self.banner_sub = 0, "", ""

        self.new_record = False
        self.banked = False
        self.earned = 0
        self.retheme_decor()
        # --- بيانات الأطوار
        self.cops, self.cop_queue = [], []
        self.busted, self.cops_wrecked = 0.0, 0
        self.heli_on, self.in_spot = False, False
        self.heli_x, self.heli_y = float(WIDTH // 2), float(HEIGHT * 0.4)
        self.rb_cd, self.surge_cd, self.last_stars = 900, 420, 1
        self.racers, self.race_t, self.place = [], 0, 0
        self.pad_t, self.pad_cd, self.draft, self.cp_next, self.last_pos, self.final_shown = 0, 300, 0.0, 0, 0, False
        self.ghost, self.grab, self.taken, self.taken_from = None, 0.0, 0, (0.0, 0.0)
        self.threat, self.hb_t, self.beat = 0.0, 0, 0.0
        self.skids = []
        self.lunge_cd, self.lunge_t, self.warn_t = random.randint(520, 760), 0, 0
        self.glitch, self.beam_f, self.ghost_flash = 0, 1.0, 0
        self.over_title, self.over_color, self.over_sub = "GAME OVER", RED, ""
        # --- المتعة: مهام وسلاسل وسلو-موشن
        self.slowmo, self.mstat, self.missions = 0, {}, []
        self.mission_chain = self.missions_done = self.max_combo = 0
        self.mtoast_t, self.mtoast_text = 0, ""
        self.bust_peak = self.grab_peak = self.double_lunge = False
        self.sling_t = 0
        # معامل الوقت حسب سرعة عربيتك: العربية الأسرع وقتها أقل والأبطأ وقتها أكتر، فكل العربيات ليها نفس فرصة الفوز
        self.trial_k = TRIAL_REF_SPEED / self.car["speed"]
        self.trial_t, self.trial_left, self.trial_cp, self.trial_pb = 0, self.tsec(self.dp.get("t_start", TRIAL_START_S)) * FPS, 0, False
        if self.mode == "police":
            for i in range(self.dp["count"]):
                self.spawn_cop(300 + i * 70)
        elif self.mode == "race":
            self.build_racers()
        elif self.mode == "ghost":
            self.spawn_ghost(420)
        for _ in range(3):
            self.new_mission()

    def diff(self):
        return self.save["diff"].get(self.mode, "normal")

    def best_key(self):
        k = BEST_KEY[self.mode]
        d = self.diff()
        return k if d == "normal" else f"{k}_{d}"

    def time_key(self):
        d = self.diff()
        return "best_time" if d == "normal" else f"best_time_{d}"

    def level_label(self):
        return f"{MODE_NAMES[self.mode]}  -  LEVEL {DIFFS.index(self.diff()) + 1}  {DIFF_NAMES[self.diff()]}"

    def clear_hint(self, idx):
        g = LEVEL_GOALS.get(self.mode)
        return f"REACH {g[idx]} m" if g else LEVEL_HINTS[self.mode]

    def is_cleared(self, mode, j):
        return j in self.save["done"].get(mode, []) or j + 1 < self.save["unlocked"].get(mode, 1)

    # ---------------------------------------------------------- التنقل بين الشاشات
    def sync_selection(self):
        """بيرجّع اختيار السيارة/اللون/السائق المؤقت لنفس المحفوظ."""
        self.sel_car, self.sel_paint = self.save["car"], self.save["paint"]
        self.sel_driver = self.save["driver"]

    def go_menu(self, reset=False):
        if reset:
            self.reset()
        self.focus, self.quit_arm = 0, 0
        self.state = "menu"

    def open_modes(self):
        self.mode_i = MODES.index(self.mode)
        self.state = "modes"

    def pick_mode(self, i):
        i %= len(MODES)
        if MODES[i] != self.mode:
            self.set_mode(i)
        self.mode_i = i
        self.open_levels()

    def step_mode(self, d):
        """تغيير الطور من شاشة الليفلات من غير ما ترجع."""
        self.set_mode(MODES.index(self.mode) + d)
        self.mode_i = MODES.index(self.mode)
        self.lv_cur = DIFFS.index(self.diff())

    def open_levels(self):
        self.lv_cur = DIFFS.index(self.diff())
        self.lock_t = 0
        self.sync_selection()
        self.state = "levels"

    def level_locked_msg(self, j):
        ul = self.save["unlocked"].get(self.mode, 1)
        return f"LEVEL {j + 1} LOCKED - {self.clear_hint(ul - 1)} IN LEVEL {ul}"

    def lv_enter(self):
        """ابدأ اللعب بالليفل المحدد (لو مفتوح)."""
        if self.lv_cur >= self.save["unlocked"].get(self.mode, 1):
            return
        self.save["diff"][self.mode] = DIFFS[self.lv_cur]
        self.sync_selection()
        self.start_run()

    def level_info(self, mode, j):
        p = diff_params(mode, DIFFS[j])
        if mode == "ghost":
            return f"Escape {p['ghost_len']} m - " + ("very slow ghosts", "slow ghosts", "standard ghosts")[j]
        if mode == "trial":
            return f"{p['t_start']} s start, +{p['t_cp']} s per checkpoint, -{p['t_crash']} s per crash (scaled to your car)"
        if mode == "police":
            return f"{p['count']} cops - " + ("very slow BUSTED meter", "slow BUSTED meter", "standard chase")[j]
        return {"classic": ("Light traffic, +1 life, saves fuel", "Standard traffic and fuel",
                            "Dense traffic, -1 life, thirsty engine"),
                "race": ("Slower rivals, more boost pads", "Standard rivals and boost pads",
                         "Sharper rivals, fewer boost pads")}[mode][j]

    def level_best(self, mode, j):
        d = DIFFS[j]
        if mode == "trial":
            bt = self.save.get(time_key_for(d), 0.0)
            return f"BEST TIME  {fmt_time(bt)}" if bt > 0 else "BEST TIME  --"
        return f"BEST  {self.save.get(best_key_for(mode, d), 0)}"

    def next_level_ready(self):
        i = DIFFS.index(self.diff())
        return self.cleared and i + 1 < self.save["unlocked"].get(self.mode, 1)

    def check_goal(self):
        g = LEVEL_GOALS.get(self.mode)
        if g and not self.cleared and self.distance >= g[DIFFS.index(self.diff())]:
            self.clear_level()

    def is_car_unlocked(self, index):
        return index in (2, 5) or index in self.save.get("purchased_cars", [])

    def buy_selected_car(self):
        index = self.sel_car
        if self.is_car_unlocked(index):
            self.lock_msg = "CAR ALREADY OWNED"
            self.lock_t = 90
            return False
        car = PLAYER_CARS[index]
        price = car.get("price", 0)
        if self.save["coins"] < price:
            missing = price - self.save["coins"]
            self.lock_msg = f"NEED {missing} MORE COINS"
            self.lock_t = 120
            return False
        self.save["coins"] -= price
        self.save["purchased_cars"] = sorted(set(self.save.get("purchased_cars", [])) | {index})
        self.save["unlocked_cars"] = sorted({2, 5} | set(self.save["purchased_cars"]))
        self.lock_msg = f"{car['name'].upper()} PURCHASED!"
        self.lock_t = 120
        self.write_save()
        return True

    def clear_level(self):
        """بتتنادى لما اللاعب يخلّص هدف الليفل: بتفتح الليفل اللي بعده."""
        if self.cleared:
            return
        self.cleared = True
        i = DIFFS.index(self.diff())
        ul = self.save["unlocked"]
        done = self.save["done"].setdefault(self.mode, [])
        if i not in done:
            done.append(i)
        if i + 1 < len(DIFFS) and ul.get(self.mode, 1) < i + 2:
            ul[self.mode] = i + 2
            self.unlocked_now = i + 2
        self.write_save()
        if self.mode in LEVEL_GOALS:
            self.banner, self.banner_text = 130, "LEVEL CLEARED!"
            self.banner_sub = f"LEVEL {self.unlocked_now} UNLOCKED" if self.unlocked_now else "KEEP GOING FOR A HIGH SCORE"

    def set_mode(self, i):
        self.mode = MODES[i % len(MODES)]
        self.save["mode"] = self.mode
        self.write_save()
        self.reset()

    # ---------------------------------------------------------- مهام وكومبو ولحظات سينمائية
    def bump(self, stat, n=1):
        self.mstat[stat] = self.mstat.get(stat, 0) + n

    def new_mission(self):
        have = {m["stat"] for m in self.missions}
        pool = [d for d in MISSION_POOL if (d[3] is None or self.mode in d[3]) and d[0] not in have]
        if not pool:
            return
        stat, txt, base, _, kind = random.choice(pool)
        tgt = base + (self.mission_chain // 2) * max(1, base // 3)     # كل ما السلسلة تطول المهام تصعب
        if kind == "max":
            self.mstat[stat] = 0
        self.missions.append({"stat": stat, "text": txt, "target": tgt, "kind": kind,
                              "start": self.mstat.get(stat, 0) if kind == "add" else 0})

    def mission_progress(self, m):
        return int(clamp(self.mstat.get(m["stat"], 0) - m["start"], 0, m["target"]))

    def update_missions(self):
        for m in self.missions[:]:
            if self.mission_progress(m) >= m["target"]:
                self.complete_mission(m)
        if self.mtoast_t > 0:
            self.mtoast_t -= 1

    def complete_mission(self, m):
        self.missions.remove(m)
        k = min(self.mission_chain, 8)
        coins, pts = 4 + 2 * k, 150 + 50 * k
        self.mission_chain += 1
        self.missions_done += 1
        self.bonus += pts
        self.nitro = min(100.0, self.nitro + 40)
        self.save["missions_total"] = int(self.save.get("missions_total", 0)) + 1
        self.save["best_chain"] = max(int(self.save.get("best_chain", 0)), self.mission_chain)
        self.add_run_coins(coins)                      # بيحفظ الـ save كمان
        extra = ""
        if self.mode == "trial":
            self.trial_left += 2 * FPS
            extra = "  +2s"
        if self.missions_done % 3 == 0 and self.lives < 5:
            self.lives += 1
            extra += "  +LIFE"
        chain = f"  CHAIN x{self.mission_chain}" if self.mission_chain > 1 else ""
        self.mtoast_text, self.mtoast_t = f"+{pts}  +{coins} COINS  +NITRO{extra}{chain}", 170
        self.explode(self.player.centerx, self.player.centery, GREEN, 16)
        self.sfx.event("mission")
        self.new_mission()

    def combo_up(self, cx, cy):
        """زيادة الكومبو + مكافآت المستويات (NICE / GREAT / INSANE ...)."""
        self.combo += 1
        self.combo_timer = 210 if (self.boosting or self.pad_t > 0) else 180
        self.mstat["combo"] = max(self.mstat.get("combo", 0), self.combo)
        self.max_combo = max(self.max_combo, self.combo)
        tier = COMBO_TIERS.get(self.combo)
        if tier:
            name, col, extra = tier
            self.bonus += extra
            self.nitro = min(100.0, self.nitro + 15)
            self.popup(f"{name}!  +{extra}", cx, cy - 86, col)
            self.flash = max(self.flash, 3)
            if self.combo >= 10:
                self.slowmo = max(self.slowmo, 14)

    def close_call(self, label):
        """نجوت بصعوبة من القبض/الإمساك: مكافأة + سلو-موشن."""
        self.bonus += 100
        self.nitro = min(100.0, self.nitro + 40)
        self.bump("close")
        self.slowmo = max(self.slowmo, 30)
        self.popup(f"{label}! +100", self.player.centerx, self.player.centery - 70, (120, 255, 200))

    # ---------------------------------------------------------- سرعة المطاردة المتناسبة مع سرعة اللاعب
    def chase_speed(self, gap, floor, follow=1.0, stalk=150.0, catch=0.30, creep=0.03, phase=0.0):
        """سرعة المطارِد بحيث تفضل متناسبة مع سرعتك (rubber-band):
        - floor  : السرعة الأصلية (أقل سرعة ممكنة، عشان لو بطّأت يلحقوك)
        - stalk  : المسافة اللي بيحاولوا يفضلوا فيها ورا ضهرك
        - catch  : أقصى زيادة فوق سرعتك لما يكونوا بعاد (بيلحقوك حتى لو استخدمت نيترو)
        - creep  : زحف بطيء لما يكونوا قريبين، فمفيش راحة طول الوقت
        """
        far = clamp((gap - stalk) / 260.0, 0.0, 1.0)
        wave = 0.025 * math.sin(self.tick * 0.021 + phase)        # ضغط وتراخي بسيط عشان المطاردة تبقى حية
        near = clamp((stalk - gap) / max(1.0, stalk - 60.0), 0.0, 1.0)   # قريب أوي = يتراجع شوية بدل ما يلزق
        f = follow - 0.05 * near + creep * (1.0 - far) * (0.5 + 0.5 * math.sin(self.tick * 0.013 + phase)) + wave
        f += catch * far ** 0.8
        return max(floor, self.speed * f)

    # ---------------------------------------------------------- طور الشرطة
    def spawn_cop(self, gap):
        c = Cop(lane_center(random.randint(0, LANES - 1)), gap)
        used = {o.off for o in self.cops}
        c.off = next((o for o in (0, -48, 48, -96, 96) if o not in used), 0)
        c.y = self.player.centery + c.gap - c.h / 2
        c.sync()
        self.cops.append(c)

    def wreck_cop(self, c, pts=100):
        if c in self.cops:
            self.cops.remove(c)
        self.explode(c.rect.centerx, c.rect.centery, ORANGE, 30)
        self.crash_fx(c.rect.centerx, c.rect.centery)
        self.popup(f"COP DOWN +{pts}", c.rect.centerx, c.rect.centery - 30, (120, 190, 255))
        self.bonus += pts
        self.cops_wrecked += 1
        self.bump("cops")
        self.slowmo = max(self.slowmo, 16)                 # لقطة بطيئة وقت تدمير الشرطة
        self.cop_queue.append(300)
        self.shake = max(self.shake, 8)

    def stars(self):
        """مستوى المطاردة (1-5): بيزيد مع المستوى وكل ما تدمّر عربيات شرطة."""
        return int(clamp(1 + (self.level - 1) // 2 + self.cops_wrecked // 3, 1, 5))

    def spawn_roadblock(self):
        """حاجز شرطة بيقفل الطريق كله ما عدا حارة واحدة."""
        gap = random.randint(0, LANES - 1)
        gx = lane_center(gap)
        self.enemies = [e for e in self.enemies if not (e.rect.top < 240 and abs(e.rect.centerx - gx) < LANE_W * 0.7)]
        for lane in range(LANES):
            if lane != gap:
                b = Barrier(lane, 1)
                b.pol = True
                self.enemies.append(b)
        self.sfx.event("roadblock")

    def update_police(self):
        stars = self.stars()
        if stars > self.last_stars:
            self.last_stars = stars
        want = min(8, self.dp["count"] - 1 + stars)
        # حاجز شرطة قدامك + تحذير بالراديو
        if self.level >= 2 or stars >= 2:
            self.rb_cd -= 1
            if self.rb_cd <= 0:
                self.spawn_roadblock()
                self.rb_cd = int(max(600, random.randint(900, 1400) - stars * 60) * self.dp["rb"])
        # اندفاعة تصادم من عربية شرطة
        self.surge_cd -= 1
        if self.surge_cd <= 0:
            cand = [c for c in self.cops if c.gap < 420 and c.surge <= 0]
            if cand:
                random.choice(cand).surge = 50
            self.surge_cd = int(max(240, random.randint(380, 640) - stars * 30) * self.dp["surge"])
        # رجوع الشرطة بعد ما تتدمر
        self.cop_queue = [t - 1 for t in self.cop_queue]
        while self.cop_queue and self.cop_queue[0] <= 0 and len(self.cops) < want:
            self.cop_queue.pop(0)
            self.spawn_cop(520)
        if len(self.cops) + len(self.cop_queue) < want:
            self.spawn_cop(500)
        lo, hi = ROAD_X + 24, ROAD_X + ROAD_W - 24
        touching = False
        for c in self.cops[:]:
            # أقل سرعة للشرطة = نسبة من سرعة عربيتك أنت (cruise بيشمل سرعة العربية والليفل)
            spd = self.cruise() * self.dp["floor"] * (1.0 + c.f + 0.004 * stars)
            if c.surge > 0:
                spd *= 1.45
                c.surge -= 1
                if self.tick % 2 == 0:
                    self.particles.append(Particle(c.cx + random.uniform(-8, 8), c.rect.bottom + 4, (255, 160, 60),
                                                   random.uniform(-0.3, 0.3), 2.0, 14, 5, "glow"))
            # سرعة الشرطة بتتبع سرعتك: لو زوّدت نيترو يلحقوك، ولو بعدت عنهم يطلعوا بسرعة أكبر منك
            follow = self.dp["follow"] + 0.003 * stars
            chase = self.chase_speed(c.gap, spd, follow, self.dp["stalk"] + c.off * 0.5, self.dp["catch"] + 0.01 * stars,
                                     self.dp["creep"], c.f * 90.0)
            spd = chase * (1.2 if c.surge > 0 else 1.0)
            c.gap = clamp(c.gap + (self.speed - spd) * WORLD_K, 60, 540)
            if c.gap < 470 and c.pit_t == 0:     # توجيه ناحية اللاعب + تفادي العربيات
                lat = 3.0 + 0.15 * min(self.level, 10)
                tx = self.player.centerx + c.off * clamp((c.gap - 60) / 200.0, 0.0, 1.0)
                step = clamp((tx - c.cx) * 0.08, -lat, lat)
                for e in self.enemies:
                    if (e.rect.bottom <= c.rect.top + 8 and c.rect.top - e.rect.bottom < 140
                            and abs(e.cx - c.cx) < (e.w + c.w) / 2 + 12):
                        step = lat * 1.5 * (1 if c.cx >= e.cx else -1)
                        break
                c.cx = clamp(c.cx + step, lo, hi)
            # --- الشرطة بتتأثر بالعوائق: زيت = بتنزلق، مخروط = بتبطّأ وتتشتت
            for hz in self.hazards:
                if (hz.kind in ("cone", "oil") and not getattr(hz, "cop_hit", False) and c.gap < 470
                        and c.rect.inflate(-8, -8).colliderect(hz.rect)):
                    hz.cop_hit = True
                    c.gap = clamp(c.gap + (110 if hz.kind == "cone" else 85), 60, 540)
                    c.cx = clamp(c.cx + random.choice((-1, 1)) * (34 if hz.kind == "oil" else 14), lo, hi)
                    self.explode(c.rect.centerx, c.rect.centery, ORANGE if hz.kind == "cone" else (150, 150, 255), 8)
                    self.sfx.play("scrape", 0.6, clamp((c.cx - WIDTH / 2) / (ROAD_W / 2), -1.0, 1.0))
                    if hz.kind == "cone":
                        self.hazards.remove(hz)
                    break
            # --- تكتيك PIT: بتتراجع جنبك ثانية (تحذير) وبعدين بتضرب من الجنب عشان تلفّك
            if stars >= 2 or self.level >= 3:
                c.pit_cd -= 1
                if (c.pit_t == 0 and c.pit_cd <= 0 and 70 < c.gap < 190 and self.invul == 0
                        and abs(c.cx - self.player.centerx) < LANE_W * 1.5):
                    c.pit_t, c.pit_dir = 78, (1 if self.player.centerx > c.cx else -1)
                    c.pit_cd = int(random.randint(560, 1000) * self.dp["surge"])
                    self.popup("PIT!", int(c.cx), c.rect.top - 14, (255, 90, 90))
                    self.shake = max(self.shake, 3)
            if c.pit_t > 0:
                c.pit_t -= 1
                if c.pit_t > 28:                           # تراجع جانبي = إشارة إنها هتضرب
                    c.cx = clamp(c.cx - c.pit_dir * 1.3, lo, hi)
                    c.gap = clamp(c.gap - 0.6, 70, 540)
                else:                                      # الضربة الجانبية
                    c.cx = clamp(c.cx + c.pit_dir * 6.0, lo, hi)
                    c.gap = clamp(c.gap - 1.0, 70, 540)
                    if c.gap < 112 and abs(c.cx - self.player.centerx) < (c.w + self.player.w) / 2 - 2:
                        c.pit_t = 0
                        if self.shield > 0:
                            self.wreck_cop(c, 150)
                            continue
                        if self.invul == 0:
                            self.vx += c.pit_dir * 4.2
                            self.slip, self.slip_dir = max(self.slip, 40), c.pit_dir
                            self.speed *= 0.93
                            self.busted = min(100.0, self.busted + 8 * self.dp["bust"])
                            self.shake = max(self.shake, 14)
                            self.popup("SPUN OUT!", self.player.centerx, self.player.centery - 60, RED)
                    elif c.pit_t == 0:                     # فلتّ من الضربة
                        self.bonus += 75
                        self.bump("pit")
                        self.slowmo = max(self.slowmo, 18)
                        self.popup("PIT DODGED! +75", self.player.centerx, self.player.centery - 60, (120, 255, 200))
            c.y = self.player.centery + c.gap - c.h / 2
            c.sync()
            # الشرطة بتخبط في العربيات وتتدمر
            for e in self.enemies[:]:
                if c.gap < 470 and c.rect.inflate(-6, -6).colliderect(e.rect.inflate(-6, -6)):
                    self.enemies.remove(e)
                    self.explode(e.rect.centerx, e.rect.centery, (200, 200, 205), 10)
                    self.wreck_cop(c)
                    break
            else:
                if c.gap < 84 and abs(c.cx - self.player.centerx) < (c.w + self.player.w) / 2 - 2:
                    if self.shield > 0:
                        self.wreck_cop(c, 150)
                    else:
                        touching = True
                        self.vx += 1.2 if self.player.centerx > c.cx else -1.2
        if touching:
            self.busted = min(100.0, self.busted + 1.4 * self.dp["bust"])
            if self.tick % 24 == 0:
                self.shake = max(self.shake, 4)
                self.explode(self.player.centerx, self.player.bottom, YELLOW, 6)
        else:
            self.busted = max(0.0, self.busted - 0.2)
        # الهليكوبتر وكشّافها: لو فضلت واقف في الضوء هتتقبض عليك
        heli_on = stars >= 3 and (self.tick // 720) % 3 != 2
        self.heli_on, self.in_spot = heli_on, False
        if heli_on:
            self.heli_x += (self.player.centerx - self.heli_x) * 0.024
            self.heli_y += (self.player.centery - 20 - self.heli_y) * 0.024
            if math.hypot(self.heli_x - self.player.centerx, self.heli_y - self.player.centery) < 56:
                self.in_spot = True
                if self.shield == 0:
                    self.busted = min(100.0, self.busted + 0.5 * self.dp["bust"])
        if self.busted > 60:
            self.bust_peak = True
        elif self.bust_peak and self.busted < 15:         # كان هيتقبض عليك وفلتّ
            self.bust_peak = False
            self.close_call("CLOSE CALL")
        near = min((c.gap for c in self.cops), default=999)
        if near < 120:
            self.shake = max(self.shake, 2)
        if self.busted >= 100:
            self.over_title, self.over_color = "BUSTED!", (90, 150, 255)
            self.game_over()

    # ---------------------------------------------------------- طور الأشباح
    def spawn_ghost(self, gap):
        g = GhostCar(lane_center(random.randint(0, LANES - 1)), gap)
        g.y = self.player.centery + g.gap - g.h / 2
        g.sync()
        self.ghost = g

    def update_horror(self):
        """التوتر: دقات قلب، كشافات بتتقطّع، اندفاعة مفاجئة، أشباح بتظهر وتختفي."""
        g = self.ghost
        k = max(clamp(1.0 - (g.gap - 60) / 300.0, 0.0, 1.0), self.grab / 100.0)
        self.threat += (k - self.threat) * 0.08
        th = self.threat
        g.hot = clamp(max(th * 0.9, 1.0 if self.lunge_t > 0 else 0.0), 0.0, 1.0)
        # دقات القلب
        period = int(76 - 46 * th)
        self.hb_t = (self.hb_t + 1) % period
        p = self.hb_t / period
        self.beat = max(math.exp(-p * 10), 0.65 * math.exp(-((p - 0.2) * 11) ** 2))
        if self.hb_t == 0 and th > 0.2 and self.state == "play":
            self.sfx.play("heart", 0.3 + 0.7 * th)
        # اندفاعة الأشباح: تحذير الأول (الكشافات بتتقطّع + همس) وبعدين بتنقضّ
        self.lunge_cd -= 1
        if self.lunge_cd == 75:
            self.warn_t = 75
        if self.warn_t > 0:
            self.warn_t -= 1
            if self.tick % 3 == 0:
                self.beam_f = random.choice((0.15, 0.5, 1.0, 0.3))
        elif th > 0.55 and random.random() < 0.02:
            self.beam_f = random.choice((0.3, 0.6))
        else:
            self.beam_f = min(1.0, self.beam_f + 0.12)
        if self.lunge_cd <= 0:
            self.lunge_t = 38
            self.sfx.play("lunge", 0.9)
            self.lunge_cd = int(max(380, random.randint(560, 900) - self.level * 18) * self.dp["lunge_cd"])
            if self.level >= 3 and not self.double_lunge and random.random() < 0.35:
                self.lunge_cd, self.double_lunge = 140, True      # اندفاعة تانية ورا الأولى
            else:
                self.double_lunge = False
            self.glitch, self.ghost_flash = 16, 9
            self.shake = max(self.shake, 14)
        if self.lunge_t > 0:
            self.lunge_t -= 1
            if self.lunge_t == 0 and self.grab < 70 and not self.taken:      # عدّيت الاندفاعة
                self.bonus += 60
                self.bump("lunge")
                self.popup("LUNGE SURVIVED! +60", self.player.centerx, self.player.centery - 70, (150, 255, 210))
        if th > 0.7 and random.random() < 0.004:
            self.glitch = max(self.glitch, 6)

    def update_ghost(self):
        g = self.ghost
        self.update_horror()
        spd = self.cruise() * self.dp["floor"] * (1.0 + 0.003 * min(self.level, 10))
        # الشبح بيتبع سرعتك: ما تقدرش تسيبه ورا بالنيترو، بيلحقك ويفضل ورا ضهرك
        follow = self.dp["follow"] + 0.002 * min(self.level, 10)
        spd = self.chase_speed(g.gap, spd, follow, self.dp["stalk"], self.dp["catch"], self.dp["creep"], 1.7)
        g.gap = clamp(g.gap + (self.speed - spd) * WORLD_K, 60, 540)
        if self.lunge_t > 0:                  # اندفاعة: بتقرّب بسرعة (بس مش أقل من 82 بكسل)
            g.gap = max(82.0, g.gap - self.dp["lunge_v"])
        lat = 2.4 + 0.12 * min(self.level, 10)
        lo, hi = ROAD_X + g.w // 2 + 6, ROAD_X + ROAD_W - g.w // 2 - 6
        near_k = 1.0 - clamp((g.gap - 60) / 200.0, 0.0, 1.0)
        # الشبح بيتوقّع حركتك: لما يقرب بيتبع اتجاه انحرافك مش مكانك الحالي
        tx = self.player.centerx + self.vx * 10.0 * near_k + math.sin(self.tick * 0.04) * 26 * (1.0 - near_k)
        g.cx = clamp(g.cx + clamp((tx - g.cx) * 0.06, -lat, lat), lo, hi)   # بتعدّي من العربيات (شبح)
        g.y = self.player.centery + g.gap - g.h / 2
        g.sync()
        touching = g.gap < 118 and abs(g.cx - self.player.centerx) < (g.w + self.player.w) / 2 - 4
        if touching and self.shield > 0:
            g.gap = min(540.0, g.gap + 170)
            self.popup("GHOSTS REPELLED!", self.player.centerx, self.player.centery - 50, (150, 255, 210))
            self.slowmo = max(self.slowmo, 26)
            self.shake = max(self.shake, 10)
        elif touching:
            self.grab = min(100.0, self.grab + 1.6 * self.dp["grab"])
            self.vx += 1.0 if self.player.centerx > g.cx else -1.0
            if self.tick % 24 == 0:
                self.shake = max(self.shake, 4)
                self.explode(self.player.centerx, self.player.bottom, GHOST_GREEN, 6)
        else:
            self.grab = max(0.0, self.grab - 0.25)
        if self.grab > 60:
            self.grab_peak = True
        elif self.grab_peak and self.grab < 15:           # كانوا هيمسكوك وفلتّ
            self.grab_peak = False
            self.close_call("SOUL SAVED")
        if self.grab >= 100:
            self.start_taken()
        elif self.distance >= self.dp["ghost_len"]:
            self.over_title, self.over_color = "ESCAPED!", GREEN
            self.over_sub = "You outran the ghosts - sunrise is coming"
            self.clear_level()
            self.game_over(win=True)

    def start_taken(self):
        """الأشباح مسكتك: هتتسحب جوه العربية السودة."""
        self.taken = 1
        self.taken_from = (self.px, self.py)
        self.over_title, self.over_color = "TAKEN!", (170, 110, 255)
        self.over_sub = "The ghosts dragged you into their car..."
        self.invul = 0
        self.shake = 30

    def update_taken(self):
        g = self.ghost
        self.taken += 1
        p = ease_out_cubic(clamp(self.taken / 100.0, 0.0, 1.0))
        fx, fy = self.taken_from
        gx, gy = g.rect.center
        self.px, self.py = fx + (gx - fx) * p, fy + (gy - fy) * p
        self.player.center = (int(round(self.px)), int(round(self.py)))
        self.vx = 0.0
        self.speed += (self.cruise() * 0.4 - self.speed) * 0.05
        self.distance += self.speed * 0.0926 * WORLD_K
        for e in self.enemies:
            e.update(self.speed)
        settle_bikes(self.enemies)
        for hz in self.hazards:
            hz.update(self.speed)
        for it in self.items:
            it.update(self.speed)
        self.enemies = [e for e in self.enemies if -500 < e.rect.bottom and e.rect.top < HEIGHT + 30]
        self.hazards = [x for x in self.hazards if x.rect.top < HEIGHT + 30]
        self.items = [x for x in self.items if x.rect.top < HEIGHT + 30]
        if self.taken % 4 == 0:
            self.particles.append(Particle(self.player.centerx + random.uniform(-10, 10), self.player.centery,
                                           GHOST_GREEN, (gx - self.px) * 0.05, (gy - self.py) * 0.05, 18, 5, "glow"))
        self.update_effects()
        if self.taken >= 105:
            self.game_over()

    # ---------------------------------------------------------- طور السباق
    def build_racers(self):
        b = (LANES - 4) // 2
        lanes, offs = (b, b + 2, b + 3), (3.0, -3.0, 0.0)
        for (name, col, model, skill), lane, off in zip(RACERS, lanes, offs):
            r = Racer(name, col, model, skill + self.dp["skill"], lane, off)
            r.speed = self.base_speed * 0.6
            r.y = self.player.centery - r.dist * PX_PER_M - r.h / 2
            r.sync()
            self.racers.append(r)

    def lane_blocker(self, r, lane):
        x0, x1 = ROAD_X + lane * LANE_W + 8, ROAD_X + (lane + 1) * LANE_W - 8
        for e in self.enemies:
            if (e.rect.right > x0 and e.rect.left < x1 and
                    r.y - 230 < e.rect.bottom and e.rect.top < r.y + r.h + 10):
                return e
        return None

    def race_position(self):
        return 1 + sum(1 for r in self.racers if r.finished is not None or r.dist > self.distance)

    def update_race(self):
        self.race_t += 1
        base = self.base_speed + min(self.level - 1, 8) * 0.55
        rem_m = RACE_LEN - self.distance
        # لوحات نيترو على الطريق
        self.pad_cd -= 1
        if self.pad_cd <= 0 and self.race_t > 120:
            self.hazards.append(Hazard("pad", random.randint(0, LANES - 1), -80))
            self.pad_cd = int(random.randint(330, 560) * self.dp["pad"])
        # نقط تفتيش: نيترو + نقط
        cps = (400, 800, 1200, 1600, 2000)
        if self.cp_next < len(cps) and self.distance >= cps[self.cp_next]:
            self.cp_next += 1
            self.bonus += 100
            self.nitro = min(100.0, self.nitro + 40)
            self.banner, self.banner_text, self.banner_sub = 60, f"CHECKPOINT {self.cp_next}/{len(cps)}", "+100  +NITRO"
        if rem_m <= 300 and not self.final_shown:
            self.final_shown = True
            self.banner, self.banner_text, self.banner_sub = 90, "FINAL STRETCH!", "300 m TO GO"
        # السحب خلف المنافس (slipstream): بيشحن النيترو
        draft = False
        for r in self.racers:
            dy = self.player.top - r.rect.bottom
            if 0 < dy < 240 and abs(r.cx - self.player.centerx) < (r.w + self.player.w) / 2 + 6:
                draft = True
                break
        self.draft += ((1.0 if draft else 0.0) - self.draft) * 0.12
        self.sling_t = 150 if draft else max(0, self.sling_t - 1)
        if self.draft > 0.5:
            self.nitro = min(100.0, self.nitro + 0.35)
        # تغيير الترتيب
        pos = self.race_position()
        if self.last_pos and pos != self.last_pos and self.race_t > 150:
            if pos < self.last_pos:
                self.bonus += 25
                self.popup(f"OVERTAKE! P{pos}  +25", self.player.centerx, self.player.centery - 70, GREEN)
                self.bump("over")
                if self.sling_t > 0:                        # سحبت ورا منافس وطلعت قدامه
                    self.bonus += 50
                    self.nitro = min(100.0, self.nitro + 30)
                    self.bump("sling")
                    self.slowmo = max(self.slowmo, 20)
                    self.popup("SLINGSHOT! +50", self.player.centerx, self.player.centery - 100, (120, 220, 255))
            else:
                self.popup(f"P{pos}", self.player.centerx, self.player.centery - 70, RED)
        self.last_pos = pos
        lo, hi = ROAD_X + 24, ROAD_X + ROAD_W - 24
        for r in self.racers:
            delta = r.dist - self.distance                  # موجب = قدامك
            rub = clamp(-delta * 0.005, -0.04, 0.14)        # تعويض عشان السباق يفضل متقارب
            target = base * r.skill * (1 + rub)
            if RACE_LEN - r.dist < 300:
                target *= 1.04                              # المنافسين بيزوّدوا في آخر 300 متر
            # المنافس بيتناسب مع سرعتك: لو سبقته بيلحقك بسرعة أكبر منك شوية (حتى مع النيترو)
            if delta < 0 and r.stun == 0:
                skill_k = clamp(0.6 + r.skill * 0.5, 0.5, 1.1)
                chase = self.speed * (0.985 + 0.20 * clamp(-delta / 140.0, 0.0, 1.0) * skill_k)
                target = max(target, min(chase, base * r.skill * 1.55))
            elif delta > 0 and r.stun == 0:
                target = max(target, self.speed * 0.96)     # اللي قدامك مش هيفضل واقف لما تعدّي سرعتك
            r.hot = rub > 0.06                              # بيلحق: لهب من العادم
            on_screen = -150 < r.y < HEIGHT + 20
            if r.stun > 0:
                r.stun -= 1
                target *= 0.45
            elif not on_screen and random.random() < 0.0004:
                r.stun = 80                                 # غلطة بعيد عن الشاشة
            # --- تفادي العربيات
            if on_screen and r.stun == 0:
                blk = self.lane_blocker(r, r.lane)
                if blk is not None:
                    free = [l for l in range(LANES) if abs(l - r.lane) == 1 and self.lane_blocker(r, l) is None]
                    if free:
                        r.lane = random.choice(free)
                    else:
                        target *= 0.8
            # دفاع: المنافس اللي قدامك بيقفل عليك الحارة اللي رايح ناحيتها لو لزقت فيه من ورا
            if on_screen and r.stun == 0 and delta > 0:
                r.block_cd = getattr(r, "block_cd", 90) - 1
                gap_px = self.player.top - r.rect.bottom
                if r.block_cd <= 0 and 0 < gap_px < 200 and abs(r.cx - self.player.centerx) < r.w:
                    if random.random() < clamp(0.35 + (r.skill - 1.15) * 2.0, 0.1, 0.85):
                        side = 1 if self.vx > 0.3 else -1 if self.vx < -0.3 else random.choice((-1, 1))
                        nl = _lane_of(r.cx) + side
                        if 0 <= nl < LANES and self.lane_blocker(r, nl) is None:
                            r.lane = nl
                    r.block_cd = random.randint(110, 220)
            tx = lane_center(r.lane)
            ox = r.cx
            r.cx = clamp(r.cx + clamp((tx - r.cx) * 0.12, -3.5, 3.5), lo, hi)
            r.vx = r.cx - ox
            r.speed += (target - r.speed) * 0.05
            r.dist += r.speed * 0.0926 * WORLD_K
            if r.finished is None and r.dist >= RACE_LEN:
                r.finished = self.race_t
            r.y = self.player.centery - (r.dist - self.distance) * PX_PER_M - r.h / 2
            r.sync()
            if not (-150 < r.y < HEIGHT + 20):
                continue
            # --- خبطة مع عربية في الطريق
            for e in self.enemies[:]:
                if r.stun == 0 and r.rect.inflate(-6, -6).colliderect(e.rect.inflate(-6, -6)):
                    self.enemies.remove(e)
                    self.explode(e.rect.centerx, e.rect.centery, ORANGE, 14)
                    r.stun, r.speed = 45, r.speed * 0.6
            # --- احتكاك مع اللاعب
            if r.rect.inflate(-4, -4).colliderect(self.player.inflate(-8, -8)):
                sign = 1 if r.cx >= self.player.centerx else -1
                r.cx = clamp(r.cx + sign * 3.0, lo, hi)
                self.vx -= sign * 1.8
                self.speed *= 0.985
                r.speed *= 0.985
                if self.tick % 20 == 0:
                    self.shake = max(self.shake, 3)
        # --- لو في منافسين فوق بعض نبعدهم عن بعض
        for i, a in enumerate(self.racers):
            for b in self.racers[i + 1:]:
                if a.rect.inflate(-4, -4).colliderect(b.rect.inflate(-4, -4)):
                    sign = 1 if a.cx >= b.cx else -1
                    a.cx = clamp(a.cx + sign * 2.0, lo, hi)
                    b.cx = clamp(b.cx - sign * 2.0, lo, hi)
        if self.distance >= RACE_LEN:
            self.finish_race()

    def tsec(self, sec):
        """ثواني الوقت بعد ضبطها على سرعة العربية (بتتقرّب لأقرب 0.5 ثانية)."""
        return round(sec * getattr(self, "trial_k", 1.0) * 2) / 2

    def update_trial(self):
        """طور السباق ضد الوقت: وصّل لخط النهاية قبل ما الوقت يخلص. نقط التفتيش بتزوّد وقت."""
        self.trial_t += 1
        self.trial_left -= 1
        if self.distance >= TRIAL_LEN:
            self.finish_trial()
            return
        if self.trial_cp < len(TRIAL_CPS) and self.distance >= TRIAL_CPS[self.trial_cp]:
            self.trial_cp += 1
            self.trial_left += self.tsec(self.dp["t_cp"]) * FPS
            self.bonus += 50
            self.nitro = min(100.0, self.nitro + 40)
            self.banner, self.banner_text = 60, f"CHECKPOINT {self.trial_cp}/{len(TRIAL_CPS)}"
            self.banner_sub = f"+{self.tsec(self.dp['t_cp']):g} SEC  +NITRO"
            self.popup(f"+{self.tsec(self.dp['t_cp']):g}s", self.player.centerx, self.player.centery - 70, (120, 220, 255))
        if self.trial_left <= 0:
            self.trial_left = 0
            self.over_title, self.over_color = "TIME UP!", ORANGE
            self.over_sub = f"You reached {int(self.distance)} m of {TRIAL_LEN} m"
            self.game_over()

    def finish_trial(self):
        secs = self.trial_t / FPS
        left = self.trial_left / FPS
        self.bonus += 300 + int(left * 10)
        self.add_run_coins(40 + int(left))
        best = self.save.get(self.time_key(), 0.0)
        if best <= 0 or secs < best:
            self.save[self.time_key()] = round(secs, 2)
            self.trial_pb = True
        self.over_title, self.over_color = "FINISHED!", GREEN
        self.over_sub = f"Time {fmt_time(secs)}   |   {left:.1f} s to spare"
        self.clear_level()
        self.game_over(win=True)

    def finish_race(self):
        place = 1 + sum(1 for r in self.racers if r.finished is not None)
        self.place = min(place, len(self.racers) + 1)
        if self.place <= 2:
            self.clear_level()
        pts = (500, 300, 150, 50)[self.place - 1]
        gold = (50, 30, 15, 5)[self.place - 1]
        self.bonus += pts
        self.add_run_coins(gold)
        titles = {1: ("YOU WON!", GREEN), 2: ("2ND PLACE", YELLOW), 3: ("3RD PLACE", ORANGE), 4: ("4TH PLACE", RED)}
        self.over_title, self.over_color = titles[self.place]
        self.game_over(win=self.place == 1)

    @property
    def score(self):
        return int(self.distance) + self.bonus

    def theme(self):
        if self.mode == "ghost":
            return 3        # الأشباح دايماً في ليل ممطر
        return ((self.level - 1) // 2) % 4

    def toggle_rain(self):
        self.rain_override = not self.raining()

    def toggle_time_mode(self):
        self.time_mode = TIME_MODES[(TIME_MODES.index(self.time_mode) + 1) % len(TIME_MODES)]
        self.save["time_mode"] = self.time_mode
        self.write_save()

    def cruise(self):
        return (self.base_speed + min(self.level - 1, 8) * 0.55) * self.car["speed"]

    def write_save(self):
        try:
            tmp = SAVE_FILE + ".tmp"           # كتابة آمنة: ملف مؤقت ثم استبدال، فمفيش حفظ بيتلف لو الجهاز وقف فجأة
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.save, f)
            os.replace(tmp, SAVE_FILE)
        except OSError:
            pass

    def commit_selection(self):
        self.save["car"], self.save["paint"] = self.sel_car, self.sel_paint
        self.save["driver"] = self.sel_driver
        self.save["mode"] = self.mode

    def start_run(self):
        if not self.is_car_unlocked(self.sel_car):
            self.lock_msg = "LOCKED - BUY WITH COINS"
            self.lock_t = 120
            return
        self.commit_selection()
        self.write_save()
        self.reset()
        self.begin_play()

    def begin_play(self):
        """بداية الجولة على طول من غير عدّاد: العربية بتتحرك والكارت 'GO!' بيظهر."""
        self.state = "play"
        self.speed = self.cruise() * 0.6
        sub = {"classic": "", "police": "ESCAPE THE POLICE!", "race": f"FIRST TO {RACE_LEN} m WINS",
               "ghost": f"SURVIVE {self.dp.get('ghost_len', GHOST_ESCAPE_M)} m - DON'T GET TAKEN!",
               "trial": f"REACH {TRIAL_LEN} m BEFORE TIME RUNS OUT"}[self.mode]
        self.banner, self.banner_text, self.banner_sub = 70 if sub else 50, "GO!", sub

    def add_run_coins(self, amount):
        amount = max(0, int(amount))
        if amount == 0:
            return
        self.coins += amount
        self.save["coins"] = int(self.save.get("coins", 0)) + amount
        self.write_save()

    def finish_run(self):
        if self.banked:
            return
        self.banked = True
        self.earned = self.coins
        key = self.best_key()
        if self.score > self.save[key]:
            self.save[key] = self.score
            self.new_record = True
        self.write_save()

    def game_over(self, win=False):
        self.sfx.result(win, self.over_title, self.place, self.mode)
        self.state = "gameover"
        self.finish_run()
        if self.new_record:
            self.sfx.play("record", 0.9, delay=1.9)
        self.focus = 1 if self.next_level_ready() else 0

    def quit(self):
        self.commit_selection()
        self.write_save()
        self.sfx.shutdown()
        pygame.quit()
        sys.exit()

    def open_garage(self, frm, tab="driver"):
        """الجراج = السائق + السيارة + اللون. frm = الشاشة اللي هيرجع لها."""
        self.sync_selection()
        self.garage_from = frm
        self.lock_t = 0
        self.state = tab

    def close_garage(self):
        self.commit_selection()
        self.write_save()
        self.reset()
        if self.garage_from == "levels":
            self.lv_cur = DIFFS.index(self.diff())
            self.state = "levels"
        else:
            self.state = "menu"

    def garage_confirm(self):
        if self.state == "driver":
            self.state = "select"
        elif self.is_car_unlocked(self.sel_car):
            self.close_garage()
        else:
            self.lock_msg = "LOCKED - PRESS B OR CLICK BUY"
            self.lock_t = 120

    def menu_enter(self):
        i = self.focus
        if i == 0:
            self.open_modes()
        elif i == 1:
            self.open_garage("menu")
        elif i == 2:
            self.open_settings("menu")
        elif self.quit_arm > 0:
            self.quit()
        else:
            self.quit_arm = 150

    def pause_enter(self):
        i = self.focus
        if i == 0:
            self.state = "play"
        elif i == 1:
            self.open_settings("pause")
        elif i == 2:
            self.finish_run()
            self.sync_selection()
            self.start_run()
        else:
            self.finish_run()
            self.go_menu(reset=True)

    def over_items(self):
        items = [("RESTART", "restart")]
        if self.next_level_ready():
            items.append(("NEXT LEVEL", "next"))
        items += [("GARAGE", "garage"), ("MENU", "menu")]
        return items

    def over_do(self, act):
        if act == "restart":
            self.sync_selection()
            self.start_run()
        elif act == "next":
            if self.next_level_ready():
                self.save["diff"][self.mode] = DIFFS[DIFFS.index(self.diff()) + 1]
                self.sync_selection()
                self.start_run()
        elif act == "garage":
            self.open_garage("levels")
        elif act == "menu":
            self.go_menu(reset=True)

    def over_enter(self):
        items = self.over_items()
        self.over_do(items[min(self.focus, len(items) - 1)][1])

    def ui_back(self):
        """زرار الرجوع الموحّد (ESC / Backspace / كليك يمين / زرار BACK)."""
        st = self.state
        if st == "menu":
            if self.quit_arm > 0:
                self.quit()
            self.quit_arm, self.focus = 150, 3
        elif st == "modes":
            self.go_menu()
        elif st == "levels":
            self.open_modes()
        elif st in ("driver", "select"):
            self.close_garage()
        elif st == "settings":
            self.set_listen = False
            self.write_save()
            self.state = self.set_from
        elif st == "pause":
            self.state = "play"
        elif st == "gameover":
            self.go_menu(reset=True)

    def ui_move(self, dx, dy):
        """حركة موحّدة (أسهم / WASD / عجلة الماوس) حسب الشاشة الحالية."""
        st = self.state
        if st == "menu":
            if dy:
                self.focus, self.quit_arm = (self.focus + dy) % 4, 0
        elif st == "modes":
            if dy:
                self.mode_i = (self.mode_i + dy) % len(MODES)
        elif st == "levels":
            if dy:
                self.lv_cur = (self.lv_cur + dy) % len(DIFFS)
            elif dx:
                self.step_mode(dx)
        elif st == "driver":
            if dx or dy:
                self.sel_driver = (self.sel_driver + (dx or dy)) % len(DRIVERS)
        elif st == "select":
            if dx:
                self.sel_car = (self.sel_car + dx) % len(PLAYER_CARS)
            elif dy:
                self.sel_paint = (self.sel_paint + dy) % len(PAINTS)
        elif st == "pause":
            if dx or dy:
                self.focus = (self.focus + (dy or dx)) % 4
        elif st == "gameover":
            if dx or dy:
                self.focus = (self.focus + (dy or dx)) % len(self.over_items())
        elif st == "settings":
            n = self.set_rows_n()
            if dy:
                self.set_row = (self.set_row + dy) % n

    def ui_act(self, a, arg, pos):
        """تنفيذ ضغطة على عنصر (زرار / كارت) مسجّل في الرسم."""
        if a == "back":
            self.ui_back()
        elif a == "menu_item":
            self.focus = arg
            self.menu_enter()
        elif a == "mode_pick":
            self.pick_mode(arg)
        elif a == "step_mode":
            self.step_mode(arg)
        elif a == "lv_pick":
            self.lv_cur = arg                      # كليك على ليفل مفتوح = يبدأ فورًا، ومقفول = بيعرض سبب القفل
            self.lv_enter()
        elif a == "start":
            self.lv_enter()
        elif a == "garage":
            self.open_garage("levels")
        elif a == "tab":
            self.state = ("driver", "select")[arg]
            self.lock_t = 0
        elif a == "drv_step":
            self.sel_driver = (self.sel_driver + arg) % len(DRIVERS)
        elif a == "drv_pick":
            self.sel_driver = arg
        elif a == "car_step":
            self.sel_car = (self.sel_car + arg) % len(PLAYER_CARS)
        elif a == "car_pick":
            self.sel_car = arg
        elif a == "paint_pick":
            self.sel_paint = arg
        elif a == "garage_confirm":
            self.garage_confirm()
        elif a == "buy":
            self.buy_selected_car()
        elif a == "set_tab":
            self.set_tab, self.set_row, self.set_slot, self.set_listen = arg, 0, 0, False
        elif a == "set_row":
            self.set_row, self.set_listen = arg, False
        elif a == "gfx":
            self.set_row, self.set_listen = arg[0], False
            self.change_gfx(arg[0], arg[1])
        elif a == "aud":
            self.set_row, self.set_listen = arg[0], False
            self.change_aud(arg[0], arg[1])
        elif a == "aud_set":                               # كليك على شريط مستوى الصوت
            i, bx, bw = arg
            self.set_row = i
            frac = clamp((pos[0] - bx) / float(bw), 0.0, 1.0)
            self.sfx.set_vol(BUS_ORDER[i - 1], int(round(frac * 100.0 / BUS_STEP)) * BUS_STEP)
            self.write_save()
        elif a == "bind":
            self.set_row, self.set_slot, self.set_listen, self.set_msg = arg[0], arg[1], True, ""
        elif a == "set_reset":
            self.set_row = len(ACTIONS)
            self.save["keys"] = {k: list(v) for k, v in DEFAULT_KEYS.items()}
            self.set_msg = "Controls reset to defaults"
            self.write_save()
        elif a == "pause_item":
            self.focus = arg
            self.pause_enter()
        elif a == "over_item":
            self.focus = arg
            self.over_enter()

    # ---------------------------------------------------------- الإعدادات
    def held(self, keys, action):
        if action in self.touch_held:
            return True
        return any(k is not None and keys[k] for k in self.save["keys"][action])

    def toggle_fullscreen(self):
        pygame.display.toggle_fullscreen()
        self.save["fullscreen"] = not self.save["fullscreen"]
        self.write_save()

    def open_settings(self, frm):
        self.set_tab, self.set_row, self.set_slot, self.set_listen, self.set_msg = 0, 0, 0, False, ""
        self.set_from = frm
        self.state = "settings"

    def gfx_rows(self):
        rain = {None: "AUTO", True: "ON", False: "OFF"}[self.rain_override]
        lang_label = "Language / اللغة" if LANG == "en" else "اللغة / Language"
        return [(lang_label, "English" if LANG == "en" else "العربية"),
                ("Display", "FULLSCREEN" if self.save["fullscreen"] else "WINDOWED"),
                ("Effects", "LOW (smooth)" if LOW_FX else "HIGH (full)"),
                ("Time of day", self.time_mode.upper()),
                ("Rain", rain),
                ("Screen shake", "ON" if self.save["shake"] else "OFF"),
                ("Show FPS", "ON" if self.save["show_fps"] else "OFF"),
                ("Cinematic look", "ON" if self.save["cinema"] else "OFF")]

    def toggle_language(self):
        new = "ar" if LANG == "en" else "en"
        if not set_lang(new):
            self.set_msg = "No Arabic font found on this system"
            return
        self.save["lang"] = new
        self._tcache.clear()
        self._spcache.clear()
        self.write_save()

    def toggle_sound(self):
        """M = كتم / تشغيل الصوت (من أي شاشة)."""
        on = self.sfx.toggle()
        self.toast, self.toast_t = ("SOUND ON" if on else "SOUND OFF"), 90
        self.write_save()

    # ---------------------------------------------------------- إعدادات الصوت (SETTINGS > AUDIO)
    def aud_rows(self):
        rows = [("Sound", "ON" if self.sfx.enabled else "OFF", None)]
        for b in BUS_ORDER:
            rows.append((BUS_LABEL[b], f"{self.sfx.vol[b]}%", b))
        rows.append(("Sound test", "PRESS ENTER", None))
        return rows

    def set_rows_n(self):
        return (len(self.gfx_rows()), len(ACTIONS) + 1, len(BUS_ORDER) + 2)[self.set_tab]

    def change_aud(self, row, d):
        if row == 0:
            self.sfx.set_enabled(not self.sfx.enabled)
        elif 1 <= row <= len(BUS_ORDER):
            self.sfx.adjust_vol(BUS_ORDER[row - 1], d * BUS_STEP)
        else:
            self.sfx.test_sound()
        self.write_save()

    def change_gfx(self, row, d):
        global LOW_FX
        if row == 0:
            self.toggle_language()
            return
        row -= 1
        if row == 0:
            self.toggle_fullscreen()
            return
        if row == 1:
            LOW_FX = not LOW_FX
            self.save["low_fx"] = LOW_FX
            self.save["gfx_mode_version"] = 2
        elif row == 2:
            self.time_mode = TIME_MODES[(TIME_MODES.index(self.time_mode) + d) % len(TIME_MODES)]
            self.save["time_mode"] = self.time_mode
        elif row == 3:
            opts = [None, True, False]
            self.rain_override = opts[(opts.index(self.rain_override) + d) % 3]
        elif row == 4:
            self.save["shake"] = not self.save["shake"]
        elif row == 5:
            self.save["show_fps"] = not self.save["show_fps"]
        elif row == 6:
            self.save["cinema"] = not self.save["cinema"]
        self.write_save()

    def bind_key(self, k):
        """بيتنفّذ لما اللاعب يدوس مفتاح جديد لفعل معيّن."""
        self.set_listen = False
        if k == pygame.K_ESCAPE:
            self.set_msg = ""
            return
        if k in RESERVED_KEYS:
            self.set_msg = "That key is reserved - pick another"
            return
        act, slot = ACTIONS[self.set_row][0], self.set_slot
        keys = self.save["keys"]
        old = keys[act][slot]
        for a in keys:
            for i in (0, 1):
                if keys[a][i] == k and (a, i) != (act, slot):
                    if old is None and i == 0:
                        self.set_msg = "That key is the main key of another action"
                        return
                    keys[a][i] = old                   # تبديل: المفتاح القديم يروح للفعل التاني
        keys[act][slot] = k
        self.set_msg = f"{ACTIONS[self.set_row][1]}  =  {key_label(k)}"
        self.write_save()

    def settings_key(self, k):
        gfx, aud = self.set_tab == 0, self.set_tab == 2
        n = self.set_rows_n()
        self.set_msg = ""
        if k == pygame.K_ESCAPE:
            self.write_save()
            self.state = self.set_from
            return
        if k in (pygame.K_TAB, pygame.K_q, pygame.K_e):
            self.set_tab, self.set_row, self.set_slot = (self.set_tab + (-1 if k == pygame.K_q else 1)) % 3, 0, 0
        elif k in (pygame.K_UP, pygame.K_w):
            self.set_row = (self.set_row - 1) % n
        elif k in (pygame.K_DOWN, pygame.K_s):
            self.set_row = (self.set_row + 1) % n
        elif k in (pygame.K_LEFT, pygame.K_a, pygame.K_RIGHT, pygame.K_d):
            d = -1 if k in (pygame.K_LEFT, pygame.K_a) else 1
            if gfx:
                self.change_gfx(self.set_row, d)
            elif aud:
                self.change_aud(self.set_row, d)
            else:
                self.set_slot = 1 - self.set_slot
        elif k in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
            if gfx:
                self.change_gfx(self.set_row, 1)
            elif aud:
                if self.set_row in (0, len(BUS_ORDER) + 1):
                    self.change_aud(self.set_row, 1)
            elif self.set_row == len(ACTIONS):
                self.save["keys"] = {a: list(v) for a, v in DEFAULT_KEYS.items()}
                self.set_msg = "Controls reset to defaults"
                self.write_save()
            else:
                self.set_listen = True
        elif k in (pygame.K_BACKSPACE, pygame.K_DELETE):
            if self.set_tab == 1 and self.set_row < len(ACTIONS) and self.set_slot == 1:
                self.save["keys"][ACTIONS[self.set_row][0]][1] = None
                self.write_save()

    # ---------------------------------------------------------- الإدخال
    def hover_at(self, pos):
        """الماوس بيحرّك التحديد (focus) على العنصر اللي تحته."""
        if self.set_listen:
            return
        for r, _, _, hov in reversed(self.hots):
            if hov and r.collidepoint(pos):
                setattr(self, hov[0], hov[1])
                return

    def handle_mouse(self, pos, button):
        if button == 3:                                  # كليك يمين = رجوع
            if self.state in ("modes", "levels", "driver", "select", "settings", "pause", "gameover"):
                self.ui_back()
            return
        if button != 1:
            return
        if self.state == "welcome":
            self.go_menu()
            return
        st0 = self.state
        for r, act, arg, hov in reversed(self.hots):
            if r.collidepoint(pos):
                if hov:
                    setattr(self, hov[0], hov[1])
                self.ui_act(act, arg, pos)
                break
        if self.state != st0:
            self.hots = []                               # عشان ضغطة تانية في نفس الفريم ما تتنفذش على شاشة قديمة

    # ---------------------------------------------------------- اللمس (موبايل)
    def touch_buttons(self):
        """أماكن أزرار اللمس: اسم -> Rect (إحداثيات اللعبة)."""
        W, H = WIDTH, HEIGHT
        m, base = 24, H - 96                      # الحافة + خط القاع (فوق لوحات العدّادات)
        pw, ph = 250, 112
        gas = pygame.Rect(W - m - 96, base - 140, 96, 140)
        brake = pygame.Rect(gas.x - 14 - 80, base - 110, 80, 110)
        return {"left": pygame.Rect(m, base - ph, pw // 2, ph),
                "right": pygame.Rect(m + pw // 2, base - ph, pw // 2, ph),
                "brake": brake, "up": gas,
                "nitro": pygame.Rect(gas.centerx - 42, gas.y - 14 - 84, 84, 84),
                "pause": pygame.Rect(W // 2 - 32, 12, 64, 34)}

    def finger_pos(self, e):
        """إحداثيات الإصبع (0..1 من النافذة) -> إحداثيات اللعبة (مع حساب الأشرطة السودا لو فيه)."""
        W, H = self.screen.get_size()
        try:
            ww, wh = pygame.display.get_window_size()
            sc = min(ww / float(W), wh / float(H))
            ox, oy = (ww - W * sc) / 2.0, (wh - H * sc) / 2.0
            return ((e.x * ww - ox) / sc, (e.y * wh - oy) / sc)
        except Exception:
            return (e.x * W, e.y * H)

    def touch_hit(self, pos, slack=1.0):
        """أقرب زرار تحت الإصبع (مع هامش أمان حوالين كل زرار)."""
        best = None
        for name, r in self.touch_buttons().items():
            if r.inflate(20, 24).collidepoint(pos):
                d = math.hypot(pos[0] - r.centerx, pos[1] - r.centery)
                if best is None or d < best[0]:
                    best = (d, name)
        return best[1] if best else None

    def touch_pause(self):
        self.fingers.clear()
        self.touch_held = set()
        self.focus = 0
        self.state = "pause"

    def touch_event(self, e):
        t = e.type
        fdown = getattr(pygame, "FINGERDOWN", None)
        fmove = getattr(pygame, "FINGERMOTION", None)
        fup = getattr(pygame, "FINGERUP", None)
        if fdown is not None and t in (fdown, fmove, fup):
            self._finger_seen = True
            self.touch_on = True
            fid = getattr(e, "finger_id", 0)
            if t == fup:
                self.fingers.pop(fid, None)
                return
            if self.state != "play":
                return
            pos = self.finger_pos(e)
            if t == fdown and self.touch_hit(pos) == "pause":
                self.touch_pause()
                return
            self.fingers[fid] = pos
            return
        if self._finger_seen or not self.touch_on:
            return
        # بديل لو الجهاز مبيبعتش أحداث أصابع: الماوس = إصبع واحد
        if t == pygame.MOUSEBUTTONDOWN and e.button == 1 and self.state == "play":
            if self.touch_hit(e.pos) == "pause":
                self.touch_pause()
            else:
                self.fingers["m"] = e.pos
        elif t == pygame.MOUSEMOTION and "m" in self.fingers:
            self.fingers["m"] = e.pos
        elif t == pygame.MOUSEBUTTONUP and e.button == 1:
            self.fingers.pop("m", None)

    # ---- رسم أزرار اللمس (شكل زجاجي: تدرّج + لمعة + حدود ملوّنة + ضغط)
    @staticmethod
    def _mixc(a, b, k):
        return (int(a[0] + (b[0] - a[0]) * k), int(a[1] + (b[1] - a[1]) * k), int(a[2] + (b[2] - a[2]) * k))

    def _glass(self, w, h, rad, accent, on, dim=False):
        mask = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(mask, (255, 255, 255, 255), (0, 0, w, h), border_radius=rad)
        body = pygame.Surface((w, h), pygame.SRCALPHA)
        base = (16, 20, 32)
        for y in range(h):
            t = y / float(max(1, h - 1))
            col = self._mixc(base, accent, (0.55 - 0.25 * t) if on else 0.07)
            col = self._mixc(col, (255, 255, 255), max(0.0, 1.0 - t / 0.5) * 0.16)      # لمعة زجاج من فوق
            a = int((170 - 50 * t) if on else (105 - 30 * t))
            pygame.draw.line(body, col + (a,), (0, y), (w, y))
        body.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        img = pygame.Surface((w, h), pygame.SRCALPHA)
        img.blit(body, (0, 0))
        ring = (110, 116, 130) if dim else accent
        pygame.draw.rect(img, ring + ((255 if on else 150),), (0, 0, w, h), width=3 if on else 2, border_radius=rad)
        pygame.draw.rect(img, (255, 255, 255, 38), (3, 3, w - 6, h - 6), width=1, border_radius=max(2, rad - 3))
        return img

    @staticmethod
    def _chev(img, cx, cy, d, size, col, wd=6):
        s = size
        pts = {"l": [(cx + s * 0.5, cy - s), (cx - s * 0.5, cy), (cx + s * 0.5, cy + s)],
               "r": [(cx - s * 0.5, cy - s), (cx + s * 0.5, cy), (cx - s * 0.5, cy + s)],
               "u": [(cx - s, cy + s * 0.5), (cx, cy - s * 0.5), (cx + s, cy + s * 0.5)],
               "d": [(cx - s, cy - s * 0.5), (cx, cy + s * 0.5), (cx + s, cy - s * 0.5)]}[d]
        pts = [(int(x), int(y)) for x, y in pts]
        pygame.draw.lines(img, col, False, pts, wd)
        for q in pts:                                            # أطراف مدوّرة
            pygame.draw.circle(img, col, q, wd // 2)

    def _label(self, img, txt, cx, cy, col):
        f = getattr(self, "_touch_font", None)
        if f is None:
            f = self._touch_font = pygame.font.Font(None, 21)
        t = f.render(txt, True, col)
        img.blit(t, t.get_rect(center=(cx, cy)))

    def _touch_img(self, name, on, extra=False):
        R = self.touch_buttons()
        if name == "pad":
            w, h = R["left"].w * 2, R["left"].h
            img = self._glass(w, h, h // 2, (225, 232, 245), False)
            if on:                                               # on = ("left"|"right"|None)
                hl = pygame.Surface((w, h), pygame.SRCALPHA)
                x0 = 0 if on == "left" else w // 2
                hl.fill((255, 255, 255, 62), (x0, 0, w // 2, h))
                mask = pygame.Surface((w, h), pygame.SRCALPHA)
                pygame.draw.rect(mask, (255, 255, 255, 255), (0, 0, w, h), border_radius=h // 2)
                hl.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
                img.blit(hl, (0, 0))
            pygame.draw.line(img, (255, 255, 255, 60), (w // 2, int(h * 0.2)), (w // 2, int(h * 0.8)), 2)
            for side, cx in (("left", w // 4), ("right", 3 * w // 4)):
                c = (255, 255, 255, 255) if on == side else (225, 232, 245, 200)
                self._chev(img, cx, h // 2, "l" if side == "left" else "r", 17, c, 7)
            return img
        w, h = R[name].w, R[name].h
        if name == "up":
            ac = (80, 225, 125)
            img = self._glass(w, h, 24, ac, on)
            c = ac + (255,) if on else (235, 255, 240, 220)
            self._chev(img, w // 2, int(h * 0.20), "u", 13, c, 6)
            self._chev(img, w // 2, int(h * 0.20) + 22, "u", 13, c, 6)
            for i in range(4):
                pygame.draw.line(img, ac + (120 if on else 70,), (int(w * 0.24), int(h * 0.56) + i * 12),
                                 (int(w * 0.76), int(h * 0.56) + i * 12), 3)
            self._label(img, "GAS", w // 2, h - 16, (255, 255, 255, 230))
        elif name == "brake":
            ac = (255, 96, 96)
            img = self._glass(w, h, 20, ac, on)
            c = ac + (255,) if on else (255, 236, 236, 220)
            self._chev(img, w // 2, int(h * 0.24), "d", 12, c, 6)
            for i in range(3):
                pygame.draw.line(img, ac + (120 if on else 70,), (int(w * 0.24), int(h * 0.48) + i * 11),
                                 (int(w * 0.76), int(h * 0.48) + i * 11), 3)
            self._label(img, "BRAKE", w // 2, h - 15, (255, 255, 255, 230))
        elif name == "nitro":
            ac = (75, 195, 255)
            img = self._glass(w, h, w // 2, ac, on and not extra, dim=extra)
            c = (150, 156, 170, 200) if extra else (255, 255, 255, 255) if on else (190, 235, 255, 235)
            k = w * 0.2
            cx, cy = w // 2, h // 2
            pts = [(cx + k * 0.35, cy - k * 1.45), (cx - k * 0.85, cy + k * 0.1), (cx - k * 0.05, cy + k * 0.1),
                   (cx - k * 0.35, cy + k * 1.45), (cx + k * 0.85, cy - k * 0.1), (cx + k * 0.05, cy - k * 0.1)]
            pygame.draw.polygon(img, c, [(int(x), int(y)) for x, y in pts])
        else:                                                    # pause
            img = self._glass(w, h, h // 2, (235, 238, 245), on)
            c = (255, 255, 255, 255) if on else (235, 238, 245, 220)
            pygame.draw.rect(img, c, (w // 2 - 9, 9, 5, h - 18), border_radius=2)
            pygame.draw.rect(img, c, (w // 2 + 4, 9, 5, h - 18), border_radius=2)
        return img

    def draw_touch(self):
        """بيرسم أزرار التحكم على الشاشة."""
        s, R, held = self.screen, self.touch_buttons(), self.touch_held
        cache = self._touch_cache
        side = "left" if "left" in held and "right" not in held else "right" if "right" in held and "left" not in held else None
        pad = R["left"].union(R["right"])
        key = ("pad", side)
        if key not in cache:
            cache[key] = self._touch_img("pad", side)
        s.blit(cache[key], pad.topleft)
        nitro_empty = self.nitro <= 2
        for name in ("brake", "up", "nitro", "pause"):
            on = name in held
            extra = nitro_empty if name == "nitro" else False
            key = (name, on, extra)
            if key not in cache:
                cache[key] = self._touch_img(name, on, extra)
            r = R[name]
            s.blit(cache[key], (r.x, r.y + (3 if on else 0)))
        # حلقة مستوى النيترو حوالين الزرار
        r = R["nitro"].inflate(12, 12)
        frac = clamp(self.nitro / 100.0, 0.0, 0.999)
        pygame.draw.circle(s, (255, 255, 255, 40) if False else (60, 70, 90), r.center, r.w // 2, 2)
        if frac > 0.01:
            col = (255, 150, 60) if self.boosting else (75, 195, 255)
            pygame.draw.arc(s, col, r, math.pi / 2 - frac * math.tau, math.pi / 2, 5)

    def handle_events(self):
        self._events = pygame.event.get()
        if self.state != "play" and self.fingers:
            self.fingers.clear()
        wl = getattr(pygame, "WINDOWFOCUSLOST", None)
        for e in self._events:
            self.touch_event(e)
            if wl is not None and e.type == wl and self.state == "play" and self.touch_on:
                self.touch_pause()                           # الموبايل خرج من اللعبة = إيقاف مؤقت
        self._handle_events_core()
        if self.state != "play":
            self.fingers.clear()
        held = set()
        if self.state == "play":
            for pos in self.fingers.values():
                n = self.touch_hit(pos)
                if n and n != "pause":
                    held.add(n)
        self.touch_held = held

    def _handle_events_core(self):
        for e in self._events:
            if e.type == pygame.QUIT:
                self.quit()
            if e.type == pygame.MOUSEMOTION:
                self.mouse = e.pos
                self.hover_at(e.pos)
                continue
            if e.type == pygame.MOUSEBUTTONDOWN:
                self.mouse = e.pos
                self.handle_mouse(e.pos, e.button)
                continue
            if e.type == pygame.MOUSEWHEEL:
                if self.state == "select":
                    self.ui_move(-e.y, 0)
                else:
                    self.ui_move(0, -e.y)
                continue
            if e.type != pygame.KEYDOWN:
                continue
            k, st = e.key, self.state
            if k == getattr(pygame, "K_AC_BACK", -1):
                k = pygame.K_ESCAPE
            if st == "settings" and self.set_listen:
                self.bind_key(k)
                continue
            if k == pygame.K_m:
                self.toggle_sound()
                continue
            if k in (pygame.K_F11, pygame.K_f):
                self.toggle_fullscreen()
                continue
            if k == pygame.K_t:
                self.toggle_time_mode()
                continue
            if k == pygame.K_y:
                self.toggle_rain()
                continue
            if k == pygame.K_l and st in ("welcome", "menu", "modes", "levels"):
                self.toggle_language()
                continue
            enter = k in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE)
            back = k in (pygame.K_ESCAPE, pygame.K_BACKSPACE)
            mv = KEY_MOVES.get(k)
            if st == "welcome":
                if k in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.go_menu()
            elif st == "menu":
                if mv:
                    self.ui_move(*mv)
                elif enter:
                    self.menu_enter()
                elif k == pygame.K_g:
                    self.open_garage("menu")
                elif k == pygame.K_o:
                    self.open_settings("menu")
                elif k in NUM_KEYS:
                    self.pick_mode(NUM_KEYS.index(k))
                elif k == pygame.K_ESCAPE:
                    self.ui_back()
            elif st == "modes":
                if mv:
                    self.ui_move(*mv)
                elif enter:
                    self.pick_mode(self.mode_i)
                elif k in NUM_KEYS:
                    self.pick_mode(NUM_KEYS.index(k))
                elif k == pygame.K_o:
                    self.open_settings("modes")
                elif back:
                    self.ui_back()
            elif st == "levels":
                if k in (pygame.K_q, pygame.K_e):
                    self.step_mode(-1 if k == pygame.K_q else 1)
                elif mv:
                    self.ui_move(*mv)
                elif enter:
                    self.lv_enter()
                elif k in (pygame.K_1, pygame.K_2, pygame.K_3):
                    self.lv_cur = k - pygame.K_1
                elif k == pygame.K_g:
                    self.open_garage("levels")
                elif k == pygame.K_o:
                    self.open_settings("levels")
                elif back:
                    self.ui_back()
            elif st in ("driver", "select"):
                if k == pygame.K_TAB:
                    self.state = "select" if st == "driver" else "driver"
                elif k == pygame.K_q:
                    self.state = "driver"
                elif k == pygame.K_e:
                    self.state = "select"
                elif mv:
                    self.ui_move(*mv)
                elif enter:
                    self.garage_confirm()
                elif k == pygame.K_b and st == "select":
                    self.buy_selected_car()
                elif back:
                    self.ui_back()
            elif st == "settings":
                self.settings_key(k)
            elif st == "play":
                if k == pygame.K_ESCAPE or k in self.save["keys"]["pause"]:
                    self.focus = 0
                    self.state = "pause"
            elif st == "pause":
                if mv:
                    self.ui_move(*mv)
                elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.pause_enter()
                elif k == pygame.K_ESCAPE or k in self.save["keys"]["pause"]:
                    self.state = "play"
                elif k == pygame.K_o:
                    self.open_settings("pause")
                elif k == pygame.K_r:
                    self.focus = 2
                    self.pause_enter()
                elif k == pygame.K_q:
                    self.focus = 3
                    self.pause_enter()
            elif st == "gameover":
                if mv:
                    self.ui_move(*mv)
                elif k in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.over_enter()
                elif k == pygame.K_r:
                    self.over_do("restart")
                elif k == pygame.K_n:
                    self.over_do("next")
                elif k == pygame.K_c:
                    self.over_do("garage")
                elif k in (pygame.K_q, pygame.K_ESCAPE):
                    self.over_do("menu")

    # ---------------------------------------------------------- المؤثرات
    def explode(self, x, y, color, n=18):
        for _ in range(n):
            a, sp = random.uniform(0, math.tau), random.uniform(1, 5)
            self.particles.append(Particle(x, y, color, math.cos(a) * sp, math.sin(a) * sp,
                                           random.randint(15, 35), 6, "glow"))
        for _ in range(max(2, n // 4)):
            self.particles.append(Particle(x, y, (70, 70, 74), random.uniform(-1, 1), random.uniform(-1, 1),
                                           40, 9, "smoke", 1.4))

    def crash_fx(self, x, y, big=False):
        """تصادم أواقعي: شظايا سودة ودخان تقيل بيفضل شوية."""
        self.sfx.event("crash_big" if big else "crash", clamp((x - WIDTH / 2) / (ROAD_W / 2), -1.0, 1.0))
        for _ in range(10):
            a, sp = random.uniform(0, math.tau), random.uniform(1.5, 6)
            self.particles.append(Particle(x, y, (36, 36, 40), math.cos(a) * sp, math.sin(a) * sp,
                                           random.randint(20, 38), 4, "dot"))
        for _ in range(4):
            self.particles.append(Particle(x + random.uniform(-10, 10), y + random.uniform(-6, 6), (58, 58, 62),
                                           random.uniform(-0.6, 0.6), random.uniform(0.3, 1.4), 70, 10, "smoke", 2.4))

    def popup(self, text, x, y, color=WHITE):
        self.sfx.popup(text, clamp((x - WIDTH / 2) / (ROAD_W / 2), -1.0, 1.0))
        if not SHOW_POPUPS:
            return
        self.texts.append([text, x, y, 50, color])

    # ---------------------------------------------------------- التوليد
    def make_enemy(self, lane, cruise):
        r = random.random()
        if random.random() < 0.26:
            return Bike(lane, cruise * random.uniform(0.30, 0.62),
                        random.choice([(205, 35, 45), (40, 100, 225), (245, 196, 35), (45, 165, 85),
                                       (245, 120, 28), (232, 234, 240), (125, 65, 200), (35, 185, 210)]))
        if self.level >= 2 and r < 0.11:
            kind, f = "truck", random.uniform(0.12, 0.30)
        elif self.level >= 3 and r < 0.16:
            kind, f = "bus", random.uniform(0.14, 0.30)
        elif self.level >= 2 and r < 0.28:
            kind, f = "van", random.uniform(0.20, 0.40)
        elif self.level >= 2 and r < 0.46:
            kind, f = random.choice(("sport", "super", "muscle")), random.uniform(0.62, 0.85)
        else:
            kind, f = random.choice(("sedan", "hatch", "suv", "sedan", "hatch", "taxi", "pickup")), random.uniform(0.25, 0.62)
        color = random.choice(TRAFFIC_COLORS)
        if kind == "taxi":
            color = (245, 196, 35)
        elif kind == "bus":
            color = random.choice(((205, 35, 45), (40, 100, 225), (45, 165, 85), (245, 120, 28)))
        if kind == "van":
            color = random.choice(((235, 235, 240), (222, 222, 228), (60, 110, 200)))
        return Enemy(lane, kind, cruise * f, color)

    def spawn_wave(self):
        lanes = list(range(LANES))
        random.shuffle(lanes)
        cruise, lvl, used = self.cruise(), self.level, []
        if lvl >= 3 and random.random() < 0.12:
            span = 2 + (LANES - 4) // 4
            lane = random.randint(0, LANES - span)
            self.enemies.append(Barrier(lane, span))
            used = list(range(lane, lane + span))
        else:
            r = random.random()
            n = 1
            if lvl >= 2 and r < self.dp["p2"]:
                n = 2
            if lvl >= 6 and r < 0.20:
                n = 3
            n = min(n + (LANES - 4) // 3, LANES - 1)
            for lane in lanes[:n]:
                self.enemies.append(self.make_enemy(lane, cruise))
                used.append(lane)
        free = [lane for lane in lanes if lane not in used]
        if not free:
            return
        lane, r = free[0], random.random()
        p_fuel = 0.0 if self.mode in ("race", "ghost", "trial") else 0.16 if self.fuel < 60 else 0.05
        c1 = 0.40
        c2 = c1 + p_fuel
        c3 = c2 + 0.10
        c4 = c3 + (0.18 if lvl >= 2 else 0.0)
        if r < c1:
            for i in range(random.randint(3, 5)):
                self.items.append(Item("coin", lane, -30 - i * 42))
        elif r < c2:
            self.items.append(Item("fuel", lane, -30))
        elif r < c3:
            kinds = ["shield", "magnet", "nitro", "double"] + (["heart"] if self.lives < 5 else [])
            self.items.append(Item(random.choice(kinds), lane, -30))
        elif r < c4:
            self.hazards.append(Hazard(random.choice(["oil", "cone", "pothole"]), lane, -40))

    # ---------------------------------------------------------- التحديث
    def update_effects(self):
        for p in self.particles:
            p.update()
        self.particles = [p for p in self.particles if p.life > 0][-300:]
        for t in self.texts:
            t[2] -= 0.8
            t[3] -= 1
        self.texts = [t for t in self.texts if t[3] > 0]
        if self.shake:
            self.shake -= 1
        if self.banner:
            self.banner -= 1

    def update(self):
        """غلاف حوالين التحديث الأساسي: بيضاعف نقط البونص وقت x2 وبيضيف مؤثرات الضرر والكلاكسات."""
        b0 = self.bonus
        self._update_core()
        if self.dbl > 0 and self.bonus > b0:
            self.bonus += self.bonus - b0
        if self.state == "play" and not self.taken:
            self.damage_fx()
            self.honk_fx()
            self.update_missions()
            kmh = self.speed * 20 * WORLD_K
            if kmh > 1:
                self.top_kmh = max(self.top_kmh, kmh)
                self.avg_sum += kmh
                self.avg_n += 1

    def damage_fx(self):
        """دخان من الكبوت (وشرر لما تفضل روح واحدة) كل ما العربية تتضرر."""
        if self.lives >= self.max_lives:
            return
        crit = self.lives <= 1 and self.max_lives > 1
        if self.tick % (3 if crit else 6):
            return
        x, y = self.player.centerx + random.uniform(-8, 8), self.player.top + 10
        self.particles.append(Particle(x, y, (34, 34, 38) if crit else (122, 122, 128), random.uniform(-0.3, 0.3),
                                       random.uniform(2.0, 3.4), 34, 7 if crit else 5, "smoke", 2.2))
        if crit and self.tick % 12 == 0:
            self.particles.append(Particle(x, y, (255, 170, 60), random.uniform(-1.5, 1.5), random.uniform(0.5, 2.5), 12, 4, "glow"))

    def honk_fx(self):
        """السواقين بيزمّروا لو لزقت فيهم من ورا (شكل بس)."""
        if self.mode == "ghost" or self.tick % 6:
            return
        p = self.player
        for e in self.enemies:
            if e.kind == "barrier":
                continue
            cd = getattr(e, "honk_cd", 0)
            if cd > 0:
                e.honk_cd = cd - 6
                continue
            gap = p.top - e.rect.bottom
            if abs(e.rect.centerx - p.centerx) < LANE_W * 0.55 and 0 < gap < 46 and e.rect.top > 24 \
                    and self.speed > e.speed + 0.8:
                e.honk_cd = 240
                self.popup("PIP PIP!" if e.kind == "bike" else "BEEP!", e.rect.centerx, e.rect.y - 4, (255, 226, 92))
                for sx in (-1, 1):
                    self.particles.append(Particle(e.rect.centerx + sx * (e.rect.w // 2 + 2), e.rect.y + 8, (255, 232, 130),
                                                   sx * 1.8, -0.3, 10, 3, "dot"))
                break

    def _update_core(self):
        if self.taken:
            self.update_taken()
            return
        keys = pygame.key.get_pressed()
        left, right = self.held(keys, "left"), self.held(keys, "right")
        up, down = self.held(keys, "up"), self.held(keys, "down")
        dx = int(bool(right)) - int(bool(left))
        self.braking = bool(down) and not up

        # --- التوجيه: مدخل ناعم + حساسية حسب السرعة + جريب حسب الطقس + درفت
        h = self.car["handling"]
        cruise = self.cruise()
        sf = clamp(self.speed / (cruise * 1.5), 0.0, 1.0)
        env = self.road_grip()
        if env != self._grip_prev:
            if self.tick > 90:
                self.popup("ICY ROAD - LESS GRIP!" if env < 0.7 else "WET ROAD - LESS GRIP!" if env < 1.0 else "GRIP BACK",
                           WIDTH // 2, 250, (150, 210, 255) if env < 1.0 else GREEN)
            self._grip_prev = env
        self.steer += (dx - self.steer) * (0.42 if dx else 0.45)          # عجلة القيادة بترجع/تلف بالتدريج
        # درفت: بيشتغل بس لما تدوس النيترو + اتجاه وانت سريع. التحرك العادي يمين/شمال = قيادة عادية بدون درفت
        nitro_held = bool(self.held(keys, "nitro")) and self.nitro > 2
        fast = self.speed > cruise * 0.6 and self.slip == 0
        keep = self.drift_t > 0 and abs(self.vx) > 1.2          # لو سبت الاتجاه والنيترو لسه، العربية تكمّل تنزلق وتهدى
        self.drifting = nitro_held and fast and (dx != 0 or keep)
        self.hard_drift = self.drifting
        if self.drifting:
            self.drift_t += 1
            if dx:
                self.drift_dir = dx
            self.nitro = min(100.0, self.nitro + 0.12)
            if self.drift_t == 1:
                self.popup("DRIFT!", int(self.px), int(self.py) - 60, (255, 170, 60))
        elif self.drift_t:
            self.end_drift()
        self.drift_k += ((1.0 if self.drifting else 0.0) - self.drift_k) * (0.10 if self.drifting else 0.07)   # دخول/خروج تدريجي
        k = self.drift_k
        maxv = 6.5 * h * (1.0 + 0.15 * k)
        if self.slip > 0:
            self.slip -= 1
            self.vx = (self.vx + self.slip_dir * 0.25 + dx * 0.9 * h * 0.4) * 0.90
            if self.tick % 2 == 0:
                self.particles.append(Particle(self.px + random.uniform(-12, 12), self.player.bottom - 4,
                                               (150, 150, 150), 0, 2.0, 22, 6, "smoke", 1.2))
        else:
            grip = clamp(self.speed / (cruise * 0.9), 0.65, 1.0)           # التوجيه أضعف وانت بطيء
            auth = 1.0 - 0.18 * sf                                         # أقل حساسية في السرعات العالية
            damp = 0.78 + (1.0 - env) * 0.2                                # مبلول/تلج: استجابة أبطأ وانزلاق أطول
            vx_n = (self.vx + self.steer * 1.15 * h * grip * auth * env * (1.0 - damp) / 0.12) * damp
            if k > 0.01:
                vx_d = (self.vx + self.steer * 1.05 * h * grip) * 0.95     # انزلاق جانبي ناعم
                self.vx = vx_n * (1.0 - k) + vx_d * k                      # مزج تدريجي بين القيادة العادية والدرفت
            else:
                self.vx = vx_n
        self.vx = clamp(self.vx, -maxv, maxv)
        ang_t = self.slip_dir * 22.0 * (self.slip / 70.0) if self.slip > 0 else self.drift_dir * 18.0 * self.drift_k
        self.slip_ang += (ang_t - self.slip_ang) * 0.10                    # زاوية الانزلاق (شكل)
        self.px += self.vx * LAT_K
        half = self.player.width // 2 + 4
        lo, hi = ROAD_X + half, ROAD_X + ROAD_W - half
        if self.px < lo or self.px > hi:
            wall = -1 if self.px < lo else 1
            hard = abs(self.vx)
            if hard > 2.0:                            # شرار من الاحتكاك بالرصيف
                for _ in range(5):
                    self.particles.append(Particle(self.px + wall * (self.player.width // 2 + 2),
                                                   self.player.centery + random.uniform(-26, 26), (255, 190, 80),
                                                   -wall * random.uniform(0.2, 1.4), random.uniform(1.0, 3.5), 14, 4, "glow"))
                self.shake = max(self.shake, 3)
            if hard > 0.8 or dx == wall:              # الاحتكاك بالسور بيبطّأ العربية
                self.speed *= 0.992
            self.px, self.vx = clamp(self.px, lo, hi), -wall * min(hard, 4.0) * 0.30   # ارتداد خفيف

        if self.state == "play":                     # دخان الكاوتش على الفرامل/الانحراف/الدرفت، وعادم خفيف
            if ((self.braking and self.speed > 3.0) or abs(self.vx) > 3.6 or self.drifting) and self.tick % 2 == 0:
                for sx in (-0.32, 0.32):
                    self.particles.append(Particle(self.px + sx * self.player.width + random.uniform(-2, 2),
                                                   self.player.bottom - 6, (190, 190, 194), random.uniform(-0.3, 0.3),
                                                   random.uniform(1.0, 2.0), 26, 5, "smoke", 1.8))
            elif self.speed > 1 and self.tick % 5 == 0:
                self.particles.append(Particle(self.px + random.choice((-1, 1)) * self.player.width * 0.22,
                                               self.player.bottom + 2, (150, 150, 156), random.uniform(-0.2, 0.2),
                                               random.uniform(1.2, 2.2), 22, 3, "smoke", 1.4))
        # --- نيترو
        was_boosting = self.boosting
        self.boosting = self.held(keys, "nitro") and self.nitro > 2
        if self.boosting:
            self.nitro = max(0.0, self.nitro - 0.5)
            if not was_boosting:                      # انفجار لهب أزرق وقت تشغيل النيترو
                self.sfx.play("boost", 0.8)
                for _ in range(14):
                    self.particles.append(Particle(self.px + random.uniform(-9, 9), self.player.bottom,
                                                   random.choice(((90, 170, 255), (160, 220, 255), ORANGE)),
                                                   random.uniform(-1.6, 1.6), random.uniform(2.5, 6.5), 16, 6, "glow"))
            for _ in range(2):
                self.particles.append(Particle(self.px + random.uniform(-7, 7), self.player.bottom + 2,
                                               random.choice((ORANGE, YELLOW, (255, 90, 20))),
                                               random.uniform(-0.5, 0.5), random.uniform(3, 6), 14, 5, "glow"))
        else:
            self.nitro = min(100.0, self.nitro + 0.08)
            if was_boosting:                          # طرقعة العادم لما النيترو يخلص
                for _ in range(7):
                    self.particles.append(Particle(self.px + random.uniform(-8, 8), self.player.bottom + 2,
                                                   random.choice((ORANGE, YELLOW, (255, 90, 20))),
                                                   random.uniform(-1.2, 1.2), random.uniform(2.0, 4.5), 12, 4, "glow"))
        if self.pad_t > 0:                            # لوحة النيترو: دفعة سرعة بسيطة + لهب
            self.pad_t -= 1
            if self.tick % 2 == 0:
                self.particles.append(Particle(self.px + random.uniform(-8, 8), self.player.bottom + 2,
                                               random.choice(((90, 210, 255), (200, 245, 255))),
                                               random.uniform(-0.5, 0.5), random.uniform(3, 6), 14, 5, "glow"))
        # --- السرعة: عزم المحرك + ناقل حركة + فرامل + مقاومة هوا
        boost = self.boosting or self.pad_t > 0
        self.throttle += ((1.0 if (up or boost) else 0.0) - self.throttle) * 0.2
        self.brake_p += ((1.0 if (self.braking and not boost) else 0.0) - self.brake_p) * 0.25
        if self.braking and not boost:
            floor = cruise * 0.38
            dec = (0.008 if self.hard_drift else 0.15 * (0.55 + 0.45 * env)) * self.brake_p   # طريق مبلول = مسافة فرملة أطول
            if self.speed > floor:
                self.speed = max(floor, self.speed - dec)
        elif up or boost:
            top = cruise * (1.5 if self.pad_t > 0 else 1.45 if self.boosting else 1.25)
            frac = clamp(self.speed / top, 0.0, 1.0)
            acc = (0.10 + (0.075 if boost else 0.0)) * (1.0 - frac ** 3) * (1.35 - 0.5 * self.gear / 5.0)
            if self.shift_t > 0:                      # قطع عزم لحظة تغيير الجير
                acc *= 0.25
            self.speed += acc
            if self.speed > top:
                self.speed -= (self.speed - top) * 0.05 + 0.003
        else:                                         # رجّل: فرامل المحرك + رجوع تدريجي لسرعة الطريق
            if self.speed < cruise:
                self.speed += min(0.045, (cruise - self.speed) * 0.06 + 0.008)
            else:
                self.speed -= (self.speed - cruise) * 0.015 + 0.004
        # ناقل الحركة واللفّات
        fv = clamp(self.speed / (cruise * 1.5), 0.0, 0.999)
        g = self.gear
        while g < 5 and fv > GEAR_LIMS[g]:
            g += 1
        while g > 0 and fv < GEAR_LIMS[g - 1] - 0.04:
            g -= 1
        if g != self.gear:
            if g > self.gear:
                self.shift_t = 8
            self.gear = g
        glo = GEAR_LIMS[g - 1] if g else 0.0
        rpm_t = (0.20 + 0.80 * clamp((fv - glo) / (GEAR_LIMS[g] - glo), 0.0, 1.0)) * (0.86 + 0.14 * self.throttle)
        if self.shift_t > 0:
            self.shift_t -= 1
            rpm_t *= 0.80
        self.rpm += (rpm_t - self.rpm) * 0.25
        # سحب الهوا (slipstream): ورا أي عربية قريب = دفعة سرعة + شحن نيترو
        tow = False
        for e in self.enemies:
            if e.kind == "barrier":
                continue
            gap = self.player.top - e.rect.bottom
            if 4 < gap < 160 and abs(e.rect.centerx - self.px) < (e.rect.w + self.player.width) * 0.5:
                tow = True
                break
        self.tow += ((1.0 if tow else 0.0) - self.tow) * 0.10
        if self.tow > 0.4 and not self.braking:
            self.speed = min(self.speed + 0.03 * self.tow, cruise * 1.4)
            self.nitro = min(100.0, self.nitro + 0.16 * self.tow)
        # شدة شكل الكاوتش
        sk = 0.7 if self.slip > 0 else 0.0
        if self.hard_drift:
            sk = 1.0
        elif self.drifting:
            sk = max(sk, 0.6)
        elif self.braking and self.speed > 3.0:
            sk = max(sk, 0.5 * self.brake_p)
        if abs(self.vx) > 3.6:
            sk = max(sk, 0.45)
        self.skid_amt += (sk - self.skid_amt) * 0.3
        ratio = self.speed / cruise
        self.py += (HEIGHT - 150 - (ratio - 1.0) * 110 - self.py) * 0.1
        self.py = clamp(self.py, 200, HEIGHT - 90)
        self.player.center = (int(round(self.px)), int(round(self.py)))

        if self.tick % 3 == 0:
            self.particles.append(Particle(self.px + random.uniform(-8, 8), self.player.bottom - 2,
                                           (120, 120, 124), 0, 2.2, 16, 4, "smoke", 1.0))

        # --- الوقود والمسافة والمستوى
        if self.mode not in ("race", "ghost", "trial"):
            self.fuel -= (0.03 + self.speed * 0.0016) * self.car["fuel"] * self.dp["fuel"] * (1.6 if self.boosting else 1.0)
        if self.fuel <= 0:
            self.fuel = 0
            self.game_over()
            return
        self.distance += self.speed * 0.0926 * WORLD_K
        self.check_goal()
        new_level = 1 + int(self.distance // 800)
        if new_level != self.level:
            old_theme = self.theme()
            self.level = new_level
            self.bonus += 100
            self.fuel = min(100.0, self.fuel + 15)
            self.banner, self.banner_text = 120, f"LEVEL {self.level}"
            self.banner_sub = THEME_NAMES[self.theme()] if self.theme() != old_theme else "+100 bonus"

        # --- التوليد
        self.spawn_timer -= 1
        if self.spawn_timer <= 0:
            self.spawn_wave()
            self.spawn_timer = max(20, int(max(28, random.randint(48, 62) - self.level * 3) * self.dp["gap"] / WORLD_K))   # العالم أسرع = توليد أسرع عشان الكثافة تفضل زي ما هي

        # --- تحريك الكيانات
        for e in self.enemies:
            e.update(self.speed)
        settle_bikes(self.enemies)
        update_signals(self.enemies, self.player)
        traffic_react(self.enemies, self.hazards, self.player)
        for hz in self.hazards:
            hz.update(self.speed)
        target_pos = self.player.center if self.magnet > 0 else None
        for it in self.items:
            it.update(self.speed, target_pos)
        self.enemies = [e for e in self.enemies if -500 < e.rect.bottom and e.rect.top < HEIGHT + 30]
        self.hazards = [x for x in self.hazards if x.rect.top < HEIGHT + 30]
        self.items = [x for x in self.items if x.rect.top < HEIGHT + 30]

        # --- العدادات
        for name in ("invul", "shield", "magnet", "dbl"):
            if getattr(self, name) > 0:
                setattr(self, name, getattr(self, name) - 1)
        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer == 0:
                self.combo = 0

        if self.mode == "police":
            self.update_police()
        elif self.mode == "race":
            self.update_race()
        elif self.mode == "ghost":
            self.update_ghost()
        elif self.mode == "trial":
            self.update_trial()
        if self.state != "play" or self.taken:
            return
        if not self.check_collisions():
            return
        self.update_effects()

    def road_grip(self):
        """جريب الطريق: جاف 1.0 / مبلول 0.8 / تلج 0.62."""
        if self.theme() == 2:
            return 0.62
        if self.raining():
            return 0.80
        return 1.0

    def end_drift(self):
        t = self.drift_t
        self.drift_t = 0
        if t >= 24:
            pts = int(t * 0.6 * (1 + 0.1 * min(self.combo, 10)))
            self.bonus += pts
            self.bump("drift")
            self.nitro = min(100.0, self.nitro + 5)
            self.combo_up(int(self.px), int(self.py))          # الدريفت بيزوّد الكومبو كمان
            self.popup(f"DRIFT +{pts}", int(self.px), int(self.py) - 60, (255, 170, 60))

    def lose_life(self, cx, cy, big=True):
        """بيخصم روح (من حادث كبير أو من تراكم الضرر). بيرجّع False لو اللعبة خلصت."""
        self.lives -= 1
        self.dmg = 0.0
        self.invul, self.combo, self.flash = 120, 0, 18
        if self.mission_chain > 0:
            self.popup("CHAIN LOST", cx, cy - 95, (255, 120, 120))
            self.mission_chain = 0
        self.shake = max(self.shake, 18 if big else 12)
        if self.mode == "trial":
            self.trial_left = max(1, self.trial_left - self.tsec(self.dp["t_crash"]) * FPS)
            self.popup(f"-{self.tsec(self.dp['t_crash']):g}s", cx, cy - 70, RED)
        self.explode(cx, cy, RED, 30)
        self.crash_fx(cx, cy, big)
        if self.lives <= 0:
            if self.mode in ("race", "trial"):
                self.over_title = "WRECKED!"
            self.game_over()
            return False
        return True

    def dmg_check(self, cx, cy):
        if self.dmg >= 1.0:
            return self.lose_life(cx, cy, big=False)
        return True

    def crash_hit(self, e, hit):
        """تصادم بدرجات: احتكاك جانبي / لمسة خفيفة / خبطة قوية / حادث كبير. بيرجّع False لو انتهت اللعبة."""
        p = self.player
        cx, cy = p.center
        cr = self.cruise()
        ov = p.clip(e.rect)
        ex = (e.rect.centerx - cx) / max(1.0, (e.rect.w + p.w) / 2.0)
        ey = (e.rect.centery - cy) / max(1.0, (e.rect.h + p.h) / 2.0)
        behind = e.rect.centery > cy                      # العربية دي ورايا (هي اللي خبطت فيّا)
        closing = max(0.0, (e.speed - self.speed) if behind else (self.speed - e.speed))
        heavy = e.kind in ("truck", "bus", "barrier")

        def share(k):                     # نقل الزخم بين العربيتين وفصلهم
            if behind:
                self.speed += closing * k
                e.speed = max(0.0, e.speed - closing * k)
                e.y += ov.h + 2
            else:
                self.speed = max(e.speed, self.speed - closing * k)
                e.speed += closing * k
                e.y -= ov.h + 2
            if hasattr(e, "base_speed"):
                e.base_speed = e.speed
            e.sync()

        if e.kind != "barrier" and abs(ex) > abs(ey):     # احتكاك جانبي: بيزقّك وبيزق العربية، شرار وخدش
            away = -1 if ex > 0 else 1
            self.vx += away * 3.2
            e.push = getattr(e, "push", 0.0) - away * 2.2
            self.speed *= 0.985
            e.hit_cd = 16
            self.dmg += 0.30
            self.combo = 0
            wx = cx - away * (p.w // 2)
            for _ in range(7):
                self.particles.append(Particle(wx, cy + random.uniform(-p.h * 0.3, p.h * 0.3), (255, 200, 90),
                                               -away * random.uniform(0.3, 1.8), random.uniform(-1.5, 1.5), 12, 3, "glow"))
            self.shake = max(self.shake, 7)
            self.popup("SCRAPE!", cx, cy - 60, (255, 190, 80))
            return self.dmg_check(cx, cy)
        if not heavy and closing < cr * 0.20:             # لمسة خفيفة: مفيش خسارة روح، بس ضرر بسيط
            share(0.5)
            e.hit_cd = 20
            self.dmg += 0.25
            self.combo = 0
            self.shake = max(self.shake, 5)
            self.popup("BUMP!", cx, cy - 60, (230, 230, 240))
            return self.dmg_check(cx, cy)
        if not heavy and closing < cr * 0.50:             # خبطة قوية: العربية بتلف وبتتزاح، ضرر كبير
            share(0.85)
            e.hit_cd = 24
            e.push = random.choice((-1, 1)) * 2.6
            e.spin = random.choice((-1, 1)) * 38.0
            self.speed *= 0.82
            self.dmg += 0.75
            self.combo = 0
            self.flash = max(self.flash, 8)
            self.shake = max(self.shake, 12)
            self.crash_fx((cx + e.rect.centerx) / 2, (cy + e.rect.centery) / 2)
            self.popup("CRASH!", cx, cy - 60, RED)
            if self.mode == "trial":
                self.trial_left = max(1, self.trial_left - FPS)
                self.popup("-1s", cx, cy - 80, RED)
            return self.dmg_check(cx, cy)
        self.enemies.remove(e)                            # حادث كبير: العربية بتتدمّر وبتخسر روح
        self.speed *= 0.55
        return self.lose_life(cx, cy)

    def check_collisions(self):
        """يرجع False لو انتهت اللعبة."""
        hit = self.player.inflate(-10, -10)
        cx, cy = self.player.center
        for e in self.enemies[:]:
            if getattr(e, "hit_cd", 0) > 0:          # لسه خابط لسه: مفيش تصادم تاني لحظات
                e.hit_cd -= 1
                continue
            if hit.colliderect(e.rect.inflate(-6, -6)):
                if self.shield > 0:
                    self.enemies.remove(e)
                    self.explode(e.rect.centerx, e.rect.centery, ORANGE, 24)
                    self.crash_fx(e.rect.centerx, e.rect.centery)
                    self.bonus += 25
                    self.popup("+25", e.rect.centerx, e.rect.centery, ORANGE)
                    self.shake = 8
                elif self.invul == 0:
                    if not self.crash_hit(e, hit):
                        return False
            elif not e.passed and e.rect.top > self.player.centery:
                e.passed = True
                self.bump("passes")
                self.sfx.passby("bike" if e.kind == "bike" else "big" if e.kind in ("truck", "bus", "barrier") else "car",
                                abs(self.speed - e.speed), clamp((e.rect.centerx - cx) / (ROAD_W / 2), -1.0, 1.0))
                if self.boosting or self.pad_t > 0:         # تخطي بالنيترو
                    self.bump("npass")
                    self.bonus += 5
                gap = abs(e.rect.centerx - cx) - (e.rect.width + self.player.width) / 2
                if 0 <= gap < 16:
                    self.combo_up(cx, cy)
                    self.near_misses += 1
                    self.bump("near")
                    pts = int(10 * self.combo * (1.5 if (self.boosting or self.pad_t > 0) else 1.0))
                    self.bonus += pts
                    self.nitro = min(100.0, self.nitro + 4)
                    self.popup(f"NEAR MISS +{pts}", cx, cy - 50, ORANGE)
        for hz in self.hazards[:]:
            if not hit.colliderect(hz.rect):
                continue
            if hz.kind == "pad":
                if not hz.used:
                    hz.used = True
                    self.pad_t = 85
                    self.popup("BOOST!", cx, cy - 50, (120, 220, 255))
                    self.flash = max(self.flash, 4)
            elif hz.kind == "pothole":
                if not hz.used:
                    hz.used = True
                    self.sfx.event("pothole", clamp((hz.rect.centerx - WIDTH / 2) / (ROAD_W / 2), -1.0, 1.0))
                    self.popup("BUMP!", cx, cy - 50, (205, 205, 215))
                    if self.shield == 0:
                        self.speed *= 0.82
                        self.shake = max(self.shake, 9)
                        self.vx += random.choice((-1, 1)) * 2.6
                        for _ in range(8):
                            self.particles.append(Particle(hz.rect.centerx + random.uniform(-14, 14), hz.rect.centery,
                                                           (96, 96, 104), random.uniform(-2.5, 2.5), random.uniform(-3.5, -0.5), 20, 3, "dot"))
            elif hz.kind == "oil":
                if self.shield == 0 and self.slip == 0:
                    self.slip, self.slip_dir = 70, random.choice((-1, 1))
                    self.popup("SLIP!", cx, cy - 50, (150, 150, 255))
            else:
                self.hazards.remove(hz)
                self.explode(hz.rect.centerx, hz.rect.centery, ORANGE, 10)
                self.sfx.event("cone", clamp((hz.rect.centerx - WIDTH / 2) / (ROAD_W / 2), -1.0, 1.0))
                if self.shield == 0:
                    self.speed *= 0.6
                    self.shake = 6
        for it in self.items[:]:
            if not hit.colliderect(it.rect):
                continue
            self.items.remove(it)
            if it.kind == "coin":
                self.add_run_coins(1)
                self.bump("coins")
                self.sfx.coin(clamp((it.rect.centerx - WIDTH / 2) / (ROAD_W / 2), -1.0, 1.0))
                self.bonus += 5
                self.nitro = min(100.0, self.nitro + 6)
                self.explode(it.rect.centerx, it.rect.centery, YELLOW, 6)
            elif it.kind == "fuel":
                self.fuel = min(100.0, self.fuel + 30)
                self.popup("+FUEL", cx, cy - 50, GREEN)
            elif it.kind == "shield":
                self.shield = 480
                self.popup("SHIELD!", cx, cy - 50, (90, 170, 255))
            elif it.kind == "magnet":
                self.magnet = 480
                self.popup("MAGNET!", cx, cy - 50, (255, 100, 200))
            elif it.kind == "nitro":
                self.nitro = min(100.0, self.nitro + 45)
                self.popup("+NITRO", cx, cy - 50, (90, 170, 255))
                self.explode(it.rect.centerx, it.rect.centery, (90, 170, 255), 10)
            elif it.kind == "double":
                self.dbl = 480
                self.popup("x2 POINTS!", cx, cy - 50, (255, 200, 40))
            else:
                self.lives = min(5, self.lives + 1)
                self.popup("+1 LIFE", cx, cy - 50, (255, 110, 140))
        return True

    # ---------------------------------------------------------- الرسم: أدوات
    def render(self, key, s, color):
        k = (key, s, color, LANG)
        img = self._tcache.get(k)
        if img is None:
            if len(self._tcache) > 700:
                self._tcache.clear()
            img = FONTS[key].render(ar_text(s), True, color)
            self._tcache[k] = img
        return img

    def text(self, key, s, color, center=None, topleft=None, topright=None, shadow=True):
        img = self.render(key, s, color)
        kw = {"center": center} if center else {"topleft": topleft} if topleft else {"topright": topright}
        if shadow:
            sh = self.render(key, s, BLACK)
            self.screen.blit(sh, sh.get_rect(**{k: (v[0] + 2, v[1] + 2) for k, v in kw.items()}))
        self.screen.blit(img, img.get_rect(**kw))

    def cine_on(self):
        return bool(self.save.get("cinema", True))

    def text_sp(self, key, s, color, center=None, topleft=None, topright=None, track=3, shadow=True, maxw=None, alpha=1.0):
        """نص بمسافات واسعة بين الحروف (شكل عناوين الأفلام). maxw = لو أعرض من كده بيضيّق المسافات.
        النص بيتجمّع مرة واحدة في سطح واحد ويتخزّن، فالرسم كل فريم blit واحد بدل blit لكل حرف."""
        ck = (key, s, color, track, shadow, maxw, LANG)
        hit = self._spcache.get(ck)
        if hit is None and has_arabic(ar_text(s)):
            # العربي: الحروف متصلة فمينفعش نفرّقها، فبنرسم السطر كله مرة واحدة من غير مسافات بين الحروف
            img = self.render(key, s, color)
            sh = self.render(key, s, BLACK) if shadow else None
            if maxw is not None and img.get_width() > maxw:
                k2 = maxw / img.get_width()
                size = (max(1, int(img.get_width() * k2)), max(1, int(img.get_height() * k2)))
                img = pygame.transform.smoothscale(img, size)
                sh = pygame.transform.smoothscale(sh, size) if sh else None
            surf = pygame.Surface((img.get_width() + 4, img.get_height() + 4), pygame.SRCALPHA)
            if sh:
                surf.blit(sh, (2, 2))
            surf.blit(img, (0, 0))
            if len(self._spcache) > 160:
                self._spcache.clear()
            hit = self._spcache[ck] = (surf, img.get_width(), img.get_height())
        if hit is None:
            imgs = [self.render(key, ch, color) for ch in s]
            gaps = max(0, len(s) - 1)
            base = sum(i.get_width() for i in imgs)
            tr = track
            if maxw is not None and gaps and base + tr * gaps > maxw:
                tr = max(0.0, (maxw - base) / gaps)
            total = base + tr * gaps
            h = max((i.get_height() for i in imgs), default=0)
            surf = pygame.Surface((int(total) + 4, h + 4), pygame.SRCALPHA)
            x = 0.0
            for ch, im in zip(s, imgs):
                if shadow:
                    surf.blit(self.render(key, ch, BLACK), (int(x) + 2, 2))
                surf.blit(im, (int(x), 0))
                x += im.get_width() + tr
            if len(self._spcache) > 160:
                self._spcache.clear()
            hit = self._spcache[ck] = (surf, total, h)
        surf, total, h = hit
        if center:
            x, y = center[0] - total / 2, center[1] - h / 2
        elif topleft:
            x, y = topleft
        else:
            x, y = topright[0] - total, topright[1]
        surf.set_alpha(int(255 * clamp(alpha, 0.0, 1.0)) if alpha < 0.99 else 255)
        self.screen.blit(surf, (int(x), int(y)))

    def panel(self, x, y, w, h, alpha=150, radius=12):
        cin = self.cine_on()
        key = (w, h, alpha, radius, cin)
        p = self._pcache.get(key)
        if p is None:
            p = pygame.Surface((w, h), pygame.SRCALPHA)
            if cin:                                    # زجاج غامق بحواف حادة وخط لمعة رفيع فوق
                r = min(radius, 5)
                pygame.draw.rect(p, (6, 8, 14, alpha), (0, 0, w, h), border_radius=r)
                pygame.draw.rect(p, (255, 255, 255, 26), (0, 0, w, h), 1, border_radius=r)
                if w > 2 * r + 10:
                    pygame.draw.line(p, (255, 255, 255, 70), (r + 3, 0), (w - r - 4, 0))
            else:
                pygame.draw.rect(p, (12, 14, 24, alpha), (0, 0, w, h), border_radius=radius)
                pygame.draw.rect(p, (255, 255, 255, 38), (0, 0, w, h), 1, border_radius=radius)
            self._pcache[key] = p
        self.screen.blit(p, (x, y))

    def tint_panel(self, w, h, color, k):
        """لوحة زجاج غامقة بصبغة لون (للزرار الأساسي)."""
        key = ("tint", w, h, color, k)
        p = self._pcache.get(key)
        if p is None:
            p = pygame.Surface((w, h), pygame.SRCALPHA)
            for yy in range(h):
                c = shade(color, k * (1.18 - 0.36 * yy / max(1, h - 1)))
                pygame.draw.line(p, c + (218,), (2, yy), (w - 3, yy))
            pygame.draw.rect(p, (255, 255, 255, 30), (0, 0, w, h), 1, border_radius=4)
            self._pcache[key] = p
        return p

    def draw_ui_transition(self):
        if self.ui_transition <= 0:
            return
        alpha = int(150 * self.ui_transition / 12)
        self.ui_fade.fill((0, 0, 0, alpha) if self.cine_on() else (5, 8, 18, alpha))
        self.screen.blit(self.ui_fade, (0, 0))

    def bar(self, x, y, w, h, frac, color):
        s = self.screen
        frac = clamp(frac, 0.0, 1.0)
        if self.cine_on():                              # شريط رفيع بعلامات تدريج بدل الكبسولة
            pygame.draw.rect(s, (8, 10, 16), (x, y, w, h), border_radius=2)
            fw = int(w * frac)
            if fw > 2:
                pygame.draw.rect(s, color, (x + 1, y + 1, fw - 2, h - 2), border_radius=2)
                pygame.draw.rect(s, shade(color, 1.45), (x + 1, y + 1, fw - 2, max(1, (h - 2) // 3)), border_radius=2)
            for i in range(1, 10):
                tx = x + w * i // 10
                pygame.draw.line(s, (8, 10, 14), (tx, y + 1), (tx, y + h - 2))
            pygame.draw.rect(s, (116, 124, 146), (x, y, w, h), 1, border_radius=2)
            return
        pygame.draw.rect(s, (22, 24, 34), (x, y, w, h), border_radius=h // 2)
        fw = int(w * frac)
        if fw >= h:
            pygame.draw.rect(s, color, (x, y, fw, h), border_radius=h // 2)
            pygame.draw.rect(s, shade(color, 1.4), (x + 4, y + 2, max(2, fw - 8), max(2, h // 3)), border_radius=2)
        elif fw > 1:
            pygame.draw.rect(s, color, (x, y, fw, h))
        pygame.draw.rect(s, (190, 196, 214), (x, y, w, h), 1, border_radius=h // 2)

    def overlay(self, alpha=150):
        self.flash_surf.fill((0, 0, 0, alpha))
        self.screen.blit(self.flash_surf, (0, 0))

    # ---------------------------------------------------------- الرسم: العالم
    def draw_road(self, scroll):
        s, theme = self.screen, self.theme()
        for i in range(3):
            target = (20, 36, 34)[i] if self.mode == "ghost" else GROUNDS[theme][i]     # أرض مقابر غامقة في طور الأشباح
            self.ground[i] += (target - self.ground[i]) * 0.03
        evening_target = {"evening": 190, "sunset": 80}.get(self.time_mode, 0)
        self.night += (max(evening_target, 225 if theme == 3 else 0) - self.night) * 0.025
        gc = tuple(int(c) for c in self.ground)
        if self.time_mode == "evening" and theme != 3:
            gc = tuple(int(c * f) for c, f in zip(gc, (0.78, 0.70, 0.82)))
        elif self.time_mode == "sunset" and theme != 3:
            gc = tuple(int(c * f) for c, f in zip(gc, (1.0, 0.76, 0.60)))      # أرض بلون دافي برتقالي
        s.fill(gc)
        if theme != 3:
            disc_color = {"morning": (255, 205, 125), "sunset": (255, 120, 45)}.get(self.time_mode, (235, 205, 180))
            if self.time_mode == "sunset":      # شمس كبيرة حمرا قريبة من الأفق + وهج برتقالي
                add_glow(s, WIDTH - 54, 92, 150, (105, 44, 12))
            add_glow(s, WIDTH - 54, 92, 52, shade(disc_color, 0.30))
            pygame.draw.circle(s, disc_color, (WIDTH - 54, 92), 17)
            pygame.draw.circle(s, shade(disc_color, 1.2), (WIDTH - 60, 86), 5)
        self.line_offset = (self.line_offset + scroll) % 256
        self.lamp_off = (self.lamp_off + scroll) % 260
        y = int(round(self.line_offset)) - 256
        while y < HEIGHT:
            s.blit(self.ground_tile, (0, y))
            s.blit(self.road_tile, (ROAD_X, y))
            s.blit(self.curb_tile, (ROAD_X - 12, y))
            s.blit(self.curb_tile, (ROAD_X + ROAD_W, y))
            y += 256
        sh = shade(gc, 0.78)
        pygame.draw.rect(s, sh, (ROAD_X - 24, 0, 12, HEIGHT))
        pygame.draw.rect(s, sh, (ROAD_X + ROAD_W + 12, 0, 12, HEIGHT))
        s.blit(pygame.transform.flip(self.road_glow, True, False), (ROAD_X - 36, 0))
        s.blit(self.road_glow, (ROAD_X + ROAD_W + 12, 0))
        # آثار الكاوتش: على الفرامل والانحراف الحاد والانزلاق
        if self.state == "play":
            drifting = abs(self.vx) > 3.4 or self.slip > 0 or self.drifting
            if (self.braking and self.speed > 2.5) or drifting:
                for sx in (-self.player.width * 0.32, self.player.width * 0.32):
                    self.skids.append([self.player.centerx + sx, self.player.bottom - 8.0])
        if self.skids:
            sh_h = max(3, int(scroll) + 2)
            spr = skid_sprite(sh_h)
            for m in self.skids:
                m[1] += scroll
                s.blit(spr, (int(m[0]) - 2, int(m[1])))
            self.skids = [m for m in self.skids if m[1] < HEIGHT + 10][-320:]
        if self.state == "play" and self.speed > 9 and not self.boosting:
            for _ in range(int(clamp((self.speed - 9) * 1.2, 0, 6))):
                x, yy = random.randint(ROAD_X + 4, ROAD_X + ROAD_W - 4), random.randint(0, HEIGHT)
                pygame.draw.line(s, (92, 92, 104), (x, yy), (x, yy + 26), 1)
        if self.boosting and self.state == "play":
            for _ in range(10):
                x, yy = random.randint(ROAD_X + 6, ROAD_X + ROAD_W - 6), random.randint(0, HEIGHT)
                pygame.draw.line(s, (185, 185, 205), (x, yy), (x, yy + 50), 2)
        for group, limit in ((self.far_decor, HEIGHT + 100), (self.near_decor, HEIGHT + 100)):
            for d in group:
                d.y += scroll
                if d.y > limit:
                    d.y -= d.period
                    d.theme = self.theme()
                    self.reroll_decor(d)
                if self.mode == "ghost":
                    spr = haunted_far(d.variant) if d.far else haunted_decor(d.variant, d.size)
                else:
                    spr = far_sprite(d.theme, d.variant) if d.far else decor_sprite(d.theme, d.variant, d.size)
                par = -(self.player.centerx - (ROAD_X + ROAD_W / 2)) * (0.05 if d.far else 0.025)   # بارالاكس: البعيد بيتحرك أكتر
                sway = math.sin(self.tick * 0.045 + d.x * 0.07 + d.y * 0.012) * (0.7 if d.far else 1.3)   # الشجر بيتمايل
                blit_3d(s, spr, int(d.x - spr.get_width() / 2 + par), int(d.y - spr.get_height() / 2),
                        2.6 if d.far else 1.8, True, sway)
        self.draw_sky_fx(scroll)

    def draw_sky_fx(self, scroll):
        """ظل سحاب بيعدّي على الأرض + أسراب طيور (بالنهار بس)."""
        th = self.theme()
        day = 1.0 - clamp(self.night / 120.0, 0.0, 1.0)
        if th == 3 or self.mode == "ghost" or day < 0.05:
            return
        s = self.screen
        if not hasattr(self, "clouds"):
            self.clouds = [[random.uniform(0, WIDTH), random.uniform(-100, HEIGHT), random.choice((90, 110, 130)),
                            random.uniform(0.15, 0.4)] for _ in range(4)]
            self.birds, self.bird_cd = [], random.randint(300, 700)
        for c in self.clouds:
            c[1] += scroll * 0.55 + 0.35
            c[0] += c[3]
            if c[1] > HEIGHT + 170 or c[0] > WIDTH + 170:
                c[0], c[1], c[2] = random.uniform(-80, WIDTH - 40), -170.0, random.choice((90, 110, 130))
            for dx, dy, k in ((0.0, 0.0, 1.0), (-0.7, 0.25, 0.75), (0.75, 0.2, 0.8)):
                r = int(c[2] * k)
                blob = cloud_blob(r)
                blob.set_alpha(int(255 * day))
                s.blit(blob, (int(c[0] + dx * c[2]) - r, int(c[1] + dy * c[2]) - r))
        self.bird_cd -= 1
        if self.bird_cd <= 0:
            y0, vx, vy = random.uniform(60, HEIGHT * 0.6), random.uniform(1.6, 2.4), random.uniform(-0.2, 0.5)
            for i in range(random.randint(3, 5)):
                self.birds.append([-40.0 - i * random.uniform(18, 30), y0 + random.uniform(-26, 26), vx, vy,
                                   random.uniform(0, 6.28), random.uniform(7, 10)])
            self.bird_cd = random.randint(900, 1600)
        col = tuple(int(c * 0.5) for c in self.ground)
        for b in self.birds:
            b[0] += b[2]
            b[1] += b[3] + scroll * 0.1
            b[4] += 0.45
            w = math.sin(b[4]) * 5
            x, y, sz = b[0], b[1], b[5]
            pygame.draw.line(s, col, (x, y), (x - sz, y + w - 2), 2)
            pygame.draw.line(s, col, (x, y), (x + sz, y + w - 2), 2)
            pygame.draw.circle(s, col, (int(x), int(y)), 2)
        self.birds = [b for b in self.birds if b[0] < WIDTH + 40]

    def draw_flare(self):
        """وهج الشمس (lens flare) بالصبح."""
        if self.mode == "ghost" or self.theme() == 3 or self.time_mode != "morning" or self.night > 30:
            return
        s = self.screen
        pulse = round((0.75 + 0.25 * math.sin(self.tick * 0.03)) * 8) / 8
        sx, sy, tx, ty = WIDTH * 0.12, 26, WIDTH * 0.5, HEIGHT * 0.5
        add_glow(s, sx, sy, 110, (int(70 * pulse), int(52 * pulse), int(26 * pulse)))
        for t, r, col in ((0.18, 22, (40, 34, 18)), (0.34, 36, (22, 34, 40)), (0.52, 16, (40, 26, 26)),
                          (0.74, 28, (24, 40, 30)), (0.95, 46, (34, 30, 40))):
            add_glow(s, sx + (tx - sx) * t, sy + (ty - sy) * t, r, tuple(int(c * pulse) for c in col))

    def raining(self):
        """بتمطر في بيئة Night Rain، وفي أي ليل (وضع Evening) ما عدا بيئة الثلج."""
        if self.rain_override is not None:      # زرار Y
            return self.rain_override
        theme = self.theme()
        return theme == 3 or (self.time_mode == "evening" and theme != 2)

    def draw_weather(self, scroll):
        theme = self.theme()
        self.rain_k += ((1.0 if self.raining() else 0.0) - self.rain_k) * 0.03
        if theme == 2 and self.rain_override is None:
            for d in self.drops:
                if scroll:
                    d[1] += d[2]
                    d[0] += math.sin(d[1] * 0.03) * 0.6
                    if d[1] > HEIGHT:
                        d[0], d[1] = random.randint(0, WIDTH), -5
                x, y = int(d[0]), int(d[1])
                pygame.draw.circle(self.screen, (250, 252, 255), (x, y), 1 + int(d[2] > 4.5))
            return
        if self.rain_k > 0.02:
            self.draw_rain(scroll)

    def draw_rain(self, scroll):
        s, k = self.screen, self.rain_k
        # لمعة الطريق المبلول
        self.wet.fill((45, 70, 125, int(50 * k)))
        s.blit(self.wet, (ROAD_X, 0))
        # النقط (الأسرع = أقرب = أفتح)
        for d in self.rain[:int(len(self.rain) * k)]:
            if scroll:
                d[1] += d[2]
                d[0] -= d[2] * 0.14
                if d[1] > HEIGHT + 30 or d[0] < -30:
                    d[0], d[1] = random.randint(0, WIDTH + 40), random.randint(-60, -5)
            t = (d[2] - 15) / 11
            col = (int(105 + 70 * t), int(125 + 70 * t), int(185 + 60 * t))
            ln = int(d[2] * 0.9)
            x, y = int(d[0]), int(d[1])
            pygame.draw.line(s, col, (x, y), (x + int(ln * 0.14), y - ln), 1 + int(t > 0.7))
        # رشّات على الأسفلت
        if scroll:
            if random.random() < 0.9 * k and len(self.splashes) < 90:
                for _ in range(2):
                    self.splashes.append([random.randint(ROAD_X + 4, ROAD_X + ROAD_W - 4),
                                          random.randint(0, HEIGHT), 14])
            for p in self.splashes:
                p[1] += scroll
                p[2] -= 1
            self.splashes = [p for p in self.splashes if p[2] > 0 and p[1] < HEIGHT]
        for x, y, life in self.splashes:
            r = 2 + int((1 - life / 14) * 7)
            f = life / 14
            col = (int(70 + 120 * f), int(85 + 120 * f), int(120 + 125 * f))
            pygame.draw.ellipse(s, col, (x - r, y - r // 2, 2 * r, max(2, r)), 1)

    def draw_night(self):
        if self.night < 4:
            return
        ghostm = self.mode == "ghost"
        a = int(self.night) if ghostm else int(self.night * 0.72)        # ليل أفتح وإضاءة أوضح (ما عدا الأشباح)
        cx, top = self.player.centerx, self.player.top
        sunset = self.time_mode == "sunset" and self.theme() != 3 and not ghostm
        dc, rc = ((70, 22, 34), (56, 18, 30)) if sunset else ((0, 0, 20), (0, 0, 16))     # الغروب: ضلمة بنفسجية دافية
        self.dark.fill(dc + (a,))
        # الأسفلت أغمق من الأرض اللي حواليه
        pygame.draw.rect(self.dark, rc + (min(250, a + (35 if ghostm else 0)),), (ROAD_X, 0, ROAD_W, HEIGHT))
        pygame.draw.circle(self.dark, dc + (int(a * 0.45),), self.player.center, 70)
        if self.ghost:      # العربية الشبحية منوّرة بنفسها وسط الضلمة
            gc = self.ghost.rect.center
            pygame.draw.circle(self.dark, (0, 0, 20, int(a * 0.55)), gc, 120)
            pygame.draw.circle(self.dark, (0, 0, 20, int(a * 0.35)), gc, 80)
        # شعاعين واقعيين: مخروط ناعم بيتّسع ويخفت مع المسافة، وبيميل مع اتجاه الدريكسيون
        hw = self.player.width * 0.32
        lvl = 1.0
        if self.mode == "ghost":                 # الكشافات بتتقطّع وقت الخطر
            bf = getattr(self, "beam_f", 1.0)
            lvl = min((0.18, 0.4, 0.65, 0.9, 1.0), key=lambda v: abs(v - bf))
        steer = int(clamp(round(self.vx / 2.0), -2, 2))
        for side in (-1, 1):
            m = beam_mask(lvl, side, steer, ghostm)
            self.dark.blit(m, (int(cx + side * hw - m.get_width() // 2), int(top + 8 - m.get_height() // 2)),
                           special_flags=pygame.BLEND_RGBA_SUB)
        self.screen.blit(self.dark, (0, 0))
        if ghostm:      # كشافات عربيات الزحمة منوّرة بشكل خفيف وسط الضلمة
            sc = self.screen
            for e in self.enemies:
                er = e.rect
                if e.kind == "barrier" or er.bottom < -10 or er.top > HEIGHT:
                    continue
                for fx in ((0.5,) if e.kind == "bike" else (0.22, 0.78)):
                    hx = er.x + er.w * fx
                    add_glow(sc, hx, er.y + 5, 11, (120, 112, 80))
                    add_glow(sc, hx, er.y - 12, 26, (34, 31, 22))
        self.draw_street_lamps(ghostm)

    def draw_street_lamps(self, ghostm):
        """أعمدة إنارة الشارع: بتترسم بس اللي ظاهر على الشاشة، وكلها سبرايتات جاهزة (من غير رسم أشكال كل فريم)."""
        nk = clamp(self.night / 190, 0.0, 1.0)
        if nk < 0.3:
            return
        s = self.screen
        boost = 1.0 if ghostm else 1.6
        base_lv = nk * boost * 10                                   # قوة النور حسب الضلمة
        for i in range(4):
            ly = int(self.lamp_off + i * LAMP_GAP - 130)
            if ly < -90 or ly > HEIGHT + 90:                        # خارج الشاشة؟ ما نرسمش
                continue
            for side in (-1, 1):
                lf = 0.12 if (ghostm and (self.tick // 4 + i * 5 + (side + 1) * 3) % 11 == 0) else 1.0
                lv = int(clamp(base_lv * lf, 0, 12))
                bx = ROAD_X - 20 if side == -1 else ROAD_X + ROAD_W + 20
                hx = bx + (LAMP_REACH if side == -1 else -LAMP_REACH)
                if lv > 0:
                    pool = lamp_pool(lv, ghostm)
                    s.blit(pool, (hx - pool.get_width() // 2, ly - pool.get_height() // 2),
                           special_flags=pygame.BLEND_RGB_ADD)
                pole = lamp_pole(side)
                s.blit(pole, ((hx if side == 1 else bx) - 14, ly - 12))

    def qcol(self, col, f):
        f = int(clamp(f, 0.0, 1.0) * 12) / 12
        return (int(col[0] * f), int(col[1] * f), int(col[2] * f))

    def get_fog(self, level):
        fog = self.fog_cache.get(level)
        if fog is None:
            fog = pygame.Surface((WIDTH, 240), pygame.SRCALPHA)
            for y in range(240):
                a = int(110 * (level / 6) * (1 - y / 240) ** 2)
                pygame.draw.line(fog, (28, 36, 78, a), (0, y), (WIDTH, y))
            self.fog_cache[level] = fog
        return fog

    def draw_fx(self):
        """تحسينات الجرافيك بالليل: ضباب، أنوار أمامية، انعكاسات على الطريق المبلول، برق."""
        s, rk = self.screen, self.rain_k
        nk = clamp(self.night / 190, 0.0, 1.0)
        if nk < 0.1:
            return
        px, top, bottom = self.player.centerx, self.player.top, self.player.bottom
        hw = self.player.width * 0.32
        # ضباب خفيف في آخر الطريق (بيزيد مع المطر)
        lvl = int(nk * (3 + 3 * rk))
        if lvl > 0:
            s.blit(self.get_fog(lvl), (0, 0))
        # إضاءة الكشافات على الأسفلت: بقعة دافية قدام الصدّام وبتخفت تدريجي مع المسافة
        lamp = (255, 240, 200)
        bf = getattr(self, "beam_f", 1.0) if self.mode == "ghost" else 1.0
        add_glow(s, px, top - 46, 64, self.qcol(lamp, 0.20 * nk * bf))
        for side in (-1, 1):
            hx = px + side * hw
            add_glow(s, hx, top - 14, 30, self.qcol(lamp, 0.45 * nk * bf))
            for i in range(8):
                f = (1.0 - i / 8.0) ** 1.5
                add_glow(s, hx + side * i * 3, top - 50 - i * 38, 34 + i * 7, self.qcol(lamp, 0.26 * f * nk * bf))
            if rk > 0.3:   # لمعة الطريق المبلول قدام العربية
                for i in range(3):
                    add_glow(s, hx + side * 6, top - 130 - i * 70, 30, self.qcol(lamp, 0.16 * rk * nk * bf))
        # بقع نور أعمدة الإنارة على الأسفلت (وتتحول لخطوط لامعة لما يبقى مبلول)
        lk = (0.22 + 0.22 * rk) * nk
        reps = 3 if rk > 0.3 else 1
        for i in range(4):
            ly = self.lamp_off + i * 260 - 130
            for rx in (ROAD_X + 14, ROAD_X + ROAD_W - 14):
                for j in range(reps):
                    add_glow(s, rx, ly + j * 16, 26, self.qcol((255, 225, 160), lk * (1 - j * 0.25)))
        # انعكاس الأنوار الحمرا على الطريق المبلول
        if rk > 0.1:
            red = (255, 40, 40)
            for sx in (px - hw, px + hw):
                add_glow(s, sx, bottom + 16, 16, self.qcol(red, (0.7 if self.braking else 0.4) * rk))
            for e in self.enemies:
                if e.kind != "barrier" and -20 < e.rect.bottom < HEIGHT:
                    for fx in ((0.5,) if e.kind == "bike" else (0.22, 0.78)):
                        add_glow(s, e.rect.x + e.rect.w * fx, e.rect.bottom + 16, 16, self.qcol(red, 0.35 * rk))
        # أنوار عربيات الزحمة بالليل: كشافات قدام وفوانيس حمرا ورا
        lamp_c, red_c = (255, 240, 200), (255, 40, 40)
        for e in self.enemies:
            if e.kind == "barrier" or e.rect.bottom < -10 or e.rect.top > HEIGHT:
                continue
            fxs = (0.5,) if e.kind == "bike" else (0.22, 0.78)
            for fx in fxs:
                lx = e.rect.x + e.rect.w * fx
                add_glow(s, lx, e.rect.y + 4, 12, self.qcol(lamp_c, 0.40 * nk))
                add_glow(s, lx, e.rect.bottom - 3, 11, self.qcol(red_c, 0.50 * nk))
            add_glow(s, e.rect.centerx, e.rect.y - 24, 32, self.qcol(lamp_c, 0.10 * nk))
        # برق أحياناً لما المطر يشتد
        if rk > 0.7 and self.bolt == 0 and random.random() < 0.0015:
            self.bolt = 14
        if self.bolt > 0:
            a = int(120 * self.bolt / 14) if self.bolt % 6 >= 2 else int(40 * self.bolt / 14)
            self.flash_surf.fill((205, 218, 255, a))
            s.blit(self.flash_surf, (0, 0))
            self.bolt -= 1

    def draw_player(self):
        s = self.screen
        base = car_surface(self.car["kind"], self.paint, self.stripe, True)
        base = damaged_surface(base, int(clamp(self.max_lives - self.lives, 0, 3)), self.car["kind"], self.paint)
        lean = clamp(self.vx * 1.8, -12, 12) + self.slip_ang
        bob = math.sin(self.tick * 0.22) * (1.4 if self.speed > 2 else 0.45)
        dv = self.speed - getattr(self, "sp_prev", self.speed)
        self.sp_prev = self.speed
        self.sq = getattr(self, "sq", 0.0) + (clamp(-dv * 0.12, -0.02, 0.03) - getattr(self, "sq", 0.0)) * 0.2   # فرملة: الدبّة تنزل / تسارع: ترفع
        zoom = (1.035 if self.boosting else 1.0) + self.sq
        img = pygame.transform.rotozoom(base, -lean, zoom)
        px, pb = self.player.centerx, self.player.bottom + int(bob)
        night_k = clamp(self.night / 190, 0.0, 1.0)
        if self.invul == 0 or (self.invul // 6) % 2 == 0:
            visual_center = (self.player.centerx, int(self.player.centery + bob))
            rc = img.get_rect(center=visual_center)
            if self.boosting:                         # صور باهتة ورا العربية وقت النيترو (motion blur)
                for i, al in ((1, 110), (2, 70), (3, 36)):
                    img.set_alpha(al)
                    s.blit(img, (rc.x, rc.y + i * 9))
                img.set_alpha(255)
            blit_3d(s, img, rc.x, rc.y, 1.0, False)
            hc = (self.player.centerx, self.player.top + int(self.player.height * 0.5))
            pygame.draw.circle(s, (20, 20, 26), hc, 8)
            pygame.draw.circle(s, self.driver["helm"], hc, 7)
            pygame.draw.circle(s, accent_for(self.driver["helm"]), hc, 2)
        # إشارة اللاعب: بتنوّر وقت الحركة يمين/شمال وتفضل لحظة بعدها
        if abs(self.vx) > 0.8:
            self.p_sig, self.p_sig_t = (1 if self.vx > 0 else -1), 42
        else:
            self.p_sig_t = getattr(self, "p_sig_t", 0) - 1
            if self.p_sig_t <= 0:
                self.p_sig = 0
        psig = getattr(self, "p_sig", 0)
        if psig:
            on = blink_on()
            if on:
                draw_blinkers(s, self.player.move(0, int(bob)), psig, "car")
        # أضواء
        fy = self.player.top + 4
        hw = self.player.width * 0.32
        lamp_k = night_k * (0.3 + 0.7 * getattr(self, "beam_f", 1.0)) if self.mode == "ghost" else night_k
        for sx in (-hw, hw):                      # هالة + نواة ساطعة + عدسة
            add_glow(s, px + sx, fy, 32, tint((255, 236, 175), 0.10 + 0.50 * lamp_k))
            add_glow(s, px + sx, fy, 15, tint((255, 248, 215), 0.30 + 0.70 * lamp_k))
            if lamp_k > 0.12:
                pygame.draw.circle(s, (255, 252, 236), (int(px + sx), int(fy)), 2)
        tail = (255, 40, 40) if self.braking else (150, 20, 20)
        add_glow(s, px - hw, pb - 3, 14 if self.braking else 10, tail)
        add_glow(s, px + hw, pb - 3, 14 if self.braking else 10, tail)
        if self.cine_on():                               # لمعة أفقية على الكشافات والفرامل والنيترو
            if lamp_k > 0.15:
                for sx in (-hw, hw):
                    add_streak(s, px + sx, fy, 150, tint((255, 236, 175), 0.12 + 0.34 * lamp_k))
            if self.braking and self.speed > 2.5:
                add_streak(s, px, pb - 3, 120, (150, 22, 22))
            if self.boosting:
                add_streak(s, px, pb + 8, 190, (50, 110, 230))
        if self.braking and self.speed > 3.5:           # كاليبر الفرامل بيحمّر من السخونة
            for sx in (-0.5, 0.5):
                for wy in (0.22, 0.78):
                    add_glow(s, px + sx * self.player.width, self.player.top + wy * self.player.height + bob, 9, (120, 36, 16))
        if self.boosting:
            add_glow(s, px, pb + 6, 38 + int(4 * math.sin(self.tick)), (255, 130, 30))
            for sx in (-hw * 0.7, hw * 0.7):           # لهب العادم المزدوج
                fx, fl = int(px + sx), 16 + random.randint(0, 10)
                pygame.draw.polygon(s, (255, 110, 20), [(fx - 4, pb - 2), (fx + 4, pb - 2), (fx, pb + fl)])
                pygame.draw.polygon(s, (255, 210, 70), [(fx - 2, pb - 2), (fx + 2, pb - 2), (fx, pb + int(fl * 0.6))])
                pygame.draw.polygon(s, (255, 255, 230), [(fx - 1, pb - 2), (fx + 1, pb - 2), (fx, pb + int(fl * 0.3))])
        if self.shield > 0 and (self.shield > 90 or (self.shield // 6) % 2 == 0):
            r = 46 + int(2 * math.sin(self.tick * 0.2))
            bubble = soft_circle(r, (90, 170, 255), 70)
            s.blit(bubble, (self.player.centerx - r - 1, self.player.centery - r - 1))
            pygame.draw.circle(s, (120, 190, 255), self.player.center, r, 3)
            pygame.draw.circle(s, (200, 230, 255), (self.player.centerx - 14, self.player.centery - 26), 5)
        if self.magnet > 0:
            r = 56 + int(4 * math.sin(self.tick * 0.25))
            pygame.draw.circle(s, (255, 100, 200), self.player.center, r, 1)

    def draw_checkpoints(self):
        s = self.screen
        passed_n = self.trial_cp if self.mode == "trial" else self.cp_next
        for i, d in enumerate(TRIAL_CPS):
            rem = (d - self.distance) * PX_PER_M
            if not (-30 < rem < HEIGHT):
                continue
            y = int(self.player.centery - rem)
            passed = i < passed_n
            c1, c2 = ((70, 90, 110), (40, 50, 64)) if passed else ((90, 220, 255), (240, 250, 255))
            for k in range(ROAD_W // 12):
                pygame.draw.rect(s, c1 if k % 2 == 0 else c2, (ROAD_X + k * 12, y - 4, 12, 8))
            for x in (ROAD_X - 14, ROAD_X + ROAD_W + 6):
                pygame.draw.rect(s, (30, 36, 52), (x, y - 14, 10, 28), border_radius=3)
                pygame.draw.rect(s, c1, (x + 2, y - 12, 6, 24), border_radius=2)
                if not passed:
                    add_glow(s, x + 5, y, 34, (30, 110, 140))
            if not passed:
                self.text("tiny", f"CHECKPOINT {i + 1}", (180, 240, 255), center=(ROAD_X + ROAD_W // 2, y - 16))

    def draw_slipstream(self):
        d = max(self.draft, self.tow)
        if d < 0.35:
            return
        s, p = self.screen, self.player
        for _ in range(int(7 * d)):
            x = p.centerx + random.randint(-p.w, p.w)
            y = p.top - random.randint(10, 150)
            pygame.draw.line(s, (225, 238, 255), (x, y), (x, y - random.randint(18, 40)), 1)

    def draw_finish_line(self):
        rem = (RACE_LEN - self.distance) * PX_PER_M
        if rem > HEIGHT:
            return
        y = int(self.player.centery - rem)
        sq = 16
        for row in range(2):
            for i in range(ROAD_W // sq):
                col = (240, 240, 240) if (i + row) % 2 == 0 else (20, 20, 24)
                pygame.draw.rect(self.screen, col, (ROAD_X + i * sq, y + row * sq - sq, sq, sq))
        self.text("font", "FINISH", WHITE, center=(ROAD_X + ROAD_W // 2, y - sq - 14))

    def draw_heli(self):
        """هليكوبتر بتطاردك من فوق وكشّافها بيمشي وراك."""
        if not self.heli_on:
            return
        s, tk = self.screen, self.tick
        if not hasattr(self, "heli_surf"):
            self.heli_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        hx, hy = int(self.heli_x), int(self.heli_y)
        bx = hx + int(math.sin(tk * 0.03) * 16)
        by = int(clamp(hy - 330, 54, 130))
        self.heli_surf.fill((0, 0, 0, 0))
        pygame.draw.polygon(self.heli_surf, (255, 250, 210, 34), [(bx - 5, by + 10), (bx + 5, by + 10),
                                                                    (hx + 58, hy), (hx - 58, hy)])
        s.blit(self.heli_surf, (0, 0))
        ring = (255, 70, 60) if self.in_spot else (255, 250, 215)
        add_glow(s, hx, hy, 76, (120, 60, 50) if self.in_spot else (112, 110, 86))
        pygame.draw.circle(s, ring, (hx, hy), 56, 2)
        # جسم الهليكوبتر
        pygame.draw.ellipse(s, (0, 0, 0), (bx - 15, by - 4, 36, 22))
        pygame.draw.ellipse(s, (34, 38, 52), (bx - 18, by - 9, 36, 18))
        pygame.draw.ellipse(s, (120, 170, 210), (bx - 13, by - 6, 14, 10))
        pygame.draw.line(s, (34, 38, 52), (bx + 14, by - 1), (bx + 42, by - 4), 4)
        a = tk * 0.9
        for k in (0.0, math.pi / 2):                          # ريش المروحة بتلف
            pygame.draw.line(s, (200, 204, 214), (bx - math.cos(a + k) * 42, by - 4 - math.sin(a + k) * 12),
                             (bx + math.cos(a + k) * 42, by - 4 + math.sin(a + k) * 12), 2)
        pygame.draw.circle(s, (230, 230, 236), (bx, by - 4), 3)
        lc = (255, 40, 50) if (tk // 8) % 2 == 0 else (60, 100, 255)
        add_glow(s, bx + 40, by - 4, 14, lc)
        pygame.draw.circle(s, lc, (bx + 40, by - 4), 2)

    def draw_siren(self):
        if not self.cops:
            return
        k = clamp(1.0 - (min(c.gap for c in self.cops) - 60) / 300.0, 0.0, 1.0)
        if k <= 0:
            return
        red, blue = (230, 30, 40), (40, 80, 240)
        left, right = (red, blue) if (self.tick // 9) % 2 == 0 else (blue, red)
        a = int(82 * k)
        self.siren_surf.fill((0, 0, 0, 0))
        pygame.draw.rect(self.siren_surf, (*left, a), (0, 0, WIDTH // 2, HEIGHT))
        pygame.draw.rect(self.siren_surf, (*right, a), (WIDTH // 2, 0, WIDTH - WIDTH // 2, HEIGHT))
        self.screen.blit(self.siren_surf, (0, 0))

    def draw_taken(self):
        """اللاعب بيتسحب (بيصغّر ويلف) ناحية العربية السودة وأيادي الأشباح ماسكاه."""
        s, g = self.screen, self.ghost
        p = ease_out_cubic(clamp(self.taken / 100.0, 0.0, 1.0))
        px, py = self.player.center
        gx, gy = g.rect.center
        for i in range(4):
            off = (i - 1.5) * 16
            pts = []
            for u in range(11):
                f = u / 10
                pts.append((gx + (px - gx) * f + math.sin(f * 7 + self.tick * 0.25 + i) * 12 * f + off * (1 - f),
                            gy + (py - gy) * f + math.cos(f * 5 + self.tick * 0.2 + i) * 6 * f))
            pygame.draw.lines(s, (205, 230, 250), False, pts, 3)
            hx, hy = int(pts[-1][0]), int(pts[-1][1])
            add_glow(s, hx, hy, 16, tint(GHOST_GREEN, 0.5))
            pygame.draw.circle(s, (238, 246, 255), (hx, hy), 6)
        if p < 0.97:
            base = car_surface(self.car["kind"], self.paint, self.stripe, True)
            img = pygame.transform.rotozoom(base, p * 320, max(0.1, 1.0 - 0.9 * p))
            s.blit(img, img.get_rect(center=(px, py)))
            add_glow(s, px, py, 34, tint(GHOST_GREEN, 0.5 * (1 - p) + 0.2))

    def draw_ghost_aura(self):
        g = self.ghost
        if not g:
            return
        k = max(clamp(1.0 - (g.gap - 60) / 300.0, 0.0, 1.0), self.grab / 100.0, 1.0 if self.taken else 0.0)
        if k <= 0:
            return
        a = int(70 * k * (0.75 + 0.25 * math.sin(self.tick * 0.2)))
        self.siren_surf.fill((70, 30, 130, a))
        self.screen.blit(self.siren_surf, (0, 0))

    def draw_ghost_horror(self):
        """طبقة الرعب: ضباب، أشباح تايهة، ظهور مفاجئ، همس، نبض أحمر، وتشويش."""
        s, th = self.screen, self.threat
        if th > 0.05:                            # نبض أحمر مع دقات القلب
            self.red_vig.set_alpha(int(clamp(230 * th * (0.30 + 0.70 * self.beat), 0, 255)))
            s.blit(self.red_vig, (0, 0))
        if self.glitch > 0:                      # تشويش الشاشة
            self.glitch -= 1
            for _ in range(3):
                y = random.randint(0, HEIGHT - 40)
                h = random.randint(6, 28)
                dx = random.choice((-1, 1)) * random.randint(6, 22)
                strip = s.subsurface((0, y, WIDTH, h)).copy()
                s.blit(strip, (dx, y))
                pygame.draw.line(s, (60, 220, 150), (0, y), (WIDTH, y))
        if self.ghost_flash > 0:
            self.flash_surf.fill((190, 255, 225, 11 * self.ghost_flash))
            s.blit(self.flash_surf, (0, 0))
            self.ghost_flash -= 1

    def _road_y(self, d):
        return int(self.player.centery - (d - self.distance) * PX_PER_M)

    def draw_roadside(self):
        """علامات على جنب الطريق: عواكس كل 20 م، لوحة كيلومتر، وإشارة سرعة (بتتحسب من المسافة فمفيش حالة)."""
        s, night = self.screen, self.night > 40
        d_lo = self.distance - (HEIGHT - self.player.centery) / PX_PER_M - 6
        d_hi = self.distance + self.player.centery / PX_PER_M + 6
        k = int(d_lo // 20)
        while k * 20 <= d_hi:
            d = k * 20
            y = self._road_y(d)
            if (d // 20) % 45 < 15:                                 # حاجز حديد جانبي (300 م كل 900 م)
                for gx in (ROAD_X - 30, ROAD_X + ROAD_W + 28):
                    pygame.draw.rect(s, (24, 24, 28), (gx - 1, y - 21, 8, 22))
                    pygame.draw.rect(s, (168, 174, 186), (gx, y - 20, 5, 21))
                    pygame.draw.line(s, (232, 236, 244), (gx + 1, y - 20), (gx + 1, y), 1)
                    pygame.draw.rect(s, (60, 62, 70), (gx - 2, y - 2, 9, 4), border_radius=1)
            for x in (ROAD_X - 20, ROAD_X + ROAD_W + 20):         # عاكس أبيض بشريط أحمر
                pygame.draw.rect(s, (22, 22, 26), (x - 1, y, 6, 14), border_radius=2)
                pygame.draw.rect(s, (236, 236, 240), (x - 2, y - 1, 4, 13), border_radius=1)
                pygame.draw.rect(s, (210, 45, 45), (x - 2, y + 1, 4, 4))
                if night:
                    add_glow(s, x, y + 3, 9, (110, 22, 22))
            if d > 0 and d % 200 == 0:                              # لوحة الكيلومتر (يمين)
                sx = ROAD_X + ROAD_W + 40
                pygame.draw.rect(s, (22, 22, 26), (sx - 1, y - 6, 4, 12))
                pygame.draw.rect(s, (14, 40, 28), (sx - 20, y - 31, 40, 24), border_radius=3)
                pygame.draw.rect(s, (22, 112, 72), (sx - 18, y - 29, 36, 20), border_radius=2)
                pygame.draw.rect(s, (240, 240, 240), (sx - 18, y - 29, 36, 20), 1, border_radius=2)
                self.text("tiny", f"{d / 1000:.1f}", WHITE, center=(sx, y - 19), shadow=False)
            if d > 0 and d % 600 == 0:                              # إشارة السرعة (شمال)
                sx = ROAD_X - 40
                pygame.draw.rect(s, (22, 22, 26), (sx - 1, y - 4, 4, 12))
                pygame.draw.circle(s, (20, 20, 24), (sx + 1, y - 17), 17)
                pygame.draw.circle(s, (240, 240, 240), (sx, y - 18), 15)
                pygame.draw.circle(s, (214, 40, 44), (sx, y - 18), 15, 4)
                self.text("tiny", str(SPEED_LIMITS[(d // 600) % len(SPEED_LIMITS)]), (20, 20, 24), center=(sx, y - 18), shadow=False)
            if d > 0 and d % 1000 == 300:                           # علامة تحذير: جِمال بتعدّي (شمال)
                sx = ROAD_X - 40
                pygame.draw.rect(s, (22, 22, 26), (sx - 1, y - 8, 4, 14))
                pygame.draw.polygon(s, (250, 205, 40), [(sx, y - 42), (sx - 19, y - 9), (sx + 19, y - 9)])
                pygame.draw.polygon(s, (210, 40, 44), [(sx, y - 42), (sx - 19, y - 9), (sx + 19, y - 9)], 3)
                pygame.draw.ellipse(s, (20, 20, 24), (sx - 9, y - 22, 18, 8))
                pygame.draw.circle(s, (20, 20, 24), (sx - 3, y - 24), 3)
                pygame.draw.circle(s, (20, 20, 24), (sx + 3, y - 24), 3)
                pygame.draw.line(s, (20, 20, 24), (sx + 8, y - 19), (sx + 11, y - 28), 2)
                pygame.draw.line(s, (20, 20, 24), (sx - 6, y - 15), (sx - 6, y - 11), 1)
                pygame.draw.line(s, (20, 20, 24), (sx + 6, y - 15), (sx + 6, y - 11), 1)
            if d > 0 and d % 1400 == 700:                           # علامة خدمات: محطة بنزين قدّام (يمين)
                sx = ROAD_X + ROAD_W + 44
                pygame.draw.rect(s, (22, 22, 26), (sx - 1, y - 4, 4, 10))
                pygame.draw.rect(s, (10, 30, 80), (sx - 24, y - 44, 48, 40), border_radius=3)
                pygame.draw.rect(s, (22, 80, 170), (sx - 22, y - 42, 44, 36), border_radius=2)
                pygame.draw.rect(s, (240, 240, 240), (sx - 22, y - 42, 44, 36), 1, border_radius=2)
                self.icon_fuel(sx, y - 31, WHITE)
                self.text("tiny", "1 km", WHITE, center=(sx, y - 14), shadow=False)
            k += 1

    def draw_road_details(self):
        """تفاصيل على سطح الطريق (بتتحسب من المسافة فمفيش حالة): فواصل، بلاعات، ترقيع، شروخ، بقع زيت، مصارف، ومطبات مياه وقت المطر."""
        s = self.screen
        d_lo = self.distance - (HEIGHT - self.player.centery) / PX_PER_M - 10
        d_hi = self.distance + self.player.centery / PX_PER_M + 10
        k = int(d_lo // 100)
        while k * 100 <= d_hi:                                   # فواصل التمدد كل 100 م
            if k > 0:
                y = self._road_y(k * 100)
                pygame.draw.rect(s, (34, 34, 39), (ROAD_X, y, ROAD_W, 3))
                pygame.draw.line(s, (72, 72, 80), (ROAD_X, y + 3), (ROAD_X + ROAD_W, y + 3), 1)
            k += 1
        wet = self.raining()
        k = int(d_lo // 40)
        while k * 40 <= d_hi:
            h = ((k * 2654435761) >> 5) & 0xFFFFFF
            if h % 5 < 3:
                lane = (h >> 3) % LANES
                x = lane_center(lane) + ((h >> 7) % 21 - 10)
                y = self._road_y(k * 40 + (h >> 11) % 40)
                kind = (h >> 15) % 6
                if kind == 0:                                    # بلاعة
                    pygame.draw.circle(s, (30, 30, 34), (x, y), 11)
                    pygame.draw.circle(s, (78, 78, 86), (x, y), 10, 2)
                    pygame.draw.line(s, (62, 62, 70), (x - 7, y), (x + 7, y), 1)
                    pygame.draw.line(s, (62, 62, 70), (x, y - 7), (x, y + 7), 1)
                elif kind == 1:                                  # ترقيع أسفلت
                    pygame.draw.rect(s, (40, 40, 45), (x - 17, y - 22, 34, 44))
                    pygame.draw.rect(s, (66, 66, 73), (x - 17, y - 22, 34, 44), 1)
                elif kind == 2:                                  # شرخ
                    pts = [(x, y - 24)]
                    for i in range(1, 6):
                        pts.append((x + ((h >> (i + 3)) % 11 - 5), y - 24 + i * 9))
                    pygame.draw.lines(s, (28, 28, 32), False, pts, 2)
                elif kind == 3:                                  # بقعة زيت
                    pygame.draw.ellipse(s, (36, 36, 41), (x - 14, y - 20, 28, 40))
                    pygame.draw.ellipse(s, (45, 45, 52), (x - 7, y - 10, 12, 18))
                elif kind == 4:                                  # مصرف مياه على حرف الطريق
                    gx = ROAD_X + 16 if (h >> 17) % 2 else ROAD_X + ROAD_W - 16
                    pygame.draw.rect(s, (26, 26, 30), (gx - 15, y - 7, 30, 14))
                    for bx in range(gx - 12, gx + 13, 6):
                        pygame.draw.line(s, (92, 92, 100), (bx, y - 5), (bx, y + 5), 2)
                elif wet:                                        # مطب مياه (بيلمع)
                    pygame.draw.ellipse(s, (58, 68, 92), (x - 22, y - 12, 44, 24))
                    pygame.draw.ellipse(s, (122, 142, 178), (x - 22, y - 12, 44, 24), 1)
            k += 1

    def _gantries(self):
        d_lo = self.distance - (HEIGHT - self.player.centery) / PX_PER_M - 8
        d_hi = self.distance + self.player.centery / PX_PER_M + 8
        out = []
        k = int((d_lo - 500) // 1000)
        while 500 + k * 1000 <= d_hi:
            d = 500 + k * 1000
            if d > 0 and d >= d_lo:
                out.append((self._road_y(d), ROAD_SIGNS[(d // 1000) % len(ROAD_SIGNS)]))
            k += 1
        return out

    def draw_gantry_shadow(self):
        for y, _ in self._gantries():
            sh = pygame.Surface((ROAD_W, 30), pygame.SRCALPHA)
            sh.fill((0, 0, 0, 52))
            pygame.draw.rect(sh, (0, 0, 0, 40), (int(ROAD_W * 0.15), 4, int(ROAD_W * 0.7), 22))
            self.screen.blit(sh, (ROAD_X + 12, y + 14))

    def draw_gantry(self):
        """لافتة عملاقة فوق الطريق (العربيات بتعدّي من تحتها)."""
        s = self.screen
        for y, label in self._gantries():
            x0, x1 = ROAD_X - 30, ROAD_X + ROAD_W + 30
            for px_ in (x0, x1 - 16):                               # العمودين
                pygame.draw.rect(s, (30, 32, 38), (px_ + 2, y - 8, 16, 22), border_radius=3)
                pygame.draw.rect(s, (112, 116, 128), (px_, y - 10, 16, 22), border_radius=3)
                pygame.draw.rect(s, (170, 174, 186), (px_ + 2, y - 8, 4, 18), border_radius=2)
            pygame.draw.rect(s, (46, 48, 56), (x0 + 8, y - 4, x1 - x0 - 16, 12))
            pygame.draw.rect(s, (118, 122, 134), (x0 + 8, y - 6, x1 - x0 - 16, 10))
            pygame.draw.rect(s, (178, 182, 194), (x0 + 8, y - 6, x1 - x0 - 16, 2))
            bw = int(min(ROAD_W * 0.72, 440))
            bx = ROAD_X + (ROAD_W - bw) // 2
            pygame.draw.rect(s, (12, 40, 28), (bx - 3, y - 22, bw + 6, 44), border_radius=5)
            pygame.draw.rect(s, (20, 108, 70), (bx, y - 19, bw, 38), border_radius=4)
            pygame.draw.rect(s, (240, 240, 240), (bx + 2, y - 17, bw - 4, 34), 2, border_radius=3)
            self.text("small", label, WHITE, center=(bx + bw // 2, y), shadow=False)
            for lane in range(LANES):                               # أسهم الحارات الخضرا
                lx = lane_center(lane)
                pygame.draw.rect(s, (18, 18, 22), (lx - 8, y + 12, 16, 12), border_radius=2)
                pygame.draw.polygon(s, (70, 230, 110), [(lx, y + 14), (lx - 5, y + 21), (lx + 5, y + 21)])
                add_glow(s, lx, y + 18, 10, (14, 70, 30))

    def draw_world(self):
        s = self.screen
        self.draw_road_details()
        self.draw_roadside()
        self.draw_gantry_shadow()
        if self.mode in ("race", "trial"):
            self.draw_finish_line()
            self.draw_checkpoints()
        for e in self.enemies:
            s.blit(shadow_surface(e.rect.w, e.rect.h), (e.rect.x - 3, e.rect.y))
        s.blit(shadow_surface(self.player.w, self.player.h), (self.player.x - 3, self.player.y))
        for x in self.hazards + self.items + self.enemies:
            x.draw(s)
        for c in self.cops:
            if c.rect.top < HEIGHT + 20:
                c.draw(s, self.tick, self.night)
        gh = self.ghost
        ghost_over = self.taken >= 40          # بعد ما يتسحب شوية العربية تغطيه
        rage = 1.0 if self.taken else self.grab / 100.0
        if gh and not ghost_over and gh.rect.top < HEIGHT + 20:
            gh.draw(s, self.tick, self.night, rage)
        self.draw_slipstream()
        for r in self.racers:
            if -60 < r.rect.bottom and r.rect.top < HEIGHT + 20:
                r.draw(s, self.tick, self.night)
                if 24 < r.rect.top:
                    gm = int(round((r.dist - self.distance) / 5.0)) * 5
                    self.text("tiny", f"{r.name} {gm:+d}m", r.color, center=(r.rect.centerx, r.rect.top - 9))
        if self.night > 40:
            for e in self.enemies:
                if e.kind != "barrier":
                    for sx in ((0.5,) if e.kind == "bike" else (0.22, 0.78)):
                        add_glow(s, e.rect.x + e.rect.w * sx, e.rect.bottom - 3, 13, (150, 20, 20))
                    if e.kind == "bike":
                        add_glow(s, e.rect.centerx, e.rect.top - 4, 22, (70, 64, 40))
        if self.taken:
            self.draw_taken()
        else:
            self.draw_player()
        if gh and ghost_over:
            gh.draw(s, self.tick, self.night, rage)
        for p in self.particles:
            p.draw(s)
        self.draw_gantry()
        for t in self.texts:
            self.text("small", t[0], t[4], center=(int(t[1]), int(t[2])))

    # ---------------------------------------------------------- الرسم: واجهة اللعب
    def icon_fuel(self, x, y, col):
        s = self.screen
        pygame.draw.rect(s, col, (x - 7, y - 9, 12, 18), border_radius=3)
        pygame.draw.rect(s, (20, 22, 30), (x - 5, y - 7, 8, 6))
        pygame.draw.line(s, col, (x + 5, y - 4), (x + 9, y - 4), 2)
        pygame.draw.line(s, col, (x + 9, y - 4), (x + 9, y + 4), 2)

    def icon_nitro(self, x, y, col):
        s = self.screen
        pygame.draw.polygon(s, col, [(x, y - 10), (x + 7, y + 2), (x + 3, y + 10), (x - 3, y + 10), (x - 7, y + 2)])
        pygame.draw.polygon(s, shade(col, 1.5), [(x, y - 2), (x + 3, y + 4), (x, y + 9), (x - 3, y + 4)])

    def draw_gauge(self, cx, cy, r):
        s = self.screen
        s.blit(disc_surface(r + 6), (cx - r - 6, cy - r - 6))
        kmh = self.speed * 20 * WORLD_K
        frac = clamp(kmh / 320, 0.0, 1.0)
        for i in range(17):
            f = i / 16
            a = math.radians(135 + 270 * f)
            col = (70, 220, 120) if f < 0.5 else ORANGE if f < 0.8 else (235, 50, 50)
            if f > frac + 0.02:
                col = shade(col, 0.30)
            r1, r2 = r - 4, r - (13 if i % 2 == 0 else 9)
            pygame.draw.line(s, col, (cx + math.cos(a) * r1, cy + math.sin(a) * r1),
                             (cx + math.cos(a) * r2, cy + math.sin(a) * r2), 3 if i % 2 == 0 else 2)
        a = math.radians(135 + 270 * frac)
        pygame.draw.line(s, (255, 70, 60) if self.boosting else (240, 240, 245), (cx, cy),
                         (cx + math.cos(a) * (r - 16), cy + math.sin(a) * (r - 16)), 3)
        pygame.draw.circle(s, (230, 230, 235), (cx, cy), 5)
        rp = clamp(self.rpm, 0.0, 1.0)                    # عدّاد لفّات المحرك (قوس داخلي) + رقم الجير
        for i in range(12):
            f = i / 11
            a = math.radians(135 + 270 * f)
            col = (90, 200, 255) if f < 0.75 else (255, 90, 70)
            if f > rp:
                col = shade(col, 0.25)
            pygame.draw.line(s, col, (cx + math.cos(a) * (r - 18), cy + math.sin(a) * (r - 18)),
                             (cx + math.cos(a) * (r - 23), cy + math.sin(a) * (r - 23)), 2)
        redline = rp > 0.93 and (self.tick // 4) % 2 == 0
        self.text("font", str(self.gear + 1), (255, 90, 70) if redline else (150, 210, 255), center=(cx, cy - 20))
        self.text("font", f"{int(kmh)}", WHITE, center=(cx, cy + 24))
        self.text("tiny", "km/h", GRAY, center=(cx, cy + 41))

    def draw_mode_hud(self):
        m = WIDTH // 2
        gl = LEVEL_GOALS.get(self.mode)
        if gl:
            rem = max(0, gl[DIFFS.index(self.diff())] - int(self.distance))
            txt, col = ("LEVEL CLEARED", GREEN) if self.cleared else (f"CLEAR IN {rem} m", WHITE)
            if self.mode == "classic":
                self.panel(m - 70, 8, 140, 34, 150)
                self.text("tiny", txt, col, center=(m, 25))
            else:
                self.text("tiny", txt, col, center=(m, 106))
        if self.mode == "police":
            self.panel(m - 75, 8, 150, 84, 150)
            hot = self.busted > 40
            self.text("tiny", "BUSTED", RED if hot else GRAY, center=(m, 20))
            self.bar(m - 60, 30, 120, 12, self.busted / 100, RED)
            st = self.stars()
            for i in range(5):
                draw_star(self.screen, m - 40 + i * 20, 78, 7, (255, 214, 60) if i < st else (50, 52, 66))
            near = min((c.gap for c in self.cops), default=None)
            if near is not None and near < 90 and (self.tick // 8) % 2 == 0:
                self.text("tiny", "COP ON YOU!", RED, center=(m, 58))
            elif near is not None:
                self.text("tiny", f"COP {int(near * 0.0926)} m BEHIND", WHITE, center=(m, 58))
            else:
                self.text("tiny", "COPS DOWN!", GREEN, center=(m, 58))
        elif self.mode == "ghost":
            g = self.ghost
            hot = self.grab > 40
            self.panel(m - 80, 8, 160, 84, 150)
            self.text("tiny", "THE GHOSTS", (180, 130, 255) if hot else GRAY, center=(m, 20))
            self.bar(m - 60, 30, 120, 12, self.grab / 100, (150, 90, 235))
            if self.taken or (g and g.gap < 118 and self.grab > 0 and (self.tick // 8) % 2 == 0):
                self.text("tiny", "THEY GOT YOU!", (190, 140, 255), center=(m, 58))
            elif g:
                self.text("tiny", f"GHOST CAR {int(g.gap * 0.0926)} m BEHIND", WHITE, center=(m, 58))
            self.text("tiny", f"ESCAPE IN {max(0, self.dp['ghost_len'] - int(self.distance))} m", GREEN, center=(m, 76))
        elif self.mode == "trial":
            left = self.trial_left / FPS
            low = left < 10
            blink = low and (self.tick // 10) % 2 == 0
            self.panel(m - 75, 8, 150, 84, 150)
            self.text("tiny", "TIME LEFT", RED if low else GRAY, center=(m, 20))
            self.text("mid", fmt_time(left), RED if blink else (255, 90, 80) if low else WHITE, center=(m, 42))
            x0, x1, y = m - 62, m + 62, 68
            pygame.draw.rect(self.screen, (60, 64, 80), (x0, y - 2, x1 - x0, 4), border_radius=2)
            for d in TRIAL_CPS:
                cx_ = x0 + int((x1 - x0) * d / TRIAL_LEN)
                pygame.draw.line(self.screen, (90, 220, 255) if d <= self.distance else (110, 118, 140),
                                 (cx_, y - 5), (cx_, y + 5), 1)
            px = x0 + int((x1 - x0) * clamp(self.distance / TRIAL_LEN, 0, 1))
            pygame.draw.circle(self.screen, WHITE, (px, y), 6)
            pygame.draw.circle(self.screen, self.paint, (px, y), 4)
            bt = self.save.get(self.time_key(), 0.0)
            self.text("tiny", f"BEST {fmt_time(bt)}" if bt > 0 else "NO BEST TIME YET", GRAY, center=(m, 84))
        elif self.mode == "race":
            pos = self.race_position()
            total = len(self.racers) + 1
            col = GREEN if pos == 1 else YELLOW if pos == 2 else ORANGE if pos == 3 else RED
            self.panel(m - 75, 8, 150, 76, 150)
            self.text("tiny", "POSITION", GRAY, center=(m, 20))
            self.text("mid", f"{pos} / {total}", col, center=(m, 42))
            x0, x1, y = m - 62, m + 62, 70
            pygame.draw.rect(self.screen, (60, 64, 80), (x0, y - 2, x1 - x0, 4), border_radius=2)
            for r in self.racers:
                px = x0 + int((x1 - x0) * clamp(r.dist / RACE_LEN, 0, 1))
                pygame.draw.circle(self.screen, r.color, (px, y), 4)
            px = x0 + int((x1 - x0) * clamp(self.distance / RACE_LEN, 0, 1))
            pygame.draw.circle(self.screen, WHITE, (px, y), 6)
            pygame.draw.circle(self.screen, self.paint, (px, y), 4)
            if self.draft > 0.5:
                self.text("tiny", "SLIPSTREAM +NITRO", (120, 220, 255), center=(m, 98))
            for r in self.racers:                          # أسهم المنافسين اللي برّه الشاشة
                gm = int(round((r.dist - self.distance) / 5.0)) * 5
                if r.rect.bottom < -20:
                    mx = int(clamp(r.cx, ROAD_X + 24, ROAD_X + ROAD_W - 24))
                    pygame.draw.polygon(self.screen, r.color, [(mx, 132), (mx - 8, 146), (mx + 8, 146)])
                    self.text("tiny", f"{r.name} +{abs(gm)}m", r.color, center=(mx, 158))
                elif r.rect.top > HEIGHT + 10:
                    mx = int(clamp(r.cx, ROAD_X + 24, ROAD_X + ROAD_W - 24))
                    pygame.draw.polygon(self.screen, r.color, [(mx, HEIGHT - 20), (mx - 8, HEIGHT - 34), (mx + 8, HEIGHT - 34)])
                    self.text("tiny", f"{r.name} -{abs(gm)}m", r.color, center=(mx, HEIGHT - 46))

    def draw_hud(self):
        s = self.screen
        self.draw_mode_hud()
        # --- لوحة الأعلى يسار
        self.panel(HUD_L, 8, 190, 112, 150)
        self.text("tiny", "SCORE", GRAY, topleft=(HUD_L + 14, 14))
        self.text("mid", f"{self.score}", WHITE, topleft=(HUD_L + 14, 28))
        self.text("small", f"BEST {max(self.save[self.best_key()], self.score)}", GRAY, topleft=(HUD_L + 14, 66))
        for i in range(self.lives):
            draw_heart(s, HUD_L + 24 + i * 26, 100, 8, (255, 85, 115))
        if self.dmg > 0.02:                                   # شريط الضرر: لما يمتلي بتخسر روح
            self.bar(HUD_L + 14, 111, 162, 5, self.dmg, (255, 130, 70))
        # --- لوحة الأعلى يمين
        rx = HUD_R - 190
        self.panel(rx, 8, 190, 112, 150)
        self.text("tiny", "LEVEL", GRAY, topleft=(rx + 14, 14))
        self.text("mid", f"{self.level}", YELLOW, topleft=(rx + 14, 28))
        pygame.draw.circle(s, (190, 120, 10), (rx + 24, 80), 10)
        pygame.draw.circle(s, YELLOW, (rx + 24, 80), 8)
        self.text("font", f"x {self.coins}", YELLOW, topleft=(rx + 42, 68))
        self.text("small", f"{int(self.distance)} m", GRAY, topleft=(rx + 14, 94))
        # --- لوحة الرحلة: متوسط وأقصى سرعة
        self.panel(rx, 126, 190, 28, 130, 10)
        avg = int(self.avg_sum / self.avg_n) if self.avg_n else 0
        self.text("tiny", f"AVG {avg}   TOP {int(self.top_kmh)}", GRAY, center=(rx + 95, 140))
        # --- الوقود والنيترو
        by = HEIGHT - 86
        self.panel(HUD_L, by, 230, 76, 150)
        low = self.fuel < 25
        self.icon_fuel(HUD_L + 22, by + 20, RED if low else GREEN)
        self.bar(HUD_L + 44, by + 12, 170, 16, self.fuel / 100, RED if low else GREEN)
        self.icon_nitro(HUD_L + 22, by + 54, (80, 150, 255))
        self.bar(HUD_L + 44, by + 46, 170, 16, self.nitro / 100, (70, 140, 255))
        # --- العدّاد
        self.draw_gauge(HUD_R - 70, HEIGHT - 80, 62)
        # --- مؤقتات القوى
        rows = []
        if self.shield > 0:
            rows.append(("S", (50, 130, 230), self.shield / 480))
        if self.magnet > 0:
            rows.append(("M", (200, 60, 150), self.magnet / 480))
        if self.dbl > 0:
            rows.append(("x2", (232, 160, 20), self.dbl / 480))
        for i, (letter, col, frac) in enumerate(rows):
            y = by - 34 * (i + 1)
            self.panel(HUD_L, y, 230, 28, 140, 10)
            pygame.draw.circle(s, col, (HUD_L + 18, y + 14), 10)
            self.text("tiny", letter, WHITE, center=(HUD_L + 18, y + 14), shadow=False)
            self.bar(HUD_L + 40, y + 8, 176, 12, frac, col)
        if self.hard_drift and self.drift_t > 10:
            self.text("font", f"DRIFT  +{int(self.drift_t * 0.6)}", (255, 170, 60), center=(WIDTH // 2, 200))
        elif self.tow > 0.5:
            self.text("tiny", "SLIPSTREAM +NITRO", (120, 220, 255), center=(WIDTH // 2, 200))
        if self.combo > 1:
            self.text("mid", f"COMBO x{self.combo}", ORANGE, center=(WIDTH // 2, 130))
            self.bar(WIDTH // 2 - 50, 146, 100, 4, self.combo_timer / 180, ORANGE)
        if low and (self.tick // 15) % 2 == 0:
            self.panel(WIDTH // 2 - 90, 150, 180, 34, 170, 10)
            self.text("font", "LOW FUEL!", RED, center=(WIDTH // 2, 167))
        self.draw_missions()
        if self.banner > 0 and self.cine_on():
            if self.state not in ("gameover", "pause"):
                self.draw_title_card()
        elif self.banner > 0:
            self.panel(0, 215, WIDTH, 120, 130, 0)
            self.text("big", self.banner_text, YELLOW, center=(WIDTH // 2, 262))
            if self.banner_sub:
                self.text("mid", self.banner_sub, WHITE, center=(WIDTH // 2, 310))

    def draw_missions(self):
        s = self.screen
        if self.missions:
            y0, n = 128, len(self.missions)
            self.panel(HUD_L, y0, 190, 26 + 24 * n, 130, 10)
            head = f"MISSIONS   CHAIN x{self.mission_chain}" if self.mission_chain else "MISSIONS"
            self.text("tiny", head, GRAY, topleft=(HUD_L + 12, y0 + 6))
            for i, m in enumerate(self.missions):
                y = y0 + 26 + 24 * i
                prog = self.mission_progress(m)
                self.text("tiny", m["text"].format(m["target"]), WHITE, topleft=(HUD_L + 12, y))
                self.text("tiny", f"{prog}/{m['target']}", YELLOW, topright=(HUD_L + 178, y))
                self.bar(HUD_L + 12, y + 17, 166, 3, prog / m["target"], GREEN)
        if self.mtoast_t > 0 and SHOW_POPUPS:
            self.panel(WIDTH // 2 - 150, 358, 300, 46, 190, 12)
            self.text("small", "MISSION COMPLETE!", GREEN, center=(WIDTH // 2, 372))
            self.text("tiny", self.mtoast_text, WHITE, center=(WIDTH // 2, 392))
        if self.slowmo > 0:
            pygame.draw.rect(s, (120, 220, 255), (0, 0, WIDTH, HEIGHT), 3)

    # ---------------------------------------------------------- الرسم: الشاشات
    def draw_backdrop_cars(self, speed=5.0):
        s = self.screen
        for i, e in enumerate(self.bg_cars):
            e.move(0, speed - e.speed)
            if e.rect.top > HEIGHT + 40:
                self.bg_cars[i] = e = self.make_bg_car(-random.randint(120, 500))
            s.blit(shadow_surface(e.rect.w, e.rect.h), (e.rect.x - 3, e.rect.y))
            e.draw(s)
        self.draw_menu_fx()

    # ---------------------------------------------------------- تفاصيل الواجهة (ترحيب / نصايح / إحصائيات)
    def greeting(self):
        h = _time.localtime().tm_hour
        g = "GOOD MORNING" if 5 <= h < 12 else "GOOD AFTERNOON" if 12 <= h < 17 else "GOOD EVENING" if 17 <= h < 22 else "NIGHT DRIVE"
        return f"{g}, {DRIVERS[self.save['driver']]['name'].upper()}"

    def cleared_total(self):
        return sum(1 for md in MODES for j in range(len(DIFFS)) if self.is_cleared(md, j))

    def profile_line(self):
        return (f"CLEARED {self.cleared_total()}/{len(MODES) * len(DIFFS)}   •   CARS {len(self.save['unlocked_cars'])}/{len(PLAYER_CARS)}"
                f"   •   MISSIONS {int(self.save.get('missions_total', 0))}")

    def is_new_player(self):
        return (self.save["coins"] == 0 and self.cleared_total() == 0 and int(self.save.get("missions_total", 0)) == 0
                and all(self.save.get(k, 0) == 0 for k in BEST_KEY.values()))

    def fade_text(self, key, txt, color, center, alpha=1.0, maxw=None):
        img = self.render(key, txt, color)
        if maxw and img.get_width() > maxw:
            k = maxw / img.get_width()
            img = pygame.transform.smoothscale(img, (max(1, int(img.get_width() * k)), max(1, int(img.get_height() * k))))
        else:
            img = img.copy()
        img.set_alpha(int(255 * clamp(alpha, 0.0, 1.0)))
        self.screen.blit(img, img.get_rect(center=center))

    def tip_fade(self, period=480):
        ph = self.tick % period
        return min(1.0, ph / 30.0, (period - ph) / 30.0), (self.tick // period)

    def mode_status(self):
        if self.mode == "police":
            return f"BUSTED {int(self.busted)}%   •   COPS WRECKED {self.cops_wrecked}   •   WANTED LV {self.stars()}"
        if self.mode == "ghost":
            return f"ESCAPE IN {max(0, self.dp['ghost_len'] - int(self.distance))} m   •   GRAB {int(self.grab)}%"
        if self.mode == "race":
            return f"POSITION {self.race_position()}/{len(self.racers) + 1}   •   CHECKPOINT {self.cp_next}/5"
        if self.mode == "trial":
            return f"TIME LEFT {fmt_time(self.trial_left / FPS)}   •   CHECKPOINT {self.trial_cp}/{len(TRIAL_CPS)}"
        return f"FUEL {int(self.fuel)}%   •   NITRO {int(self.nitro)}%"

    def welcome_title(self):
        """سطح شعار اللعبة (DRIFT / X8) بسُمك ثلاثي الأبعاد - بيتبني مرة واحدة ويتخزّن."""
        ck = (LANG, WIDTH)
        cache = getattr(self, "_wel_title", None)
        if cache is None or cache[0] != ck:
            def block(txt, col, edge, depth=7):
                top = FONTS["huge"].render(txt, True, col)          # بدون ترجمة: اسم اللعبة ثابت
                dark = FONTS["huge"].render(txt, True, edge)
                shade_ = FONTS["huge"].render(txt, True, (0, 0, 0))
                w, h = top.get_size()
                surf = pygame.Surface((w + depth + 8, h + depth + 8), pygame.SRCALPHA)
                surf.blit(shade_, (depth + 4, depth + 5))
                for d in range(depth, 0, -1):
                    surf.blit(dark, (2 + int(d * 0.5), 2 + d))
                surf.blit(top, (2, 2))
                return surf
            a_ = block("DRIFT", YELLOW, (168, 96, 8))
            b_ = block("X8", WHITE, (66, 78, 118))
            lead = a_.get_height() - 22
            surf = pygame.Surface((max(a_.get_width(), b_.get_width()), lead + b_.get_height()), pygame.SRCALPHA)
            surf.blit(a_, ((surf.get_width() - a_.get_width()) // 2, 0))
            surf.blit(b_, ((surf.get_width() - b_.get_width()) // 2, lead))
            if surf.get_width() > WIDTH - 40:
                k = (WIDTH - 40) / surf.get_width()
                surf = pygame.transform.smoothscale(surf, (int(surf.get_width() * k), int(surf.get_height() * k)))
            self._wel_sil = pygame.mask.from_surface(surf).to_surface(setcolor=(255, 255, 255, 170), unsetcolor=(0, 0, 0, 0))
            cache = self._wel_title = (ck, surf)
        return cache[1]

    def driver_rank(self):
        """رتبة اللاعب حسب عدد الليفلات المجتازة: (الاسم، اللون، المنجز، الإجمالي)."""
        done, total = self.cleared_total(), len(MODES) * len(DIFFS)
        if done >= total:
            return "LEGEND", (255, 200, 60), done, total
        if done >= 11:
            return "ELITE", (200, 120, 255), done, total
        if done >= 7:
            return "PRO DRIVER", (90, 160, 255), done, total
        if done >= 3:
            return "STREET RACER", (110, 200, 120), done, total
        return "ROOKIE", (170, 178, 196), done, total

    def next_rank(self):
        """الرتبة الجاية: (الاسم، الحد المطلوب، حد الرتبة الحالية) أو None لو وصلت للآخر."""
        done, total = self.cleared_total(), len(MODES) * len(DIFFS)
        prev = 0
        for t, n in ((3, "STREET RACER"), (7, "PRO DRIVER"), (11, "ELITE"), (total, "LEGEND")):
            if done < t:
                return n, t, prev
            prev = t
        return None

    def draw_menu_side_cards(self):
        """بطاقتين جنب العربية في القائمة الرئيسية: مواصفات العربية + رتبة السائق وتقدّمه."""
        car = PLAYER_CARS[self.save["car"]]
        w, h, y = 170, 104, 184
        lx, rx = max(14, WIDTH // 2 - 266), min(WIDTH - 14 - w, WIDTH // 2 + 266 - w)   # قريبين من العربية حتى على الشاشات العريضة
        self.panel(lx, y, w, h, 150, 12)
        self.text("tiny", "CAR STATS", GRAY, topleft=(lx + 12, y + 8))
        rows = (("Speed", (car["speed"] - 1.10) / 0.65, ORANGE), ("Handling", (car["handling"] - 0.8) / 0.6, (70, 140, 255)),
                ("Armor", car["lives"] / 4, (235, 70, 80)))
        for i, (lb, fr, col) in enumerate(rows):
            ry = y + 28 + i * 24
            self.text("tiny", lb, WHITE, topleft=(lx + 12, ry))
            self.bar(lx + 12, ry + 17, w - 24, 4, clamp(fr, 0.06, 1.0), col)
        self.panel(rx, y, w, h, 150, 12)
        name, col, done, total = self.driver_rank()
        self.text("tiny", "RANK", GRAY, topleft=(rx + 12, y + 8))
        self.text("small", name, col, topleft=(rx + 12, y + 28))
        nxt = self.next_rank()
        if nxt:
            nn, t, prev = nxt
            self.bar(rx + 12, y + 56, w - 24, 6, clamp((done - prev) / max(1, t - prev), 0.05, 1.0), col)
            self.text("tiny", f"{done}/{total} CLEARED", WHITE, topleft=(rx + 12, y + 68))
            self.text("tiny", f"NEXT  {nn}  ({t})", GRAY, topleft=(rx + 12, y + 86))
        else:
            self.bar(rx + 12, y + 56, w - 24, 6, 1.0, col)
            self.text("tiny", f"{done}/{total} CLEARED", WHITE, topleft=(rx + 12, y + 68))
            self.text("tiny", "MAX RANK", col, topleft=(rx + 12, y + 86))

    def draw_welcome(self):
        s, m = self.screen, WIDTH // 2
        t = self.welcome_t
        cx, cy = m, 270            # مركز المؤثرات
        ny = 232                   # مركز شعار اللعبة
        self.draw_backdrop_cars()
        self.overlay(150)

        # ---------- طبقة شفافة: أشعة دوّارة + خطوط سرعة + موجات
        layer = self.wel_layer
        layer.fill((0, 0, 0, 0))
        k = min(1.0, t / 40)
        rot = t * 0.006
        for i in range(14):
            a0 = rot + i * math.tau / 14
            a1 = a0 + 0.16
            pts = [(cx, cy), (cx + math.cos(a0) * 700, cy + math.sin(a0) * 700),
                   (cx + math.cos(a1) * 700, cy + math.sin(a1) * 700)]
            pygame.draw.polygon(layer, (255, 170, 40, int(30 * k)), pts)
        for i in range(30):
            ang = i * math.tau / 30 + (i * 7 % 5) * 0.03
            ph = (t * (0.011 + (i % 4) * 0.004) + i * 0.137) % 1.0
            r0 = 60 + ph * ph * 520
            r1 = r0 + 14 + ph * 70
            col = (255, 255, 255, int(110 * ph * k)) if i % 3 else (255, 200, 90, int(140 * ph * k))
            pygame.draw.line(layer, col, (cx + math.cos(ang) * r0, cy + math.sin(ang) * r0),
                             (cx + math.cos(ang) * r1, cy + math.sin(ang) * r1), 2)
        for j in range(3):
            f = (t * 0.012 + j / 3) % 1.0
            pygame.draw.circle(layer, (255, 210, 60, int(110 * (1 - f) * k)), (cx, cy), int(f * 320) + 2, 2)
        if 74 <= t < 104:   # موجة صدمة لحظة ضربة الشعار
            f = (t - 74) / 30
            pygame.draw.circle(layer, (255, 240, 160, int(200 * (1 - f))), (m, ny), int(f * 300) + 2, 4)
        s.blit(layer, (0, 0))

        # ---------- نجوم بتلمع
        for x, y, ph, sz in self.wel_stars:
            v = 0.5 + 0.5 * math.sin(t * 0.08 + ph)
            r = max(1, int(sz * (0.4 + v)))
            add_glow(s, x, y, r * 2, (255, 230, 150))
            if v > 0.65:
                L = int(r * 1.8)
                pygame.draw.line(s, (255, 255, 235), (x - L, y), (x + L, y), 1)
                pygame.draw.line(s, (255, 255, 235), (x, y - L), (x, y + L), 1)

        # ---------- شريط سباق (checkered) فوق وتحت (في الوضع السينمائي بيتبدّل بأشرطة letterbox)
        cell = 14
        for row, (y0, sign) in enumerate(() if self.cine_on() else ((0, -1), (HEIGHT - 2 * cell, 1))):
            off = (t * 2 * sign) % (2 * cell)
            for r in range(2):
                for c in range(-2, WIDTH // cell + 3):
                    if (c + r) % 2 == 0:
                        pygame.draw.rect(s, (235, 235, 240), (c * cell + off, y0 + r * cell, cell, cell))
                    else:
                        pygame.draw.rect(s, (25, 25, 30), (c * cell + off, y0 + r * cell, cell, cell))
            ly = y0 + 2 * cell if row == 0 else y0 - 2
            pygame.draw.line(s, YELLOW, (0, ly), (WIDTH, ly), 2)

        # ---------- شاشة العنوان (على طريقة الألعاب الكبيرة): المطوّر ← الشعار بضربة ← شعار ترويجي ← بروفايل اللاعب
        cin = self.cine_on()

        def wtext(key, txt, col, y, track, alpha, maxw=WIDTH - 50):
            if cin:
                self.text_sp(key, txt, col, center=(m, int(y)), track=track, shadow=False, maxw=maxw, alpha=alpha)
            else:
                self.fade_text(key, txt, col, (m, int(y)), alpha, maxw)

        # 1) سطر "المطوّر يقدّم" بينزل بهدوء
        pa = clamp((t - 16) / 30.0, 0.0, 1.0)
        if pa > 0:
            wtext("small", "ENG. ABDLRHMAN WALEED  PRESENTS", (196, 204, 222), 112 + 16 * (1 - ease_out_cubic(pa)), 6, pa)

        # 2) شعار اللعبة: بيتكبّس من قدّام بضربة + وهج + لمعة بتعدّي عليه
        title = self.welcome_title()
        tp = clamp((t - 44) / 30.0, 0.0, 1.0)
        if tp > 0:
            add_glow(s, m, ny, int(150 + 22 * math.sin(t * 0.05)), (112, 64, 10))
            if tp < 1.0:
                img = pygame.transform.rotozoom(title, 0, 1.0 + 1.3 * (1.0 - ease_out_cubic(tp)))
                img.set_alpha(int(255 * min(1.0, tp * 2.5)))
            else:
                img = title
            rect = img.get_rect(center=(m, ny))
            s.blit(img, rect)
            ph = ((t - 112) % 170) / 40 if t >= 112 else 9
            if ph < 1 and tp >= 1.0:
                w, h = title.get_size()
                sil = self._wel_sil.copy()
                x = -40 + ph * (w + 80)
                band = pygame.Surface((w, h), pygame.SRCALPHA)
                pygame.draw.polygon(band, (255, 255, 255, 255), [(x, 0), (x + 38, 0), (x + 12, h), (x - 26, h)])
                sil.blit(band, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
                s.blit(sil, rect)
        if t == 76:   # شرارات لحظة الضربة
            for _ in range(46):
                a = random.uniform(0, math.tau)
                sp = random.uniform(2, 7)
                col = random.choice([YELLOW, ORANGE, WHITE])
                self.wel_parts.append(Particle(m, ny, col, math.cos(a) * sp, math.sin(a) * sp, 42, 5, "glow"))

        # 3) خط زخرفي بيتمدد + الشعار الترويجي
        grow = ease_out_cubic(clamp((t - 96) / 35, 0, 1))
        if grow > 0:
            half = int(150 * grow)
            pygame.draw.line(s, YELLOW, (m - half, 322), (m + half, 322), 3)
            if grow > 0.2:
                for dx in (-half, 0, half):
                    pygame.draw.polygon(s, YELLOW, [(m + dx, 314), (m + dx + 7, 322), (m + dx, 330), (m + dx - 7, 322)])
        ta = clamp((t - 108) / 28.0, 0.0, 1.0)
        if ta > 0:
            wtext("small", "ENGINE ON.  LIMITS OFF.", (255, 214, 120), 348, 6, ta)

        # 4) بروفايل اللاعب: ترحيب + رتبة بنجوم + تقدم + نصيحة
        ga = clamp((t - 132) / 30.0, 0.0, 1.0)
        if ga > 0:
            dname = DRIVERS[self.save["driver"]]["name"].upper()
            if self.is_new_player():
                self.fade_text("small", f"WELCOME, {dname}!", (255, 220, 140), (m, 376), ga, WIDTH - 40)
                self.fade_text("small", "YOUR LEGEND STARTS NOW", WHITE, (m, 400), ga, WIDTH - 40)
                self.fade_text("tiny", "← →  STEER     ↑  GAS     ↓  BRAKE     SPACE  NITRO", (200, 206, 222), (m, 424), ga, WIDTH - 30)
                self.fade_text("tiny", "Dodge traffic, collect coins and unlock new levels", GRAY, (m, 444), ga, WIDTH - 30)
            else:
                rname, rcol, done, total = self.driver_rank()
                self.fade_text("small", f"WELCOME BACK, {dname}", (255, 220, 140), (m, 372), ga, WIDTH - 40)
                rimg = self.render("small", rname, rcol)
                rw = rimg.get_width()
                ry = 396
                rimg = rimg.copy()
                rimg.set_alpha(int(255 * ga))
                s.blit(rimg, rimg.get_rect(center=(m, ry)))
                if ga > 0.5:
                    for sx in (m - rw // 2 - 18, m + rw // 2 + 18):
                        draw_star(s, sx, ry, 7, rcol)
                self.bar(m - 90, 410, 180, 6, done / max(1, total), rcol)
                self.fade_text("tiny", f"{done}/{total} LEVELS   •   COINS {self.save['coins']}   •   CARS {len(self.save['unlocked_cars'])}/{len(PLAYER_CARS)}",
                               GRAY, (m, 430), ga, WIDTH - 30)
                a, n = self.tip_fade()
                self.fade_text("tiny", "TIP:  " + TIPS[n % len(TIPS)], (150, 200, 255), (m, 452), a * ga, WIDTH - 30)

        # ---------- العربية بتدخل من تحت ولهبها (نيترو) بيطلع من ورا
        car = PLAYER_CARS[self.save["car"]]
        paint = PAINTS[self.save["paint"]][1]
        img = car_surface(car["kind"], paint, accent_for(paint), True, 1.7)
        e = ease_out_cubic(clamp((t - 8) / 100, 0, 1))
        start_y, end_y = HEIGHT + 120, 545
        car_y = start_y + (end_y - start_y) * e
        moving = e < 1
        sway = 0.0 if moving else math.sin(t * 0.045) * 7
        bob = 0.0 if moving else math.sin(t * 0.07) * 4
        car_x = m + sway
        tail = car_y + bob + img.get_height() / 2 - 6
        for _ in range(3 if moving else 2):
            col = random.choice([(255, 150, 30), (255, 220, 80), (90, 160, 255)])
            self.wel_parts.append(Particle(car_x + random.uniform(-9, 9), tail, col, random.uniform(-0.6, 0.6),
                                           random.uniform(3, 6), random.randint(10, 18), random.uniform(9, 14), "glow"))
        if self.tick % 2 == 0:
            self.wel_parts.append(Particle(car_x, tail + 8, (90, 90, 96), random.uniform(-1, 1),
                                           random.uniform(2, 3.5), 30, 8, "smoke", 1.5))
        for p in self.wel_parts:
            p.update()
        self.wel_parts = [p for p in self.wel_parts if p.life > 0][-260:]
        add_glow(s, car_x, car_y + 20, 120, (50, 60, 110))
        for p in self.wel_parts:
            p.draw(s)
        rc = pygame.transform.rotozoom(img, -sway * 0.5, 1.0)
        s.blit(rc, rc.get_rect(center=(car_x, car_y + bob)))

        # ---------- اضغط للبدء (نبض ناعم) + اختصار اللغة
        if t > 120:
            pulse = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * 0.09))
            wtext("small", "TAP TO START" if self.touch_on else "PRESS ENTER OR CLICK TO START", WHITE, HEIGHT - 72, 5, pulse)
            lang_tag = "عربي" if LANG == "en" else "ENGLISH"
            self.fade_text("tiny", f"L  {lang_tag}", (140, 146, 168), (m, HEIGHT - 46), clamp((t - 130) / 30.0, 0.0, 1.0), WIDTH - 30)

        # ---------- دخول وخروج تدريجي (Fade)
        fade = max(255 - t * 9, 0)
        if fade > 0:
            self.flash_surf.fill((0, 0, 0, min(255, fade)))
            s.blit(self.flash_surf, (0, 0))

    # ---------------------------------------------------------- خلفية متحركة للقوائم (هادية وناعمة)
    def menu_fx_init(self):
        rnd = random.Random(11)
        # شرر ناعم قليل العدد
        self.fx_embers = [[rnd.random(), rnd.random(), rnd.uniform(0.10, 0.28), rnd.uniform(0, 6.28)] for _ in range(16)]

    def draw_menu_fx(self):
        """شرر خفيف بلون الطور في خلفية القوائم."""
        s, t = self.screen, self.tick
        if not hasattr(self, "fx_embers"):
            self.menu_fx_init()
        col = MODE_COLORS.get(self.mode, YELLOW)
        # شرر خفيف
        for ex, ey, sp, ph in self.fx_embers:
            y = HEIGHT - ((ey * HEIGHT + t * sp) % (HEIGHT + 20))
            x = ex * WIDTH + math.sin(t * 0.02 + ph) * 14
            add_glow(s, x, y, 9, tint(col, 0.45 + 0.25 * math.sin(t * 0.05 + ph)))

    # ---------------------------------------------------------- واجهة موحّدة (أزرار / هيدر / اختصارات)
    def sl(self, i=0):
        """إزاحة أفقية للدخول: العناصر بتنزلق بالتتابع (للأمام من اليمين، للرجوع من الشمال)."""
        e = ease_out_cubic(clamp((self.ui_age - i * 3) / 16.0, 0.0, 1.0))
        return int(self.ui_dir * 44 * (1.0 - e))

    def hot(self, rect, action, arg=None, hover=None):
        """بيسجّل منطقة قابلة للضغط. hover = (اسم متغير, قيمة) بيتحدد لما الماوس يعدّي عليها."""
        self.hots.append((pygame.Rect(rect), action, arg, hover))

    def ui_button(self, rect, label, action, arg=None, hover=None, focused=False, primary=False,
                  sub=None, disabled=False, accent=None, font="font", ox=0):
        s = self.screen
        r = pygame.Rect(rect)
        self.hot(r, action, arg, hover)
        r.x += ox
        accent = accent or YELLOW
        pulse = 0.5 + 0.5 * math.sin(self.tick * 0.12)
        if self.cine_on():
            track = {"tiny": 1, "small": 2, "font": 3, "mid": 4}.get(font, 2)
            if disabled:
                self.panel(r.x, r.y, r.w, r.h, 110, 4)
                tcol, scol = (100, 104, 120), (84, 88, 104)
            elif primary:
                s.blit(self.tint_panel(r.w, r.h, accent, 0.62 if focused else 0.42), (r.x, r.y))
                pygame.draw.rect(s, accent if focused else shade(accent, 0.7), r, 2 if focused else 1, border_radius=4)
                tcol, scol = (WHITE if focused else (232, 236, 246)), (200, 204, 216)
            else:
                self.panel(r.x, r.y, r.w, r.h, 220 if focused else 120, 4)
                if focused:
                    pygame.draw.rect(s, tuple(int(c * (0.65 + 0.35 * pulse)) for c in accent), r, 1, border_radius=4)
                    pygame.draw.rect(s, accent, (r.x + 5, r.y + 7, 3, r.h - 14))
                tcol, scol = (WHITE if focused else (186, 192, 210)), GRAY
            if focused and not disabled:                # لمعة بتعدّي على الحافة السفلية
                sx = r.x + int((self.tick * 4) % (r.w + 160)) - 80
                x0, x1 = max(r.x + 3, sx), min(r.right - 3, sx + 70)
                if x1 > x0:
                    pygame.draw.line(s, shade(accent, 1.35), (x0, r.bottom - 2), (x1, r.bottom - 2), 2)
            if sub:
                self.text_sp(font, label, tcol, center=(r.centerx, r.y + int(r.h * 0.36)), track=track, maxw=r.w - 28)
                self.text_sp("tiny", sub, scol, center=(r.centerx, r.y + int(r.h * 0.76)), track=2, shadow=False, maxw=r.w - 24)
            else:
                self.text_sp(font, label, tcol, center=r.center, track=track, maxw=r.w - 28)
            return
        if primary:
            base = (70, 74, 90) if disabled else (shade(accent, 1.1) if focused else accent)
            pygame.draw.rect(s, shade(base, 0.5), (r.x, r.y + 3, r.w, r.h), border_radius=14)
            pygame.draw.rect(s, base, (r.x, r.y, r.w, r.h - 1), border_radius=14)
            if focused and not disabled:
                pygame.draw.rect(s, WHITE, (r.x, r.y, r.w, r.h - 1), 3, border_radius=14)
            tcol = (150, 154, 170) if disabled else (22, 22, 28)
            scol = (130, 134, 150) if disabled else (60, 52, 20)
            shadow = False
        else:
            self.panel(r.x, r.y, r.w, r.h, 235 if focused else 170, 14)
            if focused:
                edge = tuple(int(c * (0.7 + 0.3 * pulse)) for c in accent)
                pygame.draw.rect(s, edge, r, 2, border_radius=14)
                pygame.draw.rect(s, accent, (r.x + 7, r.y + 9, 4, r.h - 18), border_radius=2)
            tcol = (110, 114, 130) if disabled else (WHITE if focused else (205, 210, 225))
            scol, shadow = GRAY, True
        if sub:
            self.text(font, label, tcol, center=(r.centerx, r.y + int(r.h * 0.36)), shadow=shadow)
            self.text("tiny", sub, scol, center=(r.centerx, r.y + int(r.h * 0.76)), shadow=False)
        else:
            self.text(font, label, tcol, center=r.center, shadow=shadow)

    def ui_arrow(self, cx, cy, sign, action, arg, r=26):
        s = self.screen
        rect = pygame.Rect(cx - r - 4, cy - r - 4, 2 * r + 8, 2 * r + 8)
        self.hot(rect, action, arg)
        hov = rect.collidepoint(self.mouse)
        pygame.draw.circle(s, (46, 54, 84) if hov else (34, 40, 64), (cx, cy), r)
        pygame.draw.circle(s, YELLOW if hov else (120, 130, 170), (cx, cy), r, 2)
        k = r * 0.42
        pygame.draw.polygon(s, WHITE, [(cx + sign * k, cy), (cx - sign * k * 0.6, cy - k * 0.85),
                                       (cx - sign * k * 0.6, cy + k * 0.85)])

    def ui_coins(self):
        s = self.screen
        txt = self.render("small", f"{self.save['coins']}", YELLOW)
        x = WIDTH - 14 - txt.get_width()
        s.blit(txt, (x, 23 - txt.get_height() // 2))
        cx = x - 16
        pygame.draw.circle(s, (170, 120, 20), (cx, 24), 9)
        pygame.draw.circle(s, YELLOW, (cx, 23), 9)
        pygame.draw.circle(s, (255, 240, 150), (cx, 23), 5, 2)

    def ui_header(self, crumbs, back=True):
        """شريط علوي موحّد: زرار رجوع + مسار الصفحة (breadcrumb) + الكوينز."""
        s = self.screen
        if self.cine_on():                              # شريط letterbox أسود نضيف
            pygame.draw.rect(s, (0, 0, 0), (0, 0, WIDTH, 46))
            pygame.draw.line(s, (50, 54, 68), (0, 46), (WIDTH, 46), 1)
            pygame.draw.line(s, shade(MODE_COLORS.get(self.mode, YELLOW), 0.85), (WIDTH // 2 - 44, 46), (WIDTH // 2 + 44, 46), 2)
        else:
            self.panel(0, 0, WIDTH, 46, 210, 0)
            pygame.draw.line(s, (70, 76, 98), (0, 46), (WIDTH, 46), 1)
        if back:
            r = pygame.Rect(10, 8, 96, 30)
            self.hot(r, "back")
            hov = r.collidepoint(self.mouse)
            self.panel(r.x, r.y, r.w, r.h, 235 if hov else 150, 10)
            if hov:
                pygame.draw.rect(s, YELLOW, r, 2, border_radius=10)
            self.text("small", "‹  BACK", YELLOW if hov else WHITE, center=r.center)
        imgs = []
        for i, c in enumerate(crumbs):
            last = i == len(crumbs) - 1
            imgs.append(self.render("small", c, YELLOW if last else GRAY))
            if not last:
                imgs.append(self.render("small", "  ›  ", (90, 96, 118)))
        x = WIDTH // 2 - sum(im.get_width() for im in imgs) // 2
        for im in imgs:
            s.blit(im, (x, 23 - im.get_height() // 2))
            x += im.get_width()
        self.ui_coins()

    def ui_tabs(self, labels, active, action, y=54):
        s, m = self.screen, WIDTH // 2
        tw, gap = 150, 10
        x0 = m - (len(labels) * tw + (len(labels) - 1) * gap) // 2
        for i, lb in enumerate(labels):
            r = pygame.Rect(x0 + i * (tw + gap), y, tw, 32)
            on = i == active
            self.hot(r, action, i)
            self.panel(r.x, r.y, r.w, r.h, 225 if on else 120, 10)
            if on:
                pygame.draw.rect(s, YELLOW, r, 2, border_radius=10)
            self.text("small", lb, YELLOW if on else GRAY, center=r.center)

    def ui_hints(self, items):
        """شريط الاختصارات السفلي: [زرار] وصفه."""
        s = self.screen
        y = HEIGHT - FOOT_H
        cin = self.cine_on()
        if cin:
            pygame.draw.rect(s, (0, 0, 0), (0, y, WIDTH, FOOT_H))
            pygame.draw.line(s, (50, 54, 68), (0, y), (WIDTH, y), 1)
        else:
            self.panel(0, y, WIDTH, FOOT_H, 210, 0)
            pygame.draw.line(s, (70, 76, 98), (0, y), (WIDTH, y), 1)
        chips = [(self.render("tiny", k, WHITE), self.render("tiny", lb, GRAY)) for k, lb in items]
        gap = 16
        total = sum(k.get_width() + 14 + 6 + lb.get_width() for k, lb in chips) + gap * (len(chips) - 1)
        x = WIDTH // 2 - total // 2
        cy = y + FOOT_H // 2
        for k, lb in chips:
            w = k.get_width() + 14
            pygame.draw.rect(s, (14, 16, 22) if cin else (40, 46, 68), (x, cy - 10, w, 20), border_radius=3 if cin else 6)
            pygame.draw.rect(s, (96, 104, 130) if cin else (110, 120, 150), (x, cy - 10, w, 20), 1, border_radius=3 if cin else 6)
            s.blit(k, (x + 7, cy - k.get_height() // 2))
            x += w + 6
            s.blit(lb, (x, cy - lb.get_height() // 2))
            x += lb.get_width() + gap

    def ui_pips(self, md, x, y, spacing=22):
        """3 دواير لحالة الليفلات (مقفول / مفتوح / مخلّص) + علامة على الليفل الحالي."""
        s = self.screen
        ul = self.save["unlocked"].get(md, 1)
        curj = DIFFS.index(self.save["diff"].get(md, "normal"))
        for j, dn in enumerate(DIFFS):
            cx, col = x + j * spacing, DIFF_COLORS[dn]
            if j >= ul:
                pygame.draw.circle(s, (62, 64, 78), (cx, y), 5)
            elif self.is_cleared(md, j):
                pygame.draw.circle(s, col, (cx, y), 6)
            else:
                pygame.draw.circle(s, col, (cx, y), 6, 2)
            if j == curj:
                pygame.draw.circle(s, WHITE, (cx, y), 9, 1)

    # ---------------------------------------------------------- الشاشة الرئيسية
    def draw_menu(self):
        s, m = self.screen, WIDTH // 2
        self.draw_backdrop_cars()
        self.overlay(112)
        cin = self.cine_on()
        if cin:                                         # شريط علوي أسود فيه الكوينز
            pygame.draw.rect(s, (0, 0, 0), (0, 0, WIDTH, 30))
            pygame.draw.line(s, (50, 54, 68), (0, 30), (WIDTH, 30), 1)
        self.ui_coins()
        self.text("tiny", self.profile_line(), GRAY, topleft=(10, 8))
        add_glow(s, m, 100, 150, (90, 55, 10))
        ox = self.sl(0)
        if cin:
            self.text_sp("tiny", "ABDLRHMAN WALEED  PRESENTS", GRAY, center=(m + ox, 54), track=5, shadow=False, maxw=WIDTH - 40)
            add_streak(s, m + ox, 100, min(620, WIDTH - 20), (86, 64, 24))
            self.text_sp("big", "DRIFT X8", WHITE, center=(m + ox, 100), track=16, maxw=WIDTH - 60)
            lw = min(190, WIDTH // 2 - 60)
            for sx in (-1, 1):
                pygame.draw.line(s, (120, 126, 146), (m + ox + sx * 34, 144), (m + ox + sx * (34 + lw), 144), 1)
            pygame.draw.polygon(s, YELLOW, [(m + ox, 135), (m + ox + 9, 144), (m + ox, 153), (m + ox - 9, 144)])
        else:
            self.text("huge", "DRIFT X8", YELLOW, center=(m + ox, 98))
        car = PLAYER_CARS[self.save["car"]]
        paint = PAINTS[self.save["paint"]][1]
        add_glow(s, m, 236, 110, (50, 60, 100))
        img = car_surface(car["kind"], paint, accent_for(paint), True, 1.5)
        rot = pygame.transform.rotozoom(img, math.sin(self.tick * 0.03) * 5, 1.0)
        s.blit(rot, rot.get_rect(center=(m + ox, 236)))
        self.text("small", f"{car['name'].upper()}  •  {PAINTS[self.save['paint']][0].upper()}", WHITE, center=(m, 318))
        self.text("tiny", self.greeting(), GRAY, center=(m, 338))
        if WIDTH >= 520:
            self.draw_menu_side_cards()

        bw = min(320, WIDTH - 40)
        x = m - bw // 2
        lv = DIFFS.index(self.diff()) + 1
        self.ui_button((x, 364, bw, 62), "PLAY", "menu_item", 0, ("focus", 0), self.focus == 0, primary=True,
                       sub=f"{MODE_NAMES[self.mode]}  •  LEVEL {lv}", font="mid", ox=self.sl(1))
        self.ui_button((x, 436, bw, 44), "GARAGE", "menu_item", 1, ("focus", 1), self.focus == 1, ox=self.sl(2))
        self.ui_button((x, 488, bw, 44), "SETTINGS", "menu_item", 2, ("focus", 2), self.focus == 2, ox=self.sl(3))
        armed = self.quit_arm > 0
        if armed:
            self.quit_arm -= 1
        self.ui_button((x, 540, bw, 44), "PRESS AGAIN TO QUIT" if armed else "QUIT", "menu_item", 3, ("focus", 3),
                       self.focus == 3, accent=RED if armed else None, ox=self.sl(4))

        self.panel(m - 150, 596, 300, 34, 155, 14)
        if self.mode == "trial" and self.save.get(self.time_key(), 0) > 0:
            self.text("small", f"BEST  {fmt_time(self.save[self.time_key()])}", YELLOW, center=(m - 67, 613))
        else:
            self.text("small", f"BEST  {self.save[self.best_key()]}", YELLOW, center=(m - 67, 613))
        pygame.draw.line(s, (130, 140, 165), (m, 604), (m, 622), 1)
        self.text("small", f"COINS  {self.save['coins']}", YELLOW, center=(m + 70, 613))
        mode_label = {"morning": "MORNING", "sunset": "SUNSET", "evening": "EVENING"}[self.time_mode]
        mode_color = {"morning": (255, 220, 145), "sunset": (255, 150, 90), "evening": (190, 190, 255)}[self.time_mode]
        self.text("tiny", f"T  {mode_label}      Y  RAIN      L  " + ("عربي" if LANG == "en" else "ENGLISH"), mode_color, center=(m, 646))
        a, n = self.tip_fade(420)
        if n % 2 == 0:
            self.fade_text("tiny", "DEVELOPED BY " + DEVELOPER, GRAY, (m, 666), a, WIDTH - 30)
        else:
            self.fade_text("tiny", "TIP:  " + TIPS[(n // 2) % len(TIPS)], (150, 200, 255), (m, 666), a, WIDTH - 30)
        self.ui_hints([("↑ ↓", "MOVE"), ("ENTER", ("PLAY", "GARAGE", "SETTINGS", "QUIT")[clamp(self.focus, 0, 3)]),
                       ("G", "GARAGE"), ("ESC", "QUIT")])

    # ---------------------------------------------------------- اختيار الطور
    def draw_modes(self):
        s, m = self.screen, WIDTH // 2
        self.draw_backdrop_cars()
        self.overlay(130)
        self.ui_header(["MENU", "SELECT MODE"])
        pw = min(500, WIDTH - 24)
        x0 = m - pw // 2
        ch, gap, y0 = 104, 10, 62
        for i, md in enumerate(MODES):
            r = pygame.Rect(x0, y0 + i * (ch + gap), pw, ch)
            sel, col = i == self.mode_i, MODE_COLORS[md]
            self.hot(r, "mode_pick", i, ("mode_i", i))
            rr = r.move(self.sl(i), 0)
            self.panel(rr.x, rr.y, rr.w, rr.h, 220 if sel else 130, 14)
            pygame.draw.rect(s, col, (rr.x, rr.y + 10, 6, rr.h - 20), border_radius=3)
            if sel:
                pygame.draw.rect(s, WHITE, rr, 2, border_radius=14)
            c = (rr.x + 50, rr.centery)
            pygame.draw.circle(s, (34, 40, 64), c, 28)
            pygame.draw.circle(s, col, c, 28, 3)
            self.text("mid", str(i + 1), col, center=c)
            tx = rr.x + 96
            self.text("mid", MODE_NAMES[md], WHITE if sel else (205, 210, 225), topleft=(tx, rr.y + 12))
            self.ui_pips(md, rr.right - 62, rr.y + 28, 22)
            if md == self.save.get("mode"):
                self.text("tiny", "LAST PLAYED", col, topright=(rr.right - 16, rr.y + 4))
            elif self.save.get(BEST_KEY[md], 0) == 0 and self.save["unlocked"].get(md, 1) <= 1:
                self.text("tiny", "NEW", YELLOW, topright=(rr.right - 16, rr.y + 4))
            self.text("tiny", MODE_DESC[md], GRAY if not sel else WHITE, topleft=(tx, rr.y + 52))
            curj = DIFFS.index(self.save["diff"].get(md, "normal"))
            ul = self.save["unlocked"].get(md, 1)
            self.text("tiny", f"{ul} / {len(DIFFS)} LEVELS OPEN", (130, 134, 150), topleft=(tx, rr.y + 76))
            self.text("tiny", self.level_best(md, curj), YELLOW, topright=(rr.right - 16, rr.y + 76))
            done_n = sum(1 for jj in range(len(DIFFS)) if self.is_cleared(md, jj))
            pygame.draw.rect(s, (40, 44, 62), (tx, rr.y + 98, rr.w - 96 - 16, 3), border_radius=1)
            if done_n:
                pygame.draw.rect(s, col, (tx, rr.y + 98, int((rr.w - 112) * done_n / len(DIFFS)), 3), border_radius=1)
        self.text("tiny", "Progress and best scores are saved separately for each mode", GRAY,
                  center=(m, y0 + 5 * (ch + gap) + 12))
        self.text("tiny", f"TOTAL CLEARED {self.cleared_total()}/{len(MODES) * len(DIFFS)}   •   CURRENT: {MODE_NAMES[self.mode]}",
                  YELLOW, center=(m, y0 + 5 * (ch + gap) + 32))
        self.ui_hints([("↑ ↓", "MOVE"), ("ENTER", "SELECT"), ("1-5", "QUICK"), ("ESC", "BACK")])

    # ---------------------------------------------------------- اختيار الليفل
    def draw_levels(self):
        """شاشة الليفل: بدّل الطور بالأسهم، اختار الليفل، وابدأ مباشرة."""
        s, m = self.screen, WIDTH // 2
        self.draw_backdrop_cars()
        self.overlay(130)
        self.ui_header(["PLAY", MODE_NAMES[self.mode], "LEVEL"])
        pw = min(500, WIDTH - 24)
        x0 = m - pw // 2
        col = MODE_COLORS[self.mode]
        ox = self.sl(0)
        self.ui_arrow(x0 + 30, 78, -1, "step_mode", -1, 20)
        self.ui_arrow(x0 + pw - 30, 78, 1, "step_mode", 1, 20)
        self.text("mid", MODE_NAMES[self.mode], col, center=(m + ox, 76))
        self.text("tiny", MODE_DESC[self.mode], GRAY, center=(m + ox, 102))
        for i, md in enumerate(MODES):
            cx = m + (i - (len(MODES) - 1) / 2) * 16
            if md == self.mode:
                pygame.draw.circle(s, col, (int(cx), 120), 5)
            else:
                pygame.draw.circle(s, (80, 86, 108), (int(cx), 120), 3)

        ul = self.save["unlocked"].get(self.mode, 1)
        rw, ch = pw - 20, 108
        for j, dn in enumerate(DIFFS):
            rect = pygame.Rect(m - rw // 2, 134 + j * (ch + 10), rw, ch)
            sel, locked, dcol = j == self.lv_cur, j >= ul, DIFF_COLORS[dn]
            self.hot(rect, "lv_pick", j, ("lv_cur", j))
            rr = rect.move(self.sl(j + 1), 0)
            self.panel(rr.x, rr.y, rr.w, rr.h, 215 if sel else 120, 14)
            pygame.draw.rect(s, (80, 84, 100) if locked else dcol, (rr.x, rr.y + 8, 6, rr.h - 16), border_radius=3)
            if sel:
                pygame.draw.rect(s, WHITE, rr, 2, border_radius=14)
            c = (rr.x + 48, rr.centery)
            pygame.draw.circle(s, (34, 40, 64), c, 26)
            pygame.draw.circle(s, (90, 94, 110) if locked else dcol, c, 26, 3)
            if locked:
                pygame.draw.rect(s, (120, 124, 140), (c[0] - 9, c[1] - 2, 18, 14), border_radius=3)
                pygame.draw.arc(s, (120, 124, 140), (c[0] - 6, c[1] - 14, 12, 14), 0, math.pi, 2)
            else:
                self.text("mid", str(j + 1), dcol, center=c)
            x = rr.x + 90
            self.text("mid", f"LEVEL {j + 1}  {DIFF_NAMES[dn]}", (120, 124, 140) if locked else dcol, topleft=(x, rr.y + 10))
            if locked:
                tag, tcol = "LOCKED", (140, 144, 160)
            elif self.is_cleared(self.mode, j):
                tag, tcol = "CLEARED", GREEN
            else:
                tag, tcol = "NEW", YELLOW
            self.text("tiny", tag, tcol, topright=(rr.right - 16, rr.y + 16))
            for kk in range(3):                                   # مقياس الصعوبة (3 أعمدة)
                bh = 5 + kk * 3
                pygame.draw.rect(s, dcol if (kk <= j and not locked) else (62, 64, 78),
                                 (rr.right - 16 - 3 * 9 + kk * 9 + 3, rr.y + 40 - bh, 6, bh), border_radius=1)
            self.text("tiny", self.level_info(self.mode, j), (130, 134, 150) if locked else WHITE, topleft=(x, rr.y + 46))
            goal = f"UNLOCKS LEVEL {j + 2}: {self.clear_hint(j)}" if j < len(DIFFS) - 1 else f"FINAL LEVEL: {self.clear_hint(j)}"
            self.text("tiny", goal, (110, 114, 130) if locked else YELLOW, topleft=(x, rr.y + 64))
            self.text("small", self.level_best(self.mode, j), (110, 114, 130) if locked else GRAY, topleft=(x, rr.y + 84))

        # --- بطاقة التجهيز (السيارة + السائق) + زرار الجراج
        lp = pygame.Rect(m - rw // 2, 134 + 3 * (ch + 10), rw, 70)
        lo = self.sl(4)
        self.panel(lp.x + lo, lp.y, lp.w, lp.h, 175, 14)
        car = PLAYER_CARS[self.save["car"]]
        paint = PAINTS[self.save["paint"]][1]
        mini = car_surface(car["kind"], paint, accent_for(paint), True, 0.5)
        s.blit(mini, mini.get_rect(center=(lp.x + lo + 44, lp.centery)))
        self.text("small", f"{car['name'].upper()}  •  {PAINTS[self.save['paint']][0].upper()}", WHITE, topleft=(lp.x + lo + 86, lp.y + 14))
        self.text("tiny", f"DRIVER  {DRIVERS[self.save['driver']]['name'].upper()}", GRAY, topleft=(lp.x + lo + 86, lp.y + 40))
        self.ui_button((lp.right - 126, lp.y + 16, 112, 38), "GARAGE", "garage", font="small", ox=lo)

        tip_y = lp.bottom + 16
        if self.lv_cur >= ul:
            self.text("tiny", self.level_locked_msg(self.lv_cur), ORANGE, center=(m, tip_y))
        else:
            self.text("tiny", "← → switch mode      G open garage", GRAY, center=(m, tip_y))
        dn = DIFFS[self.lv_cur]
        locked = self.lv_cur >= ul
        bw = min(380, pw - 40)
        self.ui_button((m - bw // 2, tip_y + 14, bw, 58), "LOCKED" if locked else "START RACE", "start",
                       primary=True, disabled=locked, accent=DIFF_COLORS[dn], font="mid",
                       sub=f"{MODE_NAMES[self.mode]}  •  LEVEL {self.lv_cur + 1}  {DIFF_NAMES[dn]}", ox=self.sl(5))
        self.ui_hints([("↑ ↓", "LEVEL"), ("← →", "MODE"), ("ENTER", "START"), ("G", "GARAGE"), ("ESC", "BACK")])

    def stat_row(self, label, frac, y, color):
        m = WIDTH // 2
        self.text("small", label, WHITE, topleft=(m - 205, y))
        self.bar(m - 100, y + 2, 290, 14, clamp(frac, 0.06, 1.0), color)

    # ---------------------------------------------------------- الجراج (السائق + السيارة)
    def draw_garage_frame(self, tab):
        m = WIDTH // 2
        self.draw_backdrop_cars()
        self.overlay(125)
        self.ui_header(["GARAGE", ("DRIVER", "CAR")[tab]])
        self.ui_tabs(["DRIVER", "CAR"], tab, "tab")
        pw = min(500, WIDTH - 24)
        self.panel(m - pw // 2, 94, pw, HEIGHT - FOOT_H - 98, 205, 18)
        return pw

    def draw_driver_select(self):
        s, m = self.screen, WIDTH // 2
        pw = self.draw_garage_frame(0)
        ch = DRIVERS[self.sel_driver]
        accent = ch.get("accent", ch["helm"])
        phase = self.tick * 0.06
        bob = int(math.sin(phase) * 5)
        cy = 232
        add_glow(s, m, cy, 160, shade(accent, 0.42))
        pygame.draw.circle(s, (92, 104, 140), (m, cy), 124, 2)
        pygame.draw.circle(s, (60, 70, 100), (m, cy), 117, 1)
        for i in range(3):
            a = phase * 0.55 + i * math.tau / 3
            pygame.draw.circle(s, shade(accent, 1.25), (int(m + math.cos(a) * 136), int(cy + math.sin(a) * 136)), 3)
        draw_driver(s, m, cy - 35 + bob, 54, ch, blink=(self.tick % 200) < 6)
        for sign in (-1, 1):
            self.ui_arrow(m + sign * min(205, WIDTH // 2 - 42), cy, sign, "drv_step", sign)
        self.text("big", ch["name"], WHITE, center=(m, 372))
        self.text("small", ch["desc"], GRAY, center=(m, 408))
        n = len(DRIVERS)
        p = min(70, (pw - 24) // n)
        for i, d in enumerate(DRIVERS):
            x = m - n * p // 2 + i * p + p // 2
            selected = i == self.sel_driver
            card = pygame.Rect(x - (p - 10) // 2, 450, p - 10, 96)
            self.hot(card, "drv_pick", i)
            pygame.draw.rect(s, (30, 38, 62) if selected else (17, 22, 38), card, border_radius=12)
            pygame.draw.rect(s, d.get("accent", d["helm"]) if selected else (67, 74, 96),
                             card, 2 if selected else 1, border_radius=12)
            draw_driver(s, x, 488, 17 if selected else 13, d)
            self.text("tiny", d["name"], WHITE if selected else GRAY, center=(x, 528))
        self.text("tiny", f"DRIVER {self.sel_driver + 1} / {n}", YELLOW, center=(m, 572))
        bw = min(340, pw - 40)
        self.ui_button((m - bw // 2, 598, bw, 44), "NEXT:  CHOOSE CAR  ›", "tab", 1, primary=True, font="small")
        self.text("tiny", "Click a portrait   •   ← → to browse", GRAY, center=(m, 664))
        self.ui_hints([("← →", "DRIVER"), ("TAB", "CAR TAB"), ("ENTER", "NEXT"), ("ESC", "SAVE & BACK")])

    def draw_select(self):
        s, m = self.screen, WIDTH // 2
        pw = self.draw_garage_frame(1)
        px = m - pw // 2
        self.text("tiny", f"CAR {self.sel_car + 1} / {len(PLAYER_CARS)}", GRAY, topleft=(px + 18, 104))
        if getattr(self, "_select_preview_id", None) != self.sel_car:
            self._select_preview_id = self.sel_car
            self.lock_t = 0
        car, paint = PLAYER_CARS[self.sel_car], PAINTS[self.sel_paint]
        unlocked = self.is_car_unlocked(self.sel_car)
        phase = self.tick * 0.045
        cy = 232 + int(math.sin(phase) * 3)
        add_glow(s, m, cy, 156 + int(4 * math.sin(phase)), (60, 74, 120) if unlocked else (78, 56, 42))
        pygame.draw.ellipse(s, (22, 27, 42), (m - 54, cy + 72, 108, 18))
        pygame.draw.circle(s, (92, 104, 140), (m, cy), 124, 2)
        pygame.draw.circle(s, (60, 70, 100), (m, cy), 117, 1)
        img = car_surface(car["kind"], paint[1], accent_for(paint[1]), True, 2.4)
        rot = pygame.transform.rotozoom(img, math.sin(phase * 0.7) * 4, 1.0)
        s.blit(rot, rot.get_rect(center=(m, cy)))
        if not unlocked:
            pygame.draw.ellipse(s, (22, 24, 34), (m - 25, cy - 30, 50, 38))
            pygame.draw.arc(s, (245, 210, 130), (m - 12, cy - 45, 24, 31), math.pi, math.tau, 4)
            pygame.draw.rect(s, (245, 210, 130), (m - 17, cy - 18, 34, 28), border_radius=5)
            pygame.draw.circle(s, (42, 42, 50), (m, cy - 6), 3)
            pygame.draw.line(s, (42, 42, 50), (m, cy - 5), (m, cy + 2), 3)
            self.text("tiny", "LOCKED", YELLOW, center=(m, cy + 28))
        for sign in (-1, 1):
            self.ui_arrow(m + sign * min(205, WIDTH // 2 - 42), cy, sign, "car_step", sign)
        self.text("big", car["name"], WHITE, center=(m, 376))
        self.text("small", f"{car['kind'].replace('_', ' ').upper()}  -  {car['desc']}", GRAY, center=(m, 408))
        self.stat_row("Speed", (car["speed"] - 1.10) / 0.65, 432, ORANGE)
        self.stat_row("Handling", (car["handling"] - 0.8) / 0.6, 456, (70, 140, 255))
        self.stat_row("Economy", (1.5 - car["fuel"]) / 1.0, 480, GREEN)
        self.stat_row("Armor", car["lives"] / 4, 504, (235, 70, 80))
        price = car.get("price", 0)
        if self.lock_t > 0:
            self.lock_t -= 1
            self.text("tiny", self.lock_msg, ORANGE, center=(m, 536))
        elif unlocked:
            self.text("tiny", f"OWNED   |   COINS {self.save['coins']}", GREEN, center=(m, 536))
        else:
            self.text("tiny", f"LOCKED   |   PRICE {price}   |   COINS {self.save['coins']}", YELLOW, center=(m, 536))
        self.text("tiny", f"PAINT: {paint[0]}", WHITE, center=(m, 556))
        n = len(PAINTS)
        pp = min(34, (pw - 24) // n)
        for i, (_, pcol) in enumerate(PAINTS):
            x = m - n * pp // 2 + i * pp + pp // 2
            self.hot((x - pp // 2, 562, pp, 34), "paint_pick", i)
            pygame.draw.circle(s, shade(pcol, 0.55), (x, 579), 14)
            pygame.draw.circle(s, pcol, (x, 578), 12)
            pygame.draw.circle(s, shade(pcol, 1.3), (x - 3, 574), 4)
            if i == self.sel_paint:
                pygame.draw.circle(s, WHITE, (x, 579), 17, 3)
        ncar = len(PLAYER_CARS)
        pt = min(50, (pw - 16) // ncar)
        for i, item in enumerate(PLAYER_CARS):
            x = m - ncar * pt // 2 + i * pt + pt // 2
            owned = self.is_car_unlocked(i)
            tile = pygame.Rect(x - (pt - 6) // 2, 600, pt - 6, 34)
            self.hot(tile, "car_pick", i)
            pygame.draw.rect(s, (36, 48, 72) if i == self.sel_car else (18, 24, 40), tile, border_radius=8)
            pygame.draw.rect(s, YELLOW if i == self.sel_car else (74, 84, 108), tile,
                             2 if i == self.sel_car else 1, border_radius=8)
            tint_color = paint[1] if owned else (78, 82, 94)
            mini = car_surface(item["kind"], tint_color, accent_for(tint_color), owned, 0.34)
            s.blit(mini, mini.get_rect(center=(x, 617)))
            if not owned:
                self.text("tiny", "L", YELLOW, center=(tile.right - 7, tile.y + 8))
        bw = min(340, pw - 40)
        if unlocked:
            self.ui_button((m - bw // 2, 644, bw, 36), "EQUIP  &  BACK", "garage_confirm", primary=True, font="small")
        else:
            afford = self.save["coins"] >= price
            self.ui_button((m - bw // 2, 644, bw, 36), f"BUY  -  {price} COINS", "buy", primary=True,
                           disabled=not afford, font="small")
        self.ui_hints([("← →", "CAR"), ("↑ ↓", "PAINT"), ("B", "BUY"), ("ENTER", "EQUIP"), ("ESC", "BACK")])

    # ---------------------------------------------------------- الإعدادات
    def draw_settings(self):
        s, m = self.screen, WIDTH // 2
        self.draw_backdrop_cars()
        self.overlay(140)
        self.ui_header(["SETTINGS", ("GRAPHICS", "CONTROLS", "AUDIO")[self.set_tab]])
        self.ui_tabs(["GRAPHICS", "CONTROLS", "AUDIO"], self.set_tab, "set_tab")
        pw = min(500, WIDTH - 24)
        px = m - pw // 2
        rx, rw, y0, rh = px + 20, pw - 40, 108, 46
        nrows = self.set_rows_n()
        ph = (y0 + nrows * rh + 40) - 94
        self.panel(px, 94, pw, ph, 215, 18)
        sel = self.set_row
        pulse = 170 + int(35 * (0.5 + 0.5 * math.sin(self.tick * 0.12)))
        active_edge = (80, 185, min(255, pulse))
        if self.set_tab == 0:
            rows = self.gfx_rows()
            for i, (label, val) in enumerate(rows):
                y, on = y0 + i * rh, i == sel
                self.hot((rx, y, rw, 40), "gfx", (i, 1), ("set_row", i))
                self.hot((rx + rw // 2, y, rw // 4, 40), "gfx", (i, -1), ("set_row", i))
                self.panel(rx, y, rw, 40, 185 if on else 120, 10)
                if on:
                    pygame.draw.rect(s, active_edge, (rx, y, rw, 40), 2, border_radius=10)
                    pygame.draw.rect(s, active_edge, (rx, y + 4, 4, 32), border_radius=2)
                self.text("font", label, WHITE if on else GRAY, topleft=(rx + 18, y + 9))
                self.text("font", f"<   {val}   >" if on else val,
                          GREEN if on and val in ("ON", "FULLSCREEN", "HIGH (full)", "English", "العربية") else YELLOW if on else WHITE,
                          topright=(rx + rw - 16, y + 9))
            self.text("tiny", GFX_HELP[sel], GRAY, center=(m, y0 + len(rows) * rh + 14))
        elif self.set_tab == 2:
            rows = self.aud_rows()
            for i, (label, val, bus) in enumerate(rows):
                y, on = y0 + i * rh, i == sel
                self.hot((rx, y, rw, 40), "set_row" if bus else "aud", i if bus else (i, 1), ("set_row", i))
                self.panel(rx, y, rw, 40, 185 if on else 120, 10)
                if on:
                    pygame.draw.rect(s, active_edge, (rx, y, rw, 40), 2, border_radius=10)
                    pygame.draw.rect(s, active_edge, (rx, y + 4, 4, 32), border_radius=2)
                self.text("font", label, WHITE if on else GRAY, topleft=(rx + 18, y + 9))
                if bus is None:
                    col = GREEN if val == "ON" else RED if val == "OFF" else YELLOW
                    self.text("font", f"<   {val}   >" if (on and i == 0) else val, col if on else WHITE, topright=(rx + rw - 16, y + 9))
                    continue
                bw, bx = 150, rx + rw - 254
                self.hot((bx - 34, y, 30, 40), "aud", (i, -1), ("set_row", i))
                self.hot((bx + bw + 4, y, 30, 40), "aud", (i, 1), ("set_row", i))
                self.hot((bx - 4, y, bw + 8, 40), "aud_set", (i, bx, bw), ("set_row", i))
                pct = self.sfx.vol[bus]
                pygame.draw.rect(s, (30, 36, 58), (bx, y + 15, bw, 10), border_radius=5)
                if pct > 0:
                    pygame.draw.rect(s, YELLOW if on else (120, 130, 160), (bx, y + 15, max(8, bw * pct // 100), 10), border_radius=5)
                if on:
                    pygame.draw.circle(s, WHITE, (bx + bw * pct // 100, y + 20), 7)
                    self.text("font", "<", YELLOW, center=(bx - 18, y + 20))
                    self.text("font", ">", YELLOW, center=(bx + bw + 18, y + 20))
                self.text("font", val, YELLOW if on else WHITE, topright=(rx + rw - 16, y + 9))
            self.text("tiny", AUD_HELP[sel], GRAY, center=(m, y0 + len(rows) * rh + 14))
            if not self.sfx.ok:
                self.text("tiny", "Audio is off: " + self.sfx.status[:48], ORANGE, center=(m, y0 + len(rows) * rh + 34))
        else:
            keys = self.save["keys"]
            for i, (act, label) in enumerate(ACTIONS):
                y, on = y0 + i * rh, i == sel
                self.hot((rx, y, rw, 40), "set_row", i, ("set_row", i))
                self.panel(rx, y, rw, 40, 185 if on else 120, 10)
                if on:
                    pygame.draw.rect(s, active_edge, (rx, y, rw, 40), 2, border_radius=10)
                    pygame.draw.rect(s, active_edge, (rx, y + 4, 4, 32), border_radius=2)
                self.text("font", label, WHITE if on else GRAY, topleft=(rx + 18, y + 9))
                for slot in (0, 1):
                    bx = rx + rw - 280 + slot * 140
                    chosen = on and self.set_slot == slot
                    listening = chosen and self.set_listen
                    self.hot((bx, y + 6, 130, 28), "bind", (i, slot), ("set_row", i))
                    pygame.draw.rect(s, (30, 36, 58), (bx, y + 6, 130, 28), border_radius=8)
                    pygame.draw.rect(s, YELLOW if chosen else (90, 100, 130), (bx, y + 6, 130, 28), 2, border_radius=8)
                    txt = ("PRESS A KEY" if (self.tick // 20) % 2 == 0 else "...") if listening else key_label(keys[act][slot])
                    self.text("tiny", txt, ORANGE if listening else WHITE, center=(bx + 65, y + 20))
            y, on = y0 + len(ACTIONS) * rh, sel == len(ACTIONS)
            self.hot((rx, y, rw, 40), "set_reset", None, ("set_row", len(ACTIONS)))
            self.panel(rx, y, rw, 40, 185 if on else 120, 10)
            if on:
                pygame.draw.rect(s, YELLOW, (rx, y + 4, 4, 32), border_radius=2)
            self.text("font", "RESET TO DEFAULTS", YELLOW if on else GRAY, center=(m, y + 20))
            self.text("tiny", "1st column = main key, 2nd = alternative", GRAY, center=(m, y + 58))
        if self.set_msg:
            self.text("small", self.set_msg, ORANGE, center=(m, 94 + ph + 26))
        if self.set_tab == 0:
            self.ui_hints([("↑ ↓", "SELECT"), ("← →", "CHANGE"), ("TAB", "CONTROLS"), ("ESC", "BACK")])
        elif self.set_tab == 2:
            self.ui_hints([("↑ ↓", "SELECT"), ("← →", "VOLUME"), ("M", "MUTE"), ("TAB", "GRAPHICS"), ("ESC", "BACK")])
        else:
            self.ui_hints([("ENTER", "REBIND"), ("DEL", "CLEAR ALT"), ("TAB", "AUDIO"), ("ESC", "BACK")])

    # ---------------------------------------------------------- الإيقاف المؤقت
    def draw_pause(self):
        m = WIDTH // 2
        self.overlay(150)
        pw, bw, y0 = 360, 296, 140
        labels = ["RESUME", "SETTINGS", "RESTART", "QUIT TO MENU"]
        self.panel(m - pw // 2, y0, pw, 112 + len(labels) * 54 + 16, 225, 18)
        if self.cine_on():
            self.text_sp("big", "PAUSED", WHITE, center=(m, y0 + 46), track=14, maxw=pw - 30)
        else:
            self.text("big", "PAUSED", WHITE, center=(m, y0 + 46))
        self.text("tiny", self.level_label(), DIFF_COLORS[self.diff()], center=(m, y0 + 88))
        for i, lb in enumerate(labels):
            self.ui_button((m - bw // 2, y0 + 112 + i * 54, bw, 44), lb, "pause_item", i, ("focus", i),
                           self.focus == i, primary=(i == 0), accent=RED if i == 3 else None, font="small")
        # --- تفاصيل الجولة الحالية
        cy0 = y0 + 112 + len(labels) * 54 + 30
        ch = HEIGHT - FOOT_H - 10 - cy0
        if ch > 120:
            self.panel(m - pw // 2, cy0, pw, ch, 200, 16)
            x0, y = m - pw // 2 + 18, cy0 + 12
            self.text("tiny", "RUN DETAILS", GRAY, topleft=(x0, y))
            self.text("tiny", self.mode_status(), WHITE, center=(m, y + 30))
            self.text("tiny", f"SCORE {self.score}   •   {int(self.distance)} m   •   LEVEL {self.level}   •   LIVES {self.lives}",
                      YELLOW, center=(m, y + 48))
            self.text("tiny", f"NEAR MISSES {self.near_misses}   •   BEST COMBO x{self.max_combo}   •   COINS {self.coins}",
                      GRAY, center=(m, y + 66))
            avg = int(self.avg_sum / self.avg_n) if self.avg_n else 0
            self.text("tiny", f"AVG {avg} km/h   •   TOP {int(self.top_kmh)} km/h   •   TIME {fmt_time(self.avg_n // FPS)}",
                      (150, 200, 255), center=(m, y + 84))
            for i, mi in enumerate(self.missions):
                my = y + 106 + i * 20
                prog = self.mission_progress(mi)
                self.text("tiny", mi["text"].format(mi["target"]), WHITE, topleft=(x0, my))
                self.text("tiny", f"{prog}/{mi['target']}", YELLOW, topright=(m + pw // 2 - 18, my))
                self.bar(x0, my + 16, pw - 36, 3, prog / mi["target"], GREEN)
        self.ui_hints([("↑ ↓", "MOVE"), ("ENTER", "SELECT"), ("ESC", "RESUME"), ("O", "SETTINGS")])

    # ---------------------------------------------------------- نهاية الجولة
    def draw_gameover(self):
        m = WIDTH // 2
        self.overlay(150)
        pw = min(440, WIDTH - 24)
        self.panel(m - pw // 2, 36, pw, 624, 225, 18)
        self.text("tiny", self.level_label(), DIFF_COLORS[self.diff()], center=(m, 56))
        tkey = "big" if self.render("big", self.over_title, WHITE).get_width() <= pw - 30 else "mid"
        if self.cine_on():
            self.text_sp(tkey, self.over_title, self.over_color, center=(m, 94), track=10, maxw=pw - 30)
        else:
            self.text(tkey, self.over_title, self.over_color, center=(m, 94))
        if self.over_sub:
            self.text("tiny", self.over_sub, WHITE, center=(m, 132))
        self.text("mid", f"Score: {self.score}", WHITE, center=(m, 166))
        if self.new_record:
            self.text("mid", "NEW RECORD!", ORANGE, center=(m, 212))
        else:
            self.text("font", f"Best: {self.save[self.best_key()]}", GRAY, center=(m, 212))
        self.text("font", f"Distance: {int(self.distance)} m    Level: {self.level}", WHITE, center=(m, 262))
        if self.mode == "police":
            self.text("font", f"Near misses: {self.near_misses}    Cops wrecked: {self.cops_wrecked}", WHITE, center=(m, 294))
        elif self.mode == "trial":
            t = self.trial_t / FPS
            bt = self.save.get(self.time_key(), 0.0)
            if self.trial_pb:
                tail = f"Time: {fmt_time(t)}    NEW BEST TIME!"
            elif bt > 0:
                tail = f"Time: {fmt_time(t)}    Best: {fmt_time(bt)}"
            else:
                tail = f"Time: {fmt_time(t)}"
            self.text("font", tail, ORANGE if self.trial_pb else WHITE, center=(m, 294))
        elif self.mode == "race":
            t = self.race_t // 60
            tail = f"Position: {self.place}/{len(self.racers) + 1}    Time: {t // 60}:{t % 60:02d}" if self.place else \
                f"Progress: {int(self.distance * 100 / RACE_LEN)}%"
            self.text("font", tail, WHITE, center=(m, 294))
        else:
            self.text("font", f"Near misses: {self.near_misses}", WHITE, center=(m, 294))
        self.text("tiny", f"Missions: {self.missions_done}   Best chain: x{self.save.get('best_chain', 0)}",
                  (120, 255, 170), center=(m, 312))
        self.text("font", f"Coins earned: +{self.earned}  (total {self.save['coins']})", YELLOW, center=(m, 330))
        if self.unlocked_now:
            self.text("font", f"LEVEL {self.unlocked_now} UNLOCKED!", GREEN, center=(m, 360))
        avg = int(self.avg_sum / self.avg_n) if self.avg_n else 0
        secs = int(self.avg_n / FPS)
        self.text("tiny", f"Top speed: {int(self.top_kmh)} km/h   Avg speed: {avg} km/h   Drive time: {fmt_time(secs)}",
                  GRAY, center=(m, 394), shadow=False)
        items = self.over_items()
        bw = min(320, pw - 40)
        recommend = 1 if len(items) == 4 else 0
        for i, (lb, act) in enumerate(items):
            self.ui_button((m - bw // 2, 416 + i * 58, bw, 48), lb, "over_item", i, ("focus", i),
                           self.focus == i, primary=(i == recommend),
                           accent=GREEN if act == "next" else None, font="small")
        keys_hint = [("↑ ↓", "MOVE"), ("ENTER", "SELECT"), ("R", "RESTART")]
        if len(items) == 4:
            keys_hint.append(("N", "NEXT"))
        keys_hint.append(("Q", "MENU"))
        self.ui_hints(keys_hint)

    def draw(self):
        self._draw_scene()
        self.draw_cinema()
        if self.touch_on and self.state == "play":
            self.draw_touch()

    def draw_cinema(self):
        """طبقة السينما النهائية: blit واحد (تدرّج + فينييت + حبيبات جاهزين) + لمبة ضوء في القوائم + أشرطة letterbox."""
        st = self.state
        if not self.cine_on():
            self.cine_bars = 0.0
            return
        if self.cine_ov is None:
            self.cine_ov = build_cine_overlays()
        s, t = self.screen, self.tick
        menu = st in ("welcome", "menu", "modes", "levels", "driver", "select", "settings")
        frames = self.cine_ov["ui" if menu else "play"]
        s.blit(frames[(t // CINE_GRAIN_HOLD) % len(frames)], (0, 0))
        if menu or st in ("pause", "gameover"):          # تسريب ضوء دافي بيتحرك ببطء
            add_glow(s, 70 + 50 * math.sin(t * 0.008), 40 + 24 * math.sin(t * 0.011), 200, (50, 24, 7))
        target = 38 if st == "welcome" else 0
        self.cine_bars += (target - self.cine_bars) * 0.12
        bh = int(round(self.cine_bars))
        if bh > 1:
            lc = (120, 98, 30) if st == "welcome" else (62, 66, 82)
            for y0, ly in ((0, bh), (HEIGHT - bh, HEIGHT - bh)):
                pygame.draw.rect(s, (0, 0, 0), (0, y0, WIDTH, bh))
                pygame.draw.line(s, lc, (0, ly), (WIDTH, ly), 1)

    def draw_title_card(self):
        """كارت عنوان سينمائي: شريط غامق بيتلاشى + خطوط رفيعة بتتمدد + نص واسع المسافات."""
        s, m = self.screen, WIDTH // 2
        if self.banner > getattr(self, "_b_prev", 0):
            self._b_max = self.banner
        self._b_prev = self.banner
        age = getattr(self, "_b_max", self.banner) - self.banner
        a_in = clamp(age / 14.0, 0.0, 1.0)
        a = min(a_in, clamp(self.banner / 18.0, 0.0, 1.0))
        a = a * a * (3.0 - 2.0 * a)                       # smoothstep: دخول وخروج أنعم
        if a <= 0:
            return
        self.cine_band.set_alpha(int(255 * a))
        s.blit(self.cine_band, (0, 212))
        half = int(WIDTH * 0.34 * ease_out_cubic(a_in))
        for yy in (230, 334):
            pygame.draw.line(s, (214, 218, 228), (m - half, yy), (m + half, yy), 1)
        self.text_sp("big", self.banner_text, YELLOW, center=(m, 266), track=14, maxw=WIDTH - 80, alpha=a)
        if self.banner_sub:
            self.text_sp("small", self.banner_sub.upper(), (206, 212, 226), center=(m, 312), track=8, shadow=False,
                         maxw=WIDTH - 80, alpha=a)

    def _draw_scene(self):
        st = self.state
        self.hots = []
        self.mouse = pygame.mouse.get_pos()
        if st == "play":
            scroll = self.speed * WORLD_K
        elif st in ("welcome", "menu", "modes", "levels", "driver", "select", "settings"):
            scroll = 5.0
        else:
            scroll = 0.0
        self.draw_road(scroll)
        if st == "welcome":
            self.draw_weather(scroll)
            self.draw_welcome()
            self.draw_ui_transition()
            return
        if st == "menu":
            self.draw_weather(scroll)
            self.draw_menu()
            self.draw_ui_transition()
            return
        if st == "modes":
            self.draw_weather(scroll)
            self.draw_modes()
            self.draw_ui_transition()
            return
        if st == "levels":
            self.draw_weather(scroll)
            self.draw_levels()
            self.draw_ui_transition()
            return
        if st == "settings":
            self.draw_weather(scroll)
            self.draw_settings()
            self.draw_ui_transition()
            return
        if st == "driver":
            self.draw_driver_select()
            self.draw_ui_transition()
            return
        if st == "select":
            self.draw_select()
            self.draw_ui_transition()
            return
        self.draw_world()
        if not LOW_FX:
            self.screen.blit(self.haze, (0, 0))
        th_now = self.theme()
        if th_now != 3 and not LOW_FX:                          # تدرّج لوني: دفا الصبح / برودة التلج
            grade = (205, 225, 255, 14) if th_now == 2 else \
                (255, 214, 150, 13) if self.time_mode == "morning" else (255, 120, 60, 16) if self.time_mode == "sunset" else (110, 90, 160, 10)
            self.flash_surf.fill(grade)
            self.screen.blit(self.flash_surf, (0, 0))
        self.draw_weather(scroll)
        self.draw_night()
        if not LOW_FX:
            self.draw_fx()
        if not LOW_FX:
            self.draw_flare()
        if self.mode == "police":
            self.draw_siren()
            self.draw_heli()
        elif self.mode == "ghost":
            self.draw_ghost_aura()
            self.draw_ghost_horror()
        if not self.cine_on():                                  # فينييت السينما جاهز في طبقة واحدة، فمفيش داعي للتاني
            self.screen.blit(self.vignette, (0, 0))
        sk = clamp((self.speed - 7.0) / 9.0 + (0.25 if self.boosting else 0.0), 0.0, 1.0)
        if sk > 0.02 and st == "play" and not LOW_FX:            # تضييق الرؤية مع السرعة العالية
            self.vig_speed.set_alpha(int(190 * sk))
            self.screen.blit(self.vig_speed, (0, 0))
        if self.flash > 0:
            self.flash_surf.fill((255, 40, 40, int(120 * self.flash / 18)))
            self.screen.blit(self.flash_surf, (0, 0))
        self.draw_hud()
        if st == "pause":
            self.draw_pause()
        elif st == "gameover":
            self.draw_gameover()

    # ---------------------------------------------------------- الحلقة الرئيسية
    def run(self):
        ui_states = ("welcome", "menu", "modes", "levels", "driver", "select", "settings")
        while True:
            self.tick += 1
            self.handle_events()
            if self.state != self.ui_last_state:
                old = self.ui_last_state
                if self.state in ui_states:
                    self.ui_transition = 12
                else:
                    self.ui_transition = 0
                # اتجاه الانزلاق: للأمام من اليمين / للرجوع من الشمال (وتبديل تابات الجراج من غير حركة)
                self.ui_dir = 1 if UI_RANK.get(self.state, 0) >= UI_RANK.get(old, 0) else -1
                self.ui_age = 0
                if {old, self.state} == {"driver", "select"}:
                    self.ui_age, self.ui_transition = 99, 0
                self.ui_last_state = self.state
                pygame.mouse.set_visible(self.state != "play")
            elif self.ui_transition > 0:
                self.ui_transition -= 1
            self.ui_age += 1
            if self.state == "welcome":
                self.welcome_t += 1  # الرسالة تفضل ظاهرة لحد ما تضغط Enter
            if self.state == "play":
                if self.slowmo > 0:                       # سلو-موشن: التحديث كل فريم تاني
                    self.slowmo -= 1
                    if self.tick % 2 == 0:
                        self.update()
                else:
                    self.update()
            self.sfx.update(self)
            self.draw()
            if self.shake and self.state in ("play", "gameover"):
                if not LOW_FX and self.save["shake"]:
                    frame = self.screen.copy()
                    self.screen.fill(BLACK)
                    self.screen.blit(frame, (random.randint(-5, 5), random.randint(-5, 5)))
                if self.state == "gameover":
                    self.shake -= 1
            if self.flash > 0:
                self.flash -= 1
            if self.save["show_fps"]:
                self.text("tiny", f"FPS {int(self.clock.get_fps())}", GREEN, center=(WIDTH // 2, HEIGHT - 12))
            if self.toast_t > 0:
                self.toast_t -= 1
                self.panel(WIDTH // 2 - 95, HEIGHT - 58, 190, 28, 170, 10)
                self.text("small", self.toast, WHITE, center=(WIDTH // 2, HEIGHT - 44))
            pygame.display.flip()
            self.clock.tick(FPS)


if __name__ == "__main__":
    Game().run()

