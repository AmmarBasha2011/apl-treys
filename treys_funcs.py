"""مولّد تلقائياً — مكتبة treys لـ APL.

مكتبة treys للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية treys، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREYS_FUNCS = {
    "تريس_ديك_ديك": "treys.deck.Deck",
    "تريس_ديك_ديك_جلب_فول_ديك": "treys.deck.Deck.GetFullDeck",
    "تريس_ديك_ديك_دراو": "treys.deck.Deck.draw",
    "تريس_ديك_ديك_شوفل": "treys.deck.Deck.shuffle",
    "تريس_كارد_كارد": "treys.card.Card",
    "تريس_كارد_كارد_بريم_ضرب_فروم_رانكبيتس": "treys.card.Card.prime_product_from_rankbits",
    "تريس_كارد_كارد_بريم_ضرب_فروم_هاند": "treys.card.Card.prime_product_from_hand",
    "تريس_كارد_كارد_برينت_بريتي_كارد": "treys.card.Card.print_pretty_card",
    "تريس_كارد_كارد_برينت_بريتي_كاردس": "treys.card.Card.print_pretty_cards",
    "تريس_كارد_كارد_جديد": "treys.card.Card.new",
    "تريس_كارد_كارد_جلب_بريم": "treys.card.Card.get_prime",
    "تريس_كارد_كارد_جلب_بيترانك_صحيح": "treys.card.Card.get_bitrank_int",
    "تريس_كارد_كارد_جلب_رانك_صحيح": "treys.card.Card.get_rank_int",
    "تريس_كارد_كارد_جلب_سويت_صحيح": "treys.card.Card.get_suit_int",
    "تريس_كارد_كارد_صحيح_إلى_بريتي_نص": "treys.card.Card.int_to_pretty_str",
    "تريس_كارد_كارد_صحيح_إلى_بيناري": "treys.card.Card.int_to_binary",
    "تريس_كارد_كارد_صحيح_إلى_نص": "treys.card.Card.int_to_str",
    "تريس_كارد_كارد_هاند_إلى_بيناري": "treys.card.Card.hand_to_binary",
    "تريس_كارد_كارد_ينتس_إلى_بريتي_نص": "treys.card.Card.ints_to_pretty_str",
    "تريس_لوكوب_لوكوب_تابل": "treys.lookup.LookupTable",
    "تريس_لوكوب_لوكوب_تابل_اكتب_تابل_إلى_ديسك": "treys.lookup.LookupTable.write_table_to_disk",
    "تريس_لوكوب_لوكوب_تابل_جلب_ليكسوجرافيكالي_التالي_بيت_تسلسل": "treys.lookup.LookupTable.get_lexographically_next_bit_sequence",
    "تريس_لوكوب_لوكوب_تابل_ستريغت_اند_هيغكاردس": "treys.lookup.LookupTable.straight_and_highcards",
    "تريس_لوكوب_لوكوب_تابل_فلوشيس": "treys.lookup.LookupTable.flushes",
    "تريس_لوكوب_لوكوب_تابل_مولتيبليس": "treys.lookup.LookupTable.multiples",
    "تريس_يفالواتور_PLO_يفالواتور": "treys.evaluator.PLOEvaluator",
    "تريس_يفالواتور_PLO_يفالواتور_يفالوات": "treys.evaluator.PLOEvaluator.evaluate",
    "تريس_يفالواتور_يفالواتور": "treys.evaluator.Evaluator",
    "تريس_يفالواتور_يفالواتور_جلب_رانك_كلاس": "treys.evaluator.Evaluator.get_rank_class",
    "تريس_يفالواتور_يفالواتور_جلب_فيف_كارد_رانك_بيرسينتاج": "treys.evaluator.Evaluator.get_five_card_rank_percentage",
    "تريس_يفالواتور_يفالواتور_كلاس_إلى_نص": "treys.evaluator.Evaluator.class_to_string",
    "تريس_يفالواتور_يفالواتور_هاند_سوماري": "treys.evaluator.Evaluator.hand_summary",
    "تريس_يفالواتور_يفالواتور_يفالوات": "treys.evaluator.Evaluator.evaluate",
}

TREYS_CONSTS = {
    "تريس_كارد_كارد_INT_SUIT_TO_CHAR_SUIT": "treys.card.Card.INT_SUIT_TO_CHAR_SUIT",
    "تريس_كارد_كارد_STR_RANKS": "treys.card.Card.STR_RANKS",
    "تريس_لوكوب_لوكوب_تابل_MAX_FLUSH": "treys.lookup.LookupTable.MAX_FLUSH",
    "تريس_لوكوب_لوكوب_تابل_MAX_FOUR_OF_A_KIND": "treys.lookup.LookupTable.MAX_FOUR_OF_A_KIND",
    "تريس_لوكوب_لوكوب_تابل_MAX_FULL_HOUSE": "treys.lookup.LookupTable.MAX_FULL_HOUSE",
    "تريس_لوكوب_لوكوب_تابل_MAX_HIGH_CARD": "treys.lookup.LookupTable.MAX_HIGH_CARD",
    "تريس_لوكوب_لوكوب_تابل_MAX_PAIR": "treys.lookup.LookupTable.MAX_PAIR",
    "تريس_لوكوب_لوكوب_تابل_MAX_ROYAL_FLUSH": "treys.lookup.LookupTable.MAX_ROYAL_FLUSH",
    "تريس_لوكوب_لوكوب_تابل_MAX_THREE_OF_A_KIND": "treys.lookup.LookupTable.MAX_THREE_OF_A_KIND",
    "تريس_لوكوب_لوكوب_تابل_MAX_TWO_PAIR": "treys.lookup.LookupTable.MAX_TWO_PAIR",
    "تريس_لوكوب_لوكوب_تابل_MAX_ستريغت": "treys.lookup.LookupTable.MAX_STRAIGHT",
    "تريس_لوكوب_لوكوب_تابل_MAX_ستريغت_FLUSH": "treys.lookup.LookupTable.MAX_STRAIGHT_FLUSH",
    "تريس_يفالواتور_PLO_يفالواتور_HAND_طول": "treys.evaluator.PLOEvaluator.HAND_LENGTH",
    "تريس_يفالواتور_يفالواتور_BOARD_طول": "treys.evaluator.Evaluator.BOARD_LENGTH",
    "تريس_يفالواتور_يفالواتور_HAND_طول": "treys.evaluator.Evaluator.HAND_LENGTH",
}

IMPORT_MODULES = ['treys', 'treys.card', 'treys.deck', 'treys.evaluator', 'treys.lookup']
IMPORT_CHECK = r"(?<![\w.])(?:treys)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREYS_HELP = [
    "# treys - مكتبة treys للغة APL",
]

_TREYS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _treys_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREYS_CONSTS:
        return TREYS_CONSTS[word]
    if word in TREYS_FUNCS:
        return TREYS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREYS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREYS_TOKEN.sub(_treys_replace, text)
