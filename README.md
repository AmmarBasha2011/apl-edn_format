# مكتبة edn_format للغة APL

مكتبة edn_format للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `edn_format`.

## التثبيت

```
عمار مكتبة تحميل edn_format
```

أو من داخل مشروعك:

```apl
استورد edn_format
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `edn_format`، فلازم تكون متسطبة:

```
pip install edn_format
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 56، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يدن_فورمات_حرف_حرف` | `edn_format.char.Char` | دالة |
| `يدن_فورمات_يدن_بارس_أضف_تاج` | `edn_format.edn_parse.add_tag` | دالة |
| `يدن_فورمات_يدن_بارس_احذف_تاج` | `edn_format.edn_parse.remove_tag` | دالة |
| `يدن_فورمات_يدن_بارس_ب_تيرم_ليف` | `edn_format.edn_parse.p_term_leaf` | دالة |
| `يدن_فورمات_يدن_بارس_ب_خطأ` | `edn_format.edn_parse.p_error` | دالة |
| `يدن_فورمات_يدن_بارس_ب_ديسكارديد_يكسبريسيونس` | `edn_format.edn_parse.p_discarded_expressions` | دالة |
| `يدن_فورمات_يدن_بارس_ب_سيمبل_طبّق` | `edn_format.edn_parse.p_simple_map` | دالة |
| `يدن_فورمات_يدن_بارس_ب_ضبط` | `edn_format.edn_parse.p_set` | دالة |
| `يدن_فورمات_يدن_بارس_ب_طبّق` | `edn_format.edn_parse.p_map` | دالة |
| `يدن_فورمات_يدن_بارس_ب_طبّق_ويث_ناميسباك_تاج` | `edn_format.edn_parse.p_map_with_namespace_tag` | دالة |
| `يدن_فورمات_يدن_بارس_ب_فيكتور` | `edn_format.edn_parse.p_vector` | دالة |
| `يدن_فورمات_يدن_بارس_ب_قائمة` | `edn_format.edn_parse.p_list` | دالة |
| `يدن_فورمات_يدن_بارس_ب_يكسبريسيون` | `edn_format.edn_parse.p_expression` | دالة |
| `يدن_فورمات_يدن_بارس_ب_يكسبريسيون_تاجيد_يليمينت` | `edn_format.edn_parse.p_expression_tagged_element` | دالة |
| `يدن_فورمات_يدن_بارس_ب_يكسبريسيون_تجاهل_يكسبريسيون_يكسبريسيون` | `edn_format.edn_parse.p_expression_discard_expression_expression` | دالة |
| `يدن_فورمات_يدن_بارس_ب_يكسبريسيون_ميتاداتا` | `edn_format.edn_parse.p_expression_metadata` | دالة |
| `يدن_فورمات_يدن_بارس_ب_يكسبريسيونس_يكسبريسيون_يكسبريسيونس` | `edn_format.edn_parse.p_expressions_expression_expressions` | دالة |
| `يدن_فورمات_يدن_بارس_ب_يكسبريسيونس_يمبتي` | `edn_format.edn_parse.p_expressions_empty` | دالة |
| `يدن_فورمات_يدن_بارس_بارس` | `edn_format.edn_parse.parse` | دالة |
| `يدن_فورمات_يدن_بارس_بارس_كل` | `edn_format.edn_parse.parse_all` | دالة |
| `يدن_فورمات_يدن_بارس_تاج` | `edn_format.edn_parse.tag` | دالة |
| `يدن_فورمات_يدن_بارس_تاجيد_يليمينت` | `edn_format.edn_parse.TaggedElement` | دالة |
| `يدن_فورمات_يدن_بارس_يوف` | `edn_format.edn_parse.eof` | دالة |
| `يدن_فورمات_يدن_فرّغ_تسلسل` | `edn_format.edn_dump.seq` | دالة |
| `يدن_فورمات_يدن_فرّغ_فرّغ` | `edn_format.edn_dump.dump` | دالة |
| `يدن_فورمات_يدن_فرّغ_فرّغ_حرف` | `edn_format.edn_dump.dump_char` | دالة |
| `يدن_فورمات_يدن_فرّغ_ودومب` | `edn_format.edn_dump.udump` | دالة |
| `يدن_فورمات_يدن_فرّغ_ونيكود_يسكاب` | `edn_format.edn_dump.unicode_escape` | دالة |
| `يدن_فورمات_يدن_فرّغ_يندينت_أسطر` | `edn_format.edn_dump.indent_lines` | دالة |
| `يدن_فورمات_يدن_ليكس_أساس_يدن_نوع` | `edn_format.edn_lex.BaseEdnType` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_CHAR` | `edn_format.edn_lex.t_CHAR` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_FLOAT` | `edn_format.edn_lex.t_FLOAT` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_HEX_ينتيجير` | `edn_format.edn_lex.t_HEX_INTEGER` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_MAP_ناميسباك_TAG` | `edn_format.edn_lex.t_MAP_NAMESPACE_TAG` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_RATIO` | `edn_format.edn_lex.t_RATIO` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_TAG` | `edn_format.edn_lex.t_TAG` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_تجاهل_TAG` | `edn_format.edn_lex.t_DISCARD_TAG` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_خطأ` | `edn_format.edn_lex.t_error` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_سيمبول` | `edn_format.edn_lex.t_SYMBOL` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_سيمبوليك_VALUE` | `edn_format.edn_lex.t_SYMBOLIC_VALUE` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_كومينت` | `edn_format.edn_lex.t_COMMENT` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_كيورد` | `edn_format.edn_lex.t_KEYWORD` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_نص` | `edn_format.edn_lex.t_STRING` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_وهيتيسباك` | `edn_format.edn_lex.t_WHITESPACE` | دالة |
| `يدن_فورمات_يدن_ليكس_ت_ينتيجير` | `edn_format.edn_lex.t_INTEGER` | دالة |
| `يدن_فورمات_يدن_ليكس_ديكود_يسكابيس` | `edn_format.edn_lex.decode_escapes` | دالة |
| `يدن_فورمات_يدن_ليكس_سيمبول` | `edn_format.edn_lex.Symbol` | دالة |
| `يدن_فورمات_يدن_ليكس_كيورد` | `edn_format.edn_lex.Keyword` | دالة |
| `يدن_فورمات_يدن_ليكس_كيورد_ويث_ناميسباك` | `edn_format.edn_lex.Keyword.with_namespace` | دالة |
| `يدن_فورمات_يدن_ليكس_ليكس` | `edn_format.edn_lex.lex` | دالة |
| `يدن_فورمات_يدن_ليكس_ميتاداتا_قيمة` | `edn_format.edn_lex.MetadataValue` | دالة |
| `يدن_فورمات_يكسيبتيونس_EDN_ديكود_خطأ` | `edn_format.exceptions.EDNDecodeError` | دالة |
| `يدن_فورمات_يموتابل_قائمة_يموتابل_قائمة` | `edn_format.immutable_list.ImmutableList` | دالة |
| `يدن_فورمات_يموتابل_قائمة_يموتابل_قائمة_أدرج` | `edn_format.immutable_list.ImmutableList.insert` | دالة |
| `يدن_فورمات_يموتابل_قائمة_يموتابل_قائمة_رتّب` | `edn_format.immutable_list.ImmutableList.sort` | دالة |
| `يدن_فورمات_يموتابل_قاموس_يموتابل_قاموس` | `edn_format.immutable_dict.ImmutableDict` | دالة |
| `يدن_فورمات_يدن_فرّغ_افتراضي_INPUT_ينكودينج` | `edn_format.edn_dump.DEFAULT_INPUT_ENCODING` | ثابت |
| `يدن_فورمات_يدن_فرّغ_افتراضي_اوتبوت_ينكودينج` | `edn_format.edn_dump.DEFAULT_OUTPUT_ENCODING` | ثابت |
| `يدن_فورمات_يدن_ليكس_MAP_ناميسباك_TAG` | `edn_format.edn_lex.MAP_NAMESPACE_TAG` | ثابت |
| `يدن_فورمات_يدن_ليكس_TAG` | `edn_format.edn_lex.TAG` | ثابت |
| `يدن_فورمات_يدن_ليكس_تجاهل_TAG` | `edn_format.edn_lex.DISCARD_TAG` | ثابت |
| `يدن_فورمات_يدن_ليكس_سيمبول_2` | `edn_format.edn_lex.SYMBOL` | ثابت |
| `يدن_فورمات_يدن_ليكس_كيورد_2` | `edn_format.edn_lex.KEYWORD` | ثابت |
