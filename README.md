Last updated: 2026-12-06

# مكتبة treys للغة APL

مكتبة treys للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `treys`.

## التثبيت

```
عمار مكتبة تحميل treys
```

أو من داخل مشروعك:

```apl
استورد treys
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `treys`، فلازم تكون متسطبة:

```
pip install treys
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 33، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تريس_ديك_ديك` | `treys.deck.Deck` | دالة |
| `تريس_ديك_ديك_جلب_فول_ديك` | `treys.deck.Deck.GetFullDeck` | دالة |
| `تريس_ديك_ديك_دراو` | `treys.deck.Deck.draw` | دالة |
| `تريس_ديك_ديك_شوفل` | `treys.deck.Deck.shuffle` | دالة |
| `تريس_كارد_كارد` | `treys.card.Card` | دالة |
| `تريس_كارد_كارد_بريم_ضرب_فروم_رانكبيتس` | `treys.card.Card.prime_product_from_rankbits` | دالة |
| `تريس_كارد_كارد_بريم_ضرب_فروم_هاند` | `treys.card.Card.prime_product_from_hand` | دالة |
| `تريس_كارد_كارد_برينت_بريتي_كارد` | `treys.card.Card.print_pretty_card` | دالة |
| `تريس_كارد_كارد_برينت_بريتي_كاردس` | `treys.card.Card.print_pretty_cards` | دالة |
| `تريس_كارد_كارد_جديد` | `treys.card.Card.new` | دالة |
| `تريس_كارد_كارد_جلب_بريم` | `treys.card.Card.get_prime` | دالة |
| `تريس_كارد_كارد_جلب_بيترانك_صحيح` | `treys.card.Card.get_bitrank_int` | دالة |
| `تريس_كارد_كارد_جلب_رانك_صحيح` | `treys.card.Card.get_rank_int` | دالة |
| `تريس_كارد_كارد_جلب_سويت_صحيح` | `treys.card.Card.get_suit_int` | دالة |
| `تريس_كارد_كارد_صحيح_إلى_بريتي_نص` | `treys.card.Card.int_to_pretty_str` | دالة |
| `تريس_كارد_كارد_صحيح_إلى_بيناري` | `treys.card.Card.int_to_binary` | دالة |
| `تريس_كارد_كارد_صحيح_إلى_نص` | `treys.card.Card.int_to_str` | دالة |
| `تريس_كارد_كارد_هاند_إلى_بيناري` | `treys.card.Card.hand_to_binary` | دالة |
| `تريس_كارد_كارد_ينتس_إلى_بريتي_نص` | `treys.card.Card.ints_to_pretty_str` | دالة |
| `تريس_لوكوب_لوكوب_تابل` | `treys.lookup.LookupTable` | دالة |
| `تريس_لوكوب_لوكوب_تابل_اكتب_تابل_إلى_ديسك` | `treys.lookup.LookupTable.write_table_to_disk` | دالة |
| `تريس_لوكوب_لوكوب_تابل_جلب_ليكسوجرافيكالي_التالي_بيت_تسلسل` | `treys.lookup.LookupTable.get_lexographically_next_bit_sequence` | دالة |
| `تريس_لوكوب_لوكوب_تابل_ستريغت_اند_هيغكاردس` | `treys.lookup.LookupTable.straight_and_highcards` | دالة |
| `تريس_لوكوب_لوكوب_تابل_فلوشيس` | `treys.lookup.LookupTable.flushes` | دالة |
| `تريس_لوكوب_لوكوب_تابل_مولتيبليس` | `treys.lookup.LookupTable.multiples` | دالة |
| `تريس_يفالواتور_PLO_يفالواتور` | `treys.evaluator.PLOEvaluator` | دالة |
| `تريس_يفالواتور_PLO_يفالواتور_يفالوات` | `treys.evaluator.PLOEvaluator.evaluate` | دالة |
| `تريس_يفالواتور_يفالواتور` | `treys.evaluator.Evaluator` | دالة |
| `تريس_يفالواتور_يفالواتور_جلب_رانك_كلاس` | `treys.evaluator.Evaluator.get_rank_class` | دالة |
| `تريس_يفالواتور_يفالواتور_جلب_فيف_كارد_رانك_بيرسينتاج` | `treys.evaluator.Evaluator.get_five_card_rank_percentage` | دالة |
| `تريس_يفالواتور_يفالواتور_كلاس_إلى_نص` | `treys.evaluator.Evaluator.class_to_string` | دالة |
| `تريس_يفالواتور_يفالواتور_هاند_سوماري` | `treys.evaluator.Evaluator.hand_summary` | دالة |
| `تريس_يفالواتور_يفالواتور_يفالوات` | `treys.evaluator.Evaluator.evaluate` | دالة |
| `تريس_كارد_كارد_INT_SUIT_TO_CHAR_SUIT` | `treys.card.Card.INT_SUIT_TO_CHAR_SUIT` | ثابت |
| `تريس_كارد_كارد_STR_RANKS` | `treys.card.Card.STR_RANKS` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_FLUSH` | `treys.lookup.LookupTable.MAX_FLUSH` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_FOUR_OF_A_KIND` | `treys.lookup.LookupTable.MAX_FOUR_OF_A_KIND` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_FULL_HOUSE` | `treys.lookup.LookupTable.MAX_FULL_HOUSE` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_HIGH_CARD` | `treys.lookup.LookupTable.MAX_HIGH_CARD` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_PAIR` | `treys.lookup.LookupTable.MAX_PAIR` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_ROYAL_FLUSH` | `treys.lookup.LookupTable.MAX_ROYAL_FLUSH` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_THREE_OF_A_KIND` | `treys.lookup.LookupTable.MAX_THREE_OF_A_KIND` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_TWO_PAIR` | `treys.lookup.LookupTable.MAX_TWO_PAIR` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_ستريغت` | `treys.lookup.LookupTable.MAX_STRAIGHT` | ثابت |
| `تريس_لوكوب_لوكوب_تابل_MAX_ستريغت_FLUSH` | `treys.lookup.LookupTable.MAX_STRAIGHT_FLUSH` | ثابت |
| `تريس_يفالواتور_PLO_يفالواتور_HAND_طول` | `treys.evaluator.PLOEvaluator.HAND_LENGTH` | ثابت |
| `تريس_يفالواتور_يفالواتور_BOARD_طول` | `treys.evaluator.Evaluator.BOARD_LENGTH` | ثابت |
| `تريس_يفالواتور_يفالواتور_HAND_طول` | `treys.evaluator.Evaluator.HAND_LENGTH` | ثابت |
