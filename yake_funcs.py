"""مولّد تلقائياً — مكتبة yake لـ APL.

مكتبة yake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAKE_FUNCS = {
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة": "yake.data.single_word.SingleWord",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_أضف_وكور": "yake.data.single_word.SingleWord.add_occur",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب": "yake.data.single_word.SingleWord.get",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب_جراف_ميتريكس": "yake.data.single_word.SingleWord.get_graph_metrics",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_جلب_متري": "yake.data.single_word.SingleWord.get_metric",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_حدّث_ه": "yake.data.single_word.SingleWord.update_h",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_ضبط_متري": "yake.data.single_word.SingleWord.set_metric",
    "ياك_بيانات_سينجل_كلمة_سينجل_كلمة_ينفاليدات_جراف_ذاكرة_مؤقتة": "yake.data.single_word.SingleWord.invalidate_graph_cache",
    "ياك_بيانات_فيتوريس_جلب_فيتور_اجريجاتيون": "yake.data.features.get_feature_aggregation",
    "ياك_بيانات_فيتوريس_كالكولات_تيرم_فيتوريس": "yake.data.features.calculate_term_features",
    "ياك_بيانات_فيتوريس_كالكولات_كومبوسيد_فيتوريس": "yake.data.features.calculate_composed_features",
    "ياك_بيانات_كور_بيانات_كور": "yake.data.core.DataCore",
    "ياك_بيانات_كور_بيانات_كور_أضف_كوكور": "yake.data.core.DataCore.add_cooccur",
    "ياك_بيانات_كور_بيانات_كور_أضف_ور_حدّث_كومبوسيدورد": "yake.data.core.DataCore.add_or_update_composedword",
    "ياك_بيانات_كور_بيانات_كور_بويلد_سينجل_تيرمس_فيتوريس": "yake.data.core.DataCore.build_single_terms_features",
    "ياك_بيانات_كور_بيانات_كور_بويلد_كانديدات": "yake.data.core.DataCore.build_candidate",
    "ياك_بيانات_كور_بيانات_كور_بويلد_مولت_تيرمس_فيتوريس": "yake.data.core.DataCore.build_mult_terms_features",
    "ياك_بيانات_كور_بيانات_كور_جلب_تاج": "yake.data.core.DataCore.get_tag",
    "ياك_بيانات_كور_بيانات_كور_جلب_تيرم": "yake.data.core.DataCore.get_term",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة": "yake.data.composed_word.ComposedWord",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_بويلد_فيتوريس": "yake.data.composed_word.ComposedWord.build_features",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_جلب_كومبوسيد_فيتور": "yake.data.composed_word.ComposedWord.get_composed_feature",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_حدّث_كاند": "yake.data.composed_word.ComposedWord.update_cand",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_حدّث_ه": "yake.data.composed_word.ComposedWord.update_h",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_حدّث_ه_ولد": "yake.data.composed_word.ComposedWord.update_h_old",
    "ياك_بيانات_كومبوسيد_كلمة_كومبوسيد_كلمة_هل_فاليد": "yake.data.composed_word.ComposedWord.is_valid",
    "ياك_بيانات_وتيلس_بر_صفّي": "yake.data.utils.pre_filter",
    "ياك_بيانات_وتيلس_توكينيز_سينتينسيس": "yake.data.utils.tokenize_sentences",
    "ياك_كور_ليفينشتين_ليفينشتين": "yake.core.Levenshtein.Levenshtein",
    "ياك_كور_ليفينشتين_ليفينشتين_ديستانك": "yake.core.Levenshtein.Levenshtein.distance",
    "ياك_كور_ليفينشتين_ليفينشتين_راتيو": "yake.core.Levenshtein.Levenshtein.ratio",
    "ياك_كور_هيغليغت_نص_هيغليغتير": "yake.core.highlight.TextHighlighter",
    "ياك_كور_هيغليغت_نص_هيغليغتير_بروسيس_نجرامس": "yake.core.highlight.TextHighlighter.process_ngrams",
    "ياك_كور_هيغليغت_نص_هيغليغتير_جد_ريليفانت_نجرامس": "yake.core.highlight.TextHighlighter.find_relevant_ngrams",
    "ياك_كور_هيغليغت_نص_هيغليغتير_ريبلاك_توكين": "yake.core.highlight.TextHighlighter.replace_token",
    "ياك_كور_هيغليغت_نص_هيغليغتير_فورمات_ن_جرام_نص": "yake.core.highlight.TextHighlighter.format_n_gram_text",
    "ياك_كور_هيغليغت_نص_هيغليغتير_فورمات_واحد_جرام_نص": "yake.core.highlight.TextHighlighter.format_one_gram_text",
    "ياك_كور_هيغليغت_نص_هيغليغتير_هيغليغت": "yake.core.highlight.TextHighlighter.highlight",
    "ياك_كور_ياك_كيورد_يكستراكتور": "yake.core.yake.KeywordExtractor",
    "ياك_كور_ياك_كيورد_يكستراكتور_امسح_كاتشيس": "yake.core.yake.KeywordExtractor.clear_caches",
    "ياك_كور_ياك_كيورد_يكستراكتور_جارو": "yake.core.yake.KeywordExtractor.jaro",
    "ياك_كور_ياك_كيورد_يكستراكتور_جلب_ذاكرة_مؤقتة_إحصاءات": "yake.core.yake.KeywordExtractor.get_cache_stats",
    "ياك_كور_ياك_كيورد_يكستراكتور_سيقم": "yake.core.yake.KeywordExtractor.seqm",
    "ياك_كور_ياك_كيورد_يكستراكتور_ليفس": "yake.core.yake.KeywordExtractor.levs",
    "ياك_كور_ياك_كيورد_يكستراكتور_يكستراكت_كيوردس": "yake.core.yake.KeywordExtractor.extract_keywords",
}

YAKE_CONSTS = {
    "ياك_MAX_NGRAM_SIZE": "yake.MAX_NGRAM_SIZE",
    "ياك_بيانات_كومبوسيد_كلمة_ستوبورد_ويغت": "yake.data.composed_word.STOPWORD_WEIGHT",
    "ياك_بيانات_وتيلس_ستوبورد_ويغت": "yake.data.utils.STOPWORD_WEIGHT",
    "ياك_كور_هيغليغت_افتراضي_هيغليغت_POST": "yake.core.highlight.DEFAULT_HIGHLIGHT_POST",
    "ياك_كور_هيغليغت_افتراضي_هيغليغت_PRE": "yake.core.highlight.DEFAULT_HIGHLIGHT_PRE",
}

IMPORT_MODULES = ['yake', 'yake.core.Levenshtein', 'yake.core.highlight', 'yake.core.yake', 'yake.data.composed_word', 'yake.data.core', 'yake.data.features', 'yake.data.single_word', 'yake.data.utils']
IMPORT_CHECK = r"(?<![\w.])(?:yake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAKE_HELP = [
    "# yake - مكتبة yake للغة APL",
]

_YAKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yake_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAKE_CONSTS:
        return YAKE_CONSTS[word]
    if word in YAKE_FUNCS:
        return YAKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAKE_TOKEN.sub(_yake_replace, text)
