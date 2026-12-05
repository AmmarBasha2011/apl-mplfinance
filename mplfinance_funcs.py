"""مولّد تلقائياً — مكتبة mplfinance لـ APL.

مكتبة mplfinance للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mplfinance، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPLFINANCE_FUNCS = {
    "مبلفينانك_بلوتينج_بلوت": "mplfinance.plotting.plot",
    "مبلفينانك_بلوتينج_ماك_ادبلوت": "mplfinance.plotting.make_addplot",
    "مبلفينانك_بلوتينج_ويث_رك_كونتيكست": "mplfinance.plotting.with_rc_context",
    "مبلفينانك_وريجينال_فلافور_بلوت_يوم_سوماري_2_وتشل": "mplfinance.original_flavor.plot_day_summary2_ochl",
    "مبلفينانك_وريجينال_فلافور_بلوت_يوم_سوماري_2_وهلك": "mplfinance.original_flavor.plot_day_summary2_ohlc",
    "مبلفينانك_وريجينال_فلافور_بلوت_يوم_سوماري_وكله": "mplfinance.original_flavor.plot_day_summary_oclh",
    "مبلفينانك_وريجينال_فلافور_بلوت_يوم_سوماري_وهلك": "mplfinance.original_flavor.plot_day_summary_ohlc",
    "مبلفينانك_وريجينال_فلافور_فهرس_بار": "mplfinance.original_flavor.index_bar",
    "مبلفينانك_وريجينال_فلافور_فولوم_وفيرلي": "mplfinance.original_flavor.volume_overlay",
    "مبلفينانك_وريجينال_فلافور_فولوم_وفيرلي_2": "mplfinance.original_flavor.volume_overlay2",
    "مبلفينانك_وريجينال_فلافور_فولوم_وفيرلي_3": "mplfinance.original_flavor.volume_overlay3",
    "مبلفينانك_وريجينال_فلافور_كاندليستيك_2_وتشل": "mplfinance.original_flavor.candlestick2_ochl",
    "مبلفينانك_وريجينال_فلافور_كاندليستيك_2_وهلك": "mplfinance.original_flavor.candlestick2_ohlc",
    "مبلفينانك_وريجينال_فلافور_كاندليستيك_وتشل": "mplfinance.original_flavor.candlestick_ochl",
    "مبلفينانك_وريجينال_فلافور_كاندليستيك_وهلك": "mplfinance.original_flavor.candlestick_ohlc",
}

MPLFINANCE_CONSTS = {
    "مبلفينانك_وريجينال_فلافور_تيكريغت": "mplfinance.original_flavor.TICKRIGHT",
    "مبلفينانك_وريجينال_فلافور_تيكليفت": "mplfinance.original_flavor.TICKLEFT",
}

IMPORT_MODULES = ['mplfinance', 'mplfinance.original_flavor', 'mplfinance.plotting']
IMPORT_CHECK = r"(?<![\w.])(?:mplfinance)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPLFINANCE_HELP = [
    "# mplfinance - مكتبة mplfinance للغة APL",
]

_MPLFINANCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mplfinance_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPLFINANCE_CONSTS:
        return MPLFINANCE_CONSTS[word]
    if word in MPLFINANCE_FUNCS:
        return MPLFINANCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPLFINANCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPLFINANCE_TOKEN.sub(_mplfinance_replace, text)
