"""مولّد تلقائياً — مكتبة python_pgsql_parser لـ APL.

مكتبة pgsql_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pgsql_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_PGSQL_PARSER_FUNCS = {
    "بجسقل_بارسير_بارسير_أساس_بارسير_أساس": "pgsql_parser.parser_base.ParserBase",
    "بجسقل_بارسير_بارسير_أساس_بارسير_أساس_إلى_نص": "pgsql_parser.parser_base.ParserBase.to_string",
    "بجسقل_بارسير_بارسير_أساس_بارسير_أساس_ديبوج": "pgsql_parser.parser_base.ParserBase.debug",
    "بجسقل_بارسير_سقل_بارسير_SQL_كويري_بارسير": "pgsql_parser.sql_parser.SQLQueryParser",
    "بجسقل_بارسير_سقل_بارسير_ادفانسيد_DDL_ستاتيمينت_بارسير": "pgsql_parser.sql_parser.AdvancedDDLStatementParser",
    "بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير": "pgsql_parser.sql_parser.AdvancedSQLParser",
    "بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير_جلب_تابل": "pgsql_parser.sql_parser.AdvancedSQLParser.get_table",
    "بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير_جلب_تابل_قائمة": "pgsql_parser.sql_parser.AdvancedSQLParser.get_table_list",
    "بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير_جلب_تابليس": "pgsql_parser.sql_parser.AdvancedSQLParser.get_tables",
    "بجسقل_بارسير_سقل_بارسير_ادفانسيد_ستاتيمينت_اناليزير": "pgsql_parser.sql_parser.AdvancedStatementAnalyzer",
    "بجسقل_بارسير_سقل_بارسير_كولومن_ديف_بارسير": "pgsql_parser.sql_parser.ColumnDefParser",
    "بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير": "pgsql_parser.sql_lexer.AdvancedSQLLexer",
    "بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_اقرأ_سينجل_حرف_توكين": "pgsql_parser.sql_lexer.AdvancedSQLLexer.read_single_char_token",
    "بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_اقرأ_سينجل_ور_داوبل_حرف_وبيراتور": "pgsql_parser.sql_lexer.AdvancedSQLLexer.read_single_or_double_char_operator",
    "بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_جلب_ستاتيمينتس": "pgsql_parser.sql_lexer.AdvancedSQLLexer.get_statements",
    "بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_كومسوم": "pgsql_parser.sql_lexer.AdvancedSQLLexer.comsume",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير": "pgsql_parser.sqlparser.SQLParser",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_أضف_تابل": "pgsql_parser.sqlparser.SQLParser.add_table",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_ادفانك": "pgsql_parser.sqlparser.SQLParser.advance",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_استهلك": "pgsql_parser.sqlparser.SQLParser.consume",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_استهلك_يدينتيفير": "pgsql_parser.sqlparser.SQLParser.consume_identifier",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_اطّلع": "pgsql_parser.sqlparser.SQLParser.peek",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_إنشاء": "pgsql_parser.sqlparser.SQLParser.parse_create",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_إنشاء_عرض": "pgsql_parser.sqlparser.SQLParser.parse_create_view",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_افتراضي_قيمة": "pgsql_parser.sqlparser.SQLParser.parse_default_value",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير": "pgsql_parser.sqlparser.SQLParser.parse_alter",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_أسقط": "pgsql_parser.sqlparser.SQLParser.parse_alter_drop",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_أضف": "pgsql_parser.sqlparser.SQLParser.parse_alter_add",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_رينام": "pgsql_parser.sqlparser.SQLParser.parse_alter_rename",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_كولومن": "pgsql_parser.sqlparser.SQLParser.parse_alter_column",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_بريماري_مفتاح": "pgsql_parser.sqlparser.SQLParser.parse_primary_key",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_بيانات_نوع": "pgsql_parser.sqlparser.SQLParser.parse_data_type",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_تابل_يليمينتس": "pgsql_parser.sqlparser.SQLParser.parse_table_elements",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_تشيك_كونسترينت": "pgsql_parser.sqlparser.SQLParser.parse_check_constraint",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_ريمينينج": "pgsql_parser.sqlparser.SQLParser.parse_remaining",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_ستاتيمينت": "pgsql_parser.sqlparser.SQLParser.parse_statement",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_سكريبت": "pgsql_parser.sqlparser.SQLParser.parse_script",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_فريد_كونسترينت": "pgsql_parser.sqlparser.SQLParser.parse_unique_constraint",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_فوريجن_مفتاح": "pgsql_parser.sqlparser.SQLParser.parse_foreign_key",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_فوريجن_مفتاح_ريف": "pgsql_parser.sqlparser.SQLParser.parse_foreign_key_ref",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_كولومن_ديفينيتيون": "pgsql_parser.sqlparser.SQLParser.parse_column_definition",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_كونسترينت": "pgsql_parser.sqlparser.SQLParser.parse_constraint",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_وبجيكت_اسم": "pgsql_parser.sqlparser.SQLParser.parse_object_name",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_يكسبريسيون": "pgsql_parser.sqlparser.SQLParser.parse_expression",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_بريفياوس": "pgsql_parser.sqlparser.SQLParser.previous",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_تري_جلب_كونسترينت_اسم": "pgsql_parser.sqlparser.SQLParser.try_get_constraint_name",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_تشيك": "pgsql_parser.sqlparser.SQLParser.check",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_تشيك_اهيد": "pgsql_parser.sqlparser.SQLParser.check_ahead",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_جلب_تابل": "pgsql_parser.sqlparser.SQLParser.get_table",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_جلب_تابليس": "pgsql_parser.sqlparser.SQLParser.get_tables",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_ريسيت": "pgsql_parser.sqlparser.SQLParser.reset",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_ستاتيمينت_جينيراتور": "pgsql_parser.sqlparser.SQLParser.statement_generator",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_طابق": "pgsql_parser.sqlparser.SQLParser.match",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_لوك_اهيد": "pgsql_parser.sqlparser.SQLParser.look_ahead",
    "بجسقل_بارسير_سقلبارسير_SQL_بارسير_هل_عند_نهاية": "pgsql_parser.sqlparser.SQLParser.is_at_end",
    "بجسقل_بارسير_سقلبارسير_SQL_ليكسير": "pgsql_parser.sqlparser.SQLLexer",
    "بجسقل_بارسير_سقلبارسير_SQL_ليكسير_توكينيز": "pgsql_parser.sqlparser.SQLLexer.tokenize",
    "بجسقل_بارسير_سقلبارسير_SQL_ليكسير_قسّم_سقل_ستاتيمينتس": "pgsql_parser.sqlparser.SQLLexer.split_sql_statements",
    "بجسقل_بارسير_سقلبارسير_بريماري_مفتاح": "pgsql_parser.sqlparser.PrimaryKey",
    "بجسقل_بارسير_سقلبارسير_تابل": "pgsql_parser.sqlparser.Table",
    "بجسقل_بارسير_سقلبارسير_تابل_أضف_كولومن": "pgsql_parser.sqlparser.Table.add_column",
    "بجسقل_بارسير_سقلبارسير_تابل_جلب_كواليفيد_اسم": "pgsql_parser.sqlparser.Table.get_qualified_name",
    "بجسقل_بارسير_سقلبارسير_توكين": "pgsql_parser.sqlparser.Token",
    "بجسقل_بارسير_سقلبارسير_توكين_نوع": "pgsql_parser.sqlparser.TokenType",
    "بجسقل_بارسير_سقلبارسير_فهرس": "pgsql_parser.sqlparser.Index",
    "بجسقل_بارسير_سقلبارسير_فوريجن_مفتاح": "pgsql_parser.sqlparser.ForeignKey",
    "بجسقل_بارسير_سقلبارسير_كولومن": "pgsql_parser.sqlparser.Column",
    "بجسقل_بارسير_سقلبارسير_كونسترينت": "pgsql_parser.sqlparser.Constraint",
    "بجسقل_بارسير_موديلس_بريماري_مفتاح": "pgsql_parser.models.PrimaryKey",
    "بجسقل_بارسير_موديلس_تابل": "pgsql_parser.models.Table",
    "بجسقل_بارسير_موديلس_تابل_أضف_كولومن": "pgsql_parser.models.Table.add_column",
    "بجسقل_بارسير_موديلس_تابل_جلب_كواليفيد_اسم": "pgsql_parser.models.Table.get_qualified_name",
    "بجسقل_بارسير_موديلس_توكين": "pgsql_parser.models.Token",
    "بجسقل_بارسير_موديلس_توكين_نوع": "pgsql_parser.models.TokenType",
    "بجسقل_بارسير_موديلس_توكين_وفال": "pgsql_parser.models.Token.uval",
    "بجسقل_بارسير_موديلس_ستاتيمينت": "pgsql_parser.models.Statement",
    "بجسقل_بارسير_موديلس_ستاتيمينت_جلب_ستاتيمينت_است": "pgsql_parser.models.Statement.get_statement_ast",
    "بجسقل_بارسير_موديلس_فهرس": "pgsql_parser.models.Index",
    "بجسقل_بارسير_موديلس_فوريجن_مفتاح": "pgsql_parser.models.ForeignKey",
    "بجسقل_بارسير_موديلس_كولومن": "pgsql_parser.models.Column",
    "بجسقل_بارسير_موديلس_كولومن_وفال": "pgsql_parser.models.Column.uval",
    "بجسقل_بارسير_موديلس_كونسترينت": "pgsql_parser.models.Constraint",
}

PYTHON_PGSQL_PARSER_CONSTS = {
}

IMPORT_MODULES = ['pgsql_parser', 'pgsql_parser.models', 'pgsql_parser.parser_base', 'pgsql_parser.sql_lexer', 'pgsql_parser.sql_parser', 'pgsql_parser.sqlparser']
IMPORT_CHECK = r"(?<![\w.])(?:pgsql_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_PGSQL_PARSER_HELP = [
    "# python_pgsql_parser - مكتبة pgsql_parser للغة APL",
]

_PYTHON_PGSQL_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_pgsql_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_PGSQL_PARSER_CONSTS:
        return PYTHON_PGSQL_PARSER_CONSTS[word]
    if word in PYTHON_PGSQL_PARSER_FUNCS:
        return PYTHON_PGSQL_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_PGSQL_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_PGSQL_PARSER_TOKEN.sub(_python_pgsql_parser_replace, text)
