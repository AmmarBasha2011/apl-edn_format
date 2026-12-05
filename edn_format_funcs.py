"""مولّد تلقائياً — مكتبة edn_format لـ APL.

مكتبة edn_format للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية edn_format، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDN_FORMAT_FUNCS = {
    "يدن_فورمات_حرف_حرف": "edn_format.char.Char",
    "يدن_فورمات_يدن_بارس_أضف_تاج": "edn_format.edn_parse.add_tag",
    "يدن_فورمات_يدن_بارس_احذف_تاج": "edn_format.edn_parse.remove_tag",
    "يدن_فورمات_يدن_بارس_ب_تيرم_ليف": "edn_format.edn_parse.p_term_leaf",
    "يدن_فورمات_يدن_بارس_ب_خطأ": "edn_format.edn_parse.p_error",
    "يدن_فورمات_يدن_بارس_ب_ديسكارديد_يكسبريسيونس": "edn_format.edn_parse.p_discarded_expressions",
    "يدن_فورمات_يدن_بارس_ب_سيمبل_طبّق": "edn_format.edn_parse.p_simple_map",
    "يدن_فورمات_يدن_بارس_ب_ضبط": "edn_format.edn_parse.p_set",
    "يدن_فورمات_يدن_بارس_ب_طبّق": "edn_format.edn_parse.p_map",
    "يدن_فورمات_يدن_بارس_ب_طبّق_ويث_ناميسباك_تاج": "edn_format.edn_parse.p_map_with_namespace_tag",
    "يدن_فورمات_يدن_بارس_ب_فيكتور": "edn_format.edn_parse.p_vector",
    "يدن_فورمات_يدن_بارس_ب_قائمة": "edn_format.edn_parse.p_list",
    "يدن_فورمات_يدن_بارس_ب_يكسبريسيون": "edn_format.edn_parse.p_expression",
    "يدن_فورمات_يدن_بارس_ب_يكسبريسيون_تاجيد_يليمينت": "edn_format.edn_parse.p_expression_tagged_element",
    "يدن_فورمات_يدن_بارس_ب_يكسبريسيون_تجاهل_يكسبريسيون_يكسبريسيون": "edn_format.edn_parse.p_expression_discard_expression_expression",
    "يدن_فورمات_يدن_بارس_ب_يكسبريسيون_ميتاداتا": "edn_format.edn_parse.p_expression_metadata",
    "يدن_فورمات_يدن_بارس_ب_يكسبريسيونس_يكسبريسيون_يكسبريسيونس": "edn_format.edn_parse.p_expressions_expression_expressions",
    "يدن_فورمات_يدن_بارس_ب_يكسبريسيونس_يمبتي": "edn_format.edn_parse.p_expressions_empty",
    "يدن_فورمات_يدن_بارس_بارس": "edn_format.edn_parse.parse",
    "يدن_فورمات_يدن_بارس_بارس_كل": "edn_format.edn_parse.parse_all",
    "يدن_فورمات_يدن_بارس_تاج": "edn_format.edn_parse.tag",
    "يدن_فورمات_يدن_بارس_تاجيد_يليمينت": "edn_format.edn_parse.TaggedElement",
    "يدن_فورمات_يدن_بارس_يوف": "edn_format.edn_parse.eof",
    "يدن_فورمات_يدن_فرّغ_تسلسل": "edn_format.edn_dump.seq",
    "يدن_فورمات_يدن_فرّغ_فرّغ": "edn_format.edn_dump.dump",
    "يدن_فورمات_يدن_فرّغ_فرّغ_حرف": "edn_format.edn_dump.dump_char",
    "يدن_فورمات_يدن_فرّغ_ودومب": "edn_format.edn_dump.udump",
    "يدن_فورمات_يدن_فرّغ_ونيكود_يسكاب": "edn_format.edn_dump.unicode_escape",
    "يدن_فورمات_يدن_فرّغ_يندينت_أسطر": "edn_format.edn_dump.indent_lines",
    "يدن_فورمات_يدن_ليكس_أساس_يدن_نوع": "edn_format.edn_lex.BaseEdnType",
    "يدن_فورمات_يدن_ليكس_ت_CHAR": "edn_format.edn_lex.t_CHAR",
    "يدن_فورمات_يدن_ليكس_ت_FLOAT": "edn_format.edn_lex.t_FLOAT",
    "يدن_فورمات_يدن_ليكس_ت_HEX_ينتيجير": "edn_format.edn_lex.t_HEX_INTEGER",
    "يدن_فورمات_يدن_ليكس_ت_MAP_ناميسباك_TAG": "edn_format.edn_lex.t_MAP_NAMESPACE_TAG",
    "يدن_فورمات_يدن_ليكس_ت_RATIO": "edn_format.edn_lex.t_RATIO",
    "يدن_فورمات_يدن_ليكس_ت_TAG": "edn_format.edn_lex.t_TAG",
    "يدن_فورمات_يدن_ليكس_ت_تجاهل_TAG": "edn_format.edn_lex.t_DISCARD_TAG",
    "يدن_فورمات_يدن_ليكس_ت_خطأ": "edn_format.edn_lex.t_error",
    "يدن_فورمات_يدن_ليكس_ت_سيمبول": "edn_format.edn_lex.t_SYMBOL",
    "يدن_فورمات_يدن_ليكس_ت_سيمبوليك_VALUE": "edn_format.edn_lex.t_SYMBOLIC_VALUE",
    "يدن_فورمات_يدن_ليكس_ت_كومينت": "edn_format.edn_lex.t_COMMENT",
    "يدن_فورمات_يدن_ليكس_ت_كيورد": "edn_format.edn_lex.t_KEYWORD",
    "يدن_فورمات_يدن_ليكس_ت_نص": "edn_format.edn_lex.t_STRING",
    "يدن_فورمات_يدن_ليكس_ت_وهيتيسباك": "edn_format.edn_lex.t_WHITESPACE",
    "يدن_فورمات_يدن_ليكس_ت_ينتيجير": "edn_format.edn_lex.t_INTEGER",
    "يدن_فورمات_يدن_ليكس_ديكود_يسكابيس": "edn_format.edn_lex.decode_escapes",
    "يدن_فورمات_يدن_ليكس_سيمبول": "edn_format.edn_lex.Symbol",
    "يدن_فورمات_يدن_ليكس_كيورد": "edn_format.edn_lex.Keyword",
    "يدن_فورمات_يدن_ليكس_كيورد_ويث_ناميسباك": "edn_format.edn_lex.Keyword.with_namespace",
    "يدن_فورمات_يدن_ليكس_ليكس": "edn_format.edn_lex.lex",
    "يدن_فورمات_يدن_ليكس_ميتاداتا_قيمة": "edn_format.edn_lex.MetadataValue",
    "يدن_فورمات_يكسيبتيونس_EDN_ديكود_خطأ": "edn_format.exceptions.EDNDecodeError",
    "يدن_فورمات_يموتابل_قائمة_يموتابل_قائمة": "edn_format.immutable_list.ImmutableList",
    "يدن_فورمات_يموتابل_قائمة_يموتابل_قائمة_أدرج": "edn_format.immutable_list.ImmutableList.insert",
    "يدن_فورمات_يموتابل_قائمة_يموتابل_قائمة_رتّب": "edn_format.immutable_list.ImmutableList.sort",
    "يدن_فورمات_يموتابل_قاموس_يموتابل_قاموس": "edn_format.immutable_dict.ImmutableDict",
}

EDN_FORMAT_CONSTS = {
    "يدن_فورمات_يدن_فرّغ_افتراضي_INPUT_ينكودينج": "edn_format.edn_dump.DEFAULT_INPUT_ENCODING",
    "يدن_فورمات_يدن_فرّغ_افتراضي_اوتبوت_ينكودينج": "edn_format.edn_dump.DEFAULT_OUTPUT_ENCODING",
    "يدن_فورمات_يدن_ليكس_MAP_ناميسباك_TAG": "edn_format.edn_lex.MAP_NAMESPACE_TAG",
    "يدن_فورمات_يدن_ليكس_TAG": "edn_format.edn_lex.TAG",
    "يدن_فورمات_يدن_ليكس_تجاهل_TAG": "edn_format.edn_lex.DISCARD_TAG",
    "يدن_فورمات_يدن_ليكس_سيمبول_2": "edn_format.edn_lex.SYMBOL",
    "يدن_فورمات_يدن_ليكس_كيورد_2": "edn_format.edn_lex.KEYWORD",
}

IMPORT_MODULES = ['edn_format', 'edn_format.char', 'edn_format.edn_dump', 'edn_format.edn_lex', 'edn_format.edn_parse', 'edn_format.exceptions', 'edn_format.immutable_dict', 'edn_format.immutable_list']
IMPORT_CHECK = r"(?<![\w.])(?:edn_format)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDN_FORMAT_HELP = [
    "# edn_format - مكتبة edn_format للغة APL",
]

_EDN_FORMAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _edn_format_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDN_FORMAT_CONSTS:
        return EDN_FORMAT_CONSTS[word]
    if word in EDN_FORMAT_FUNCS:
        return EDN_FORMAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDN_FORMAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDN_FORMAT_TOKEN.sub(_edn_format_replace, text)
