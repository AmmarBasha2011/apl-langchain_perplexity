"""مولّد تلقائياً — مكتبة langchain_perplexity لـ APL.

مكتبة langchain_perplexity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_perplexity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_PERPLEXITY_FUNCS = {
    "لانجتشين_بيربليكسيتي_أنواع_ميديا_ريسبونس": "langchain_perplexity.types.MediaResponse",
    "لانجتشين_بيربليكسيتي_أنواع_ميديا_ريسبونس_وفيريديس": "langchain_perplexity.types.MediaResponseOverrides",
    "لانجتشين_بيربليكسيتي_أنواع_وسير_لوكاتيون": "langchain_perplexity.types.UserLocation",
    "لانجتشين_بيربليكسيتي_أنواع_ويب_سيرتش_خيارات": "langchain_perplexity.types.WebSearchOptions",
    "لانجتشين_بيربليكسيتي_اوتبوت_بارسيرس_ريسونينج_جسون_اوتبوت_بارسير": "langchain_perplexity.output_parsers.ReasoningJsonOutputParser",
    "لانجتشين_بيربليكسيتي_اوتبوت_بارسيرس_ريسونينج_جسون_اوتبوت_بارسير_بارس_نتيجة": "langchain_perplexity.output_parsers.ReasoningJsonOutputParser.parse_result",
    "لانجتشين_بيربليكسيتي_اوتبوت_بارسيرس_ريسونينج_ستروكتوريد_اوتبوت_بارسير": "langchain_perplexity.output_parsers.ReasoningStructuredOutputParser",
    "لانجتشين_بيربليكسيتي_اوتبوت_بارسيرس_ريسونينج_ستروكتوريد_اوتبوت_بارسير_بارس_نتيجة": "langchain_perplexity.output_parsers.ReasoningStructuredOutputParser.parse_result",
    "لانجتشين_بيربليكسيتي_اوتبوت_بارسيرس_ستريب_ثينك_تاجس": "langchain_perplexity.output_parsers.strip_think_tags",
    "لانجتشين_بيربليكسيتي_تشات_موديلس_بيربليكسيتي_ريسبونسيس_تدفق_خطأ": "langchain_perplexity.chat_models.PerplexityResponsesStreamError",
    "لانجتشين_بيربليكسيتي_تشات_موديلس_تشات_بيربليكسيتي": "langchain_perplexity.chat_models.ChatPerplexity",
    "لانجتشين_بيربليكسيتي_تشات_موديلس_تشات_بيربليكسيتي_بويلد_يكسترا": "langchain_perplexity.chat_models.ChatPerplexity.build_extra",
    "لانجتشين_بيربليكسيتي_تشات_موديلس_تشات_بيربليكسيتي_بيند_تولس": "langchain_perplexity.chat_models.ChatPerplexity.bind_tools",
    "لانجتشين_بيربليكسيتي_تشات_موديلس_تشات_بيربليكسيتي_فاليدات_ينفيرونمينت": "langchain_perplexity.chat_models.ChatPerplexity.validate_environment",
    "لانجتشين_بيربليكسيتي_تشات_موديلس_تشات_بيربليكسيتي_ويث_ستروكتوريد_اوتبوت": "langchain_perplexity.chat_models.ChatPerplexity.with_structured_output",
    "لانجتشين_بيربليكسيتي_تولس_بيربليكسيتي_سيرتش_ريسولتس": "langchain_perplexity.tools.PerplexitySearchResults",
    "لانجتشين_بيربليكسيتي_تولس_بيربليكسيتي_سيرتش_ريسولتس_فاليدات_ينفيرونمينت": "langchain_perplexity.tools.PerplexitySearchResults.validate_environment",
    "لانجتشين_بيربليكسيتي_تولس_بيربليكسيتي_سيرتش_ريسولتس_موديل_بوست_ينيت": "langchain_perplexity.tools.PerplexitySearchResults.model_post_init",
    "لانجتشين_بيربليكسيتي_ريتريفيرس_بيربليكسيتي_سيرتش_ريتريفير": "langchain_perplexity.retrievers.PerplexitySearchRetriever",
    "لانجتشين_بيربليكسيتي_ريتريفيرس_بيربليكسيتي_سيرتش_ريتريفير_فاليدات_ينفيرونمينت": "langchain_perplexity.retrievers.PerplexitySearchRetriever.validate_environment",
    "لانجتشين_بيربليكسيتي_ريتريفيرس_بيربليكسيتي_سيرتش_ريتريفير_موديل_بوست_ينيت": "langchain_perplexity.retrievers.PerplexitySearchRetriever.model_post_init",
    "لانجتشين_بيربليكسيتي_يمبيدينجس_بيربليكسيتي_يمبيدينجس": "langchain_perplexity.embeddings.PerplexityEmbeddings",
    "لانجتشين_بيربليكسيتي_يمبيدينجس_بيربليكسيتي_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_perplexity.embeddings.PerplexityEmbeddings.aembed_documents",
    "لانجتشين_بيربليكسيتي_يمبيدينجس_بيربليكسيتي_يمبيدينجس_ايمبيد_كويري": "langchain_perplexity.embeddings.PerplexityEmbeddings.aembed_query",
    "لانجتشين_بيربليكسيتي_يمبيدينجس_بيربليكسيتي_يمبيدينجس_فاليدات_ينفيرونمينت": "langchain_perplexity.embeddings.PerplexityEmbeddings.validate_environment",
    "لانجتشين_بيربليكسيتي_يمبيدينجس_بيربليكسيتي_يمبيدينجس_يمبيد_دوكومينتس": "langchain_perplexity.embeddings.PerplexityEmbeddings.embed_documents",
    "لانجتشين_بيربليكسيتي_يمبيدينجس_بيربليكسيتي_يمبيدينجس_يمبيد_كويري": "langchain_perplexity.embeddings.PerplexityEmbeddings.embed_query",
}

LANGCHAIN_PERPLEXITY_CONSTS = {
}

IMPORT_MODULES = ['langchain_perplexity', 'langchain_perplexity.chat_models', 'langchain_perplexity.embeddings', 'langchain_perplexity.output_parsers', 'langchain_perplexity.retrievers', 'langchain_perplexity.tools', 'langchain_perplexity.types']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_perplexity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_PERPLEXITY_HELP = [
    "# langchain_perplexity - مكتبة langchain_perplexity للغة APL",
]

_LANGCHAIN_PERPLEXITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_perplexity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_PERPLEXITY_CONSTS:
        return LANGCHAIN_PERPLEXITY_CONSTS[word]
    if word in LANGCHAIN_PERPLEXITY_FUNCS:
        return LANGCHAIN_PERPLEXITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_PERPLEXITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_PERPLEXITY_TOKEN.sub(_langchain_perplexity_replace, text)
