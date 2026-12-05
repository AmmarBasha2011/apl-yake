# مكتبة yake للغة APL

مكتبة yake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yake`.

## التثبيت

```
عمار مكتبة تحميل yake
```

أو من داخل مشروعك:

```apl
استورد yake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yake`، فلازم تكون متسطبة:

```
pip install yake
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 45، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة` | `yake.data.single_word.SingleWord` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_أضف_وكور` | `yake.data.single_word.SingleWord.add_occur` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب` | `yake.data.single_word.SingleWord.get` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب_جراف_ميتريكس` | `yake.data.single_word.SingleWord.get_graph_metrics` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب_متري` | `yake.data.single_word.SingleWord.get_metric` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_حدّث_ه` | `yake.data.single_word.SingleWord.update_h` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_ضبط_متري` | `yake.data.single_word.SingleWord.set_metric` | دالة |
| `ياك_بيانات_سينجل_كلمة_سينجل_كلمة_ينفاليدات_جراف_ذاكرة_مؤقتة` | `yake.data.single_word.SingleWord.invalidate_graph_cache` | دالة |
| `ياك_بيانات_فيتوريس_جلب_فيتور_اجريجاتيون` | `yake.data.features.get_feature_aggregation` | دالة |
| `ياك_بيانات_فيتوريس_كالكولات_تيرم_فيتوريس` | `yake.data.features.calculate_term_features` | دالة |
| `ياك_بيانات_فيتوريس_كالكولات_كومبوسيد_فيتوريس` | `yake.data.features.calculate_composed_features` | دالة |
| `ياك_بيانات_كور_بيانات_كور` | `yake.data.core.DataCore` | دالة |
| `ياك_بيانات_كور_بيانات_كور_أضف_كوكور` | `yake.data.core.DataCore.add_cooccur` | دالة |
| `ياك_بيانات_كور_بيانات_كور_أضف_ور_حدّث_كومبوسيدورد` | `yake.data.core.DataCore.add_or_update_composedword` | دالة |
| `ياك_بيانات_كور_بيانات_كور_بويلد_سينجل_تيرمس_فيتوريس` | `yake.data.core.DataCore.build_single_terms_features` | دالة |
| `ياك_بيانات_كور_بيانات_كور_بويلد_كانديدات` | `yake.data.core.DataCore.build_candidate` | دالة |
| `ياك_بيانات_كور_بيانات_كور_بويلد_مولت_تيرمس_فيتوريس` | `yake.data.core.DataCore.build_mult_terms_features` | دالة |
| `ياك_بيانات_كور_بيانات_كور_جلب_تاج` | `yake.data.core.DataCore.get_tag` | دالة |
| `ياك_بيانات_كور_بيانات_كور_جلب_تيرم` | `yake.data.core.DataCore.get_term` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة` | `yake.data.composed_word.ComposedWord` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_بويلد_فيتوريس` | `yake.data.composed_word.ComposedWord.build_features` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_جلب_كومبوسيد_فيتور` | `yake.data.composed_word.ComposedWord.get_composed_feature` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_حدّث_كاند` | `yake.data.composed_word.ComposedWord.update_cand` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_حدّث_ه` | `yake.data.composed_word.ComposedWord.update_h` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_حدّث_ه_ولد` | `yake.data.composed_word.ComposedWord.update_h_old` | دالة |
| `ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_هل_فاليد` | `yake.data.composed_word.ComposedWord.is_valid` | دالة |
| `ياك_بيانات_وتيلس_بر_صفّي` | `yake.data.utils.pre_filter` | دالة |
| `ياك_بيانات_وتيلس_توكينيز_سينتينسيس` | `yake.data.utils.tokenize_sentences` | دالة |
| `ياك_كور_ليفينشتين_ليفينشتين` | `yake.core.Levenshtein.Levenshtein` | دالة |
| `ياك_كور_ليفينشتين_ليفينشتين_ديستانك` | `yake.core.Levenshtein.Levenshtein.distance` | دالة |
| `ياك_كور_ليفينشتين_ليفينشتين_راتيو` | `yake.core.Levenshtein.Levenshtein.ratio` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير` | `yake.core.highlight.TextHighlighter` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير_بروسيس_نجرامس` | `yake.core.highlight.TextHighlighter.process_ngrams` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير_جد_ريليفانت_نجرامس` | `yake.core.highlight.TextHighlighter.find_relevant_ngrams` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير_ريبلاك_توكين` | `yake.core.highlight.TextHighlighter.replace_token` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير_فورمات_ن_جرام_نص` | `yake.core.highlight.TextHighlighter.format_n_gram_text` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير_فورمات_واحد_جرام_نص` | `yake.core.highlight.TextHighlighter.format_one_gram_text` | دالة |
| `ياك_كور_هيغليغت_نص_هيغليغتير_هيغليغت` | `yake.core.highlight.TextHighlighter.highlight` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور` | `yake.core.yake.KeywordExtractor` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور_امسح_كاتشيس` | `yake.core.yake.KeywordExtractor.clear_caches` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور_جارو` | `yake.core.yake.KeywordExtractor.jaro` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور_جلب_ذاكرة_مؤقتة_إحصاءات` | `yake.core.yake.KeywordExtractor.get_cache_stats` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور_سيقم` | `yake.core.yake.KeywordExtractor.seqm` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور_ليفس` | `yake.core.yake.KeywordExtractor.levs` | دالة |
| `ياك_كور_ياك_كيورد_يكستراكتور_يكستراكت_كيوردس` | `yake.core.yake.KeywordExtractor.extract_keywords` | دالة |
| `ياك_MAX_NGRAM_SIZE` | `yake.MAX_NGRAM_SIZE` | ثابت |
| `ياك_بيانات_كومبوسيد_كلمة_ستوبورد_ويغت` | `yake.data.composed_word.STOPWORD_WEIGHT` | ثابت |
| `ياك_بيانات_وتيلس_ستوبورد_ويغت` | `yake.data.utils.STOPWORD_WEIGHT` | ثابت |
| `ياك_كور_هيغليغت_افتراضي_هيغليغت_POST` | `yake.core.highlight.DEFAULT_HIGHLIGHT_POST` | ثابت |
| `ياك_كور_هيغليغت_افتراضي_هيغليغت_PRE` | `yake.core.highlight.DEFAULT_HIGHLIGHT_PRE` | ثابت |
