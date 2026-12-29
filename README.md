Last updated: 2026-12-08

# مكتبة python_pgsql_parser للغة APL

مكتبة pgsql_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pgsql_parser`.

## التثبيت

```
عمار مكتبة تحميل python_pgsql_parser
```

أو من داخل مشروعك:

```apl
استورد pgsql_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pgsql_parser`، فلازم تكون متسطبة:

```
pip install python-pgsql-parser
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 82، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بجسقل_بارسير_بارسير_أساس_بارسير_أساس` | `pgsql_parser.parser_base.ParserBase` | دالة |
| `بجسقل_بارسير_بارسير_أساس_بارسير_أساس_إلى_نص` | `pgsql_parser.parser_base.ParserBase.to_string` | دالة |
| `بجسقل_بارسير_بارسير_أساس_بارسير_أساس_ديبوج` | `pgsql_parser.parser_base.ParserBase.debug` | دالة |
| `بجسقل_بارسير_سقل_بارسير_SQL_كويري_بارسير` | `pgsql_parser.sql_parser.SQLQueryParser` | دالة |
| `بجسقل_بارسير_سقل_بارسير_ادفانسيد_DDL_ستاتيمينت_بارسير` | `pgsql_parser.sql_parser.AdvancedDDLStatementParser` | دالة |
| `بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير` | `pgsql_parser.sql_parser.AdvancedSQLParser` | دالة |
| `بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير_جلب_تابل` | `pgsql_parser.sql_parser.AdvancedSQLParser.get_table` | دالة |
| `بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير_جلب_تابل_قائمة` | `pgsql_parser.sql_parser.AdvancedSQLParser.get_table_list` | دالة |
| `بجسقل_بارسير_سقل_بارسير_ادفانسيد_SQL_بارسير_جلب_تابليس` | `pgsql_parser.sql_parser.AdvancedSQLParser.get_tables` | دالة |
| `بجسقل_بارسير_سقل_بارسير_ادفانسيد_ستاتيمينت_اناليزير` | `pgsql_parser.sql_parser.AdvancedStatementAnalyzer` | دالة |
| `بجسقل_بارسير_سقل_بارسير_كولومن_ديف_بارسير` | `pgsql_parser.sql_parser.ColumnDefParser` | دالة |
| `بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير` | `pgsql_parser.sql_lexer.AdvancedSQLLexer` | دالة |
| `بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_اقرأ_سينجل_حرف_توكين` | `pgsql_parser.sql_lexer.AdvancedSQLLexer.read_single_char_token` | دالة |
| `بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_اقرأ_سينجل_ور_داوبل_حرف_وبيراتور` | `pgsql_parser.sql_lexer.AdvancedSQLLexer.read_single_or_double_char_operator` | دالة |
| `بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_جلب_ستاتيمينتس` | `pgsql_parser.sql_lexer.AdvancedSQLLexer.get_statements` | دالة |
| `بجسقل_بارسير_سقل_ليكسير_ادفانسيد_SQL_ليكسير_كومسوم` | `pgsql_parser.sql_lexer.AdvancedSQLLexer.comsume` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير` | `pgsql_parser.sqlparser.SQLParser` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_أضف_تابل` | `pgsql_parser.sqlparser.SQLParser.add_table` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_ادفانك` | `pgsql_parser.sqlparser.SQLParser.advance` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_استهلك` | `pgsql_parser.sqlparser.SQLParser.consume` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_استهلك_يدينتيفير` | `pgsql_parser.sqlparser.SQLParser.consume_identifier` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_اطّلع` | `pgsql_parser.sqlparser.SQLParser.peek` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_إنشاء` | `pgsql_parser.sqlparser.SQLParser.parse_create` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_إنشاء_عرض` | `pgsql_parser.sqlparser.SQLParser.parse_create_view` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_افتراضي_قيمة` | `pgsql_parser.sqlparser.SQLParser.parse_default_value` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير` | `pgsql_parser.sqlparser.SQLParser.parse_alter` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_أسقط` | `pgsql_parser.sqlparser.SQLParser.parse_alter_drop` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_أضف` | `pgsql_parser.sqlparser.SQLParser.parse_alter_add` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_رينام` | `pgsql_parser.sqlparser.SQLParser.parse_alter_rename` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_التير_كولومن` | `pgsql_parser.sqlparser.SQLParser.parse_alter_column` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_بريماري_مفتاح` | `pgsql_parser.sqlparser.SQLParser.parse_primary_key` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_بيانات_نوع` | `pgsql_parser.sqlparser.SQLParser.parse_data_type` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_تابل_يليمينتس` | `pgsql_parser.sqlparser.SQLParser.parse_table_elements` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_تشيك_كونسترينت` | `pgsql_parser.sqlparser.SQLParser.parse_check_constraint` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_ريمينينج` | `pgsql_parser.sqlparser.SQLParser.parse_remaining` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_ستاتيمينت` | `pgsql_parser.sqlparser.SQLParser.parse_statement` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_سكريبت` | `pgsql_parser.sqlparser.SQLParser.parse_script` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_فريد_كونسترينت` | `pgsql_parser.sqlparser.SQLParser.parse_unique_constraint` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_فوريجن_مفتاح` | `pgsql_parser.sqlparser.SQLParser.parse_foreign_key` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_فوريجن_مفتاح_ريف` | `pgsql_parser.sqlparser.SQLParser.parse_foreign_key_ref` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_كولومن_ديفينيتيون` | `pgsql_parser.sqlparser.SQLParser.parse_column_definition` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_كونسترينت` | `pgsql_parser.sqlparser.SQLParser.parse_constraint` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_وبجيكت_اسم` | `pgsql_parser.sqlparser.SQLParser.parse_object_name` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بارس_يكسبريسيون` | `pgsql_parser.sqlparser.SQLParser.parse_expression` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_بريفياوس` | `pgsql_parser.sqlparser.SQLParser.previous` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_تري_جلب_كونسترينت_اسم` | `pgsql_parser.sqlparser.SQLParser.try_get_constraint_name` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_تشيك` | `pgsql_parser.sqlparser.SQLParser.check` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_تشيك_اهيد` | `pgsql_parser.sqlparser.SQLParser.check_ahead` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_جلب_تابل` | `pgsql_parser.sqlparser.SQLParser.get_table` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_جلب_تابليس` | `pgsql_parser.sqlparser.SQLParser.get_tables` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_ريسيت` | `pgsql_parser.sqlparser.SQLParser.reset` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_ستاتيمينت_جينيراتور` | `pgsql_parser.sqlparser.SQLParser.statement_generator` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_طابق` | `pgsql_parser.sqlparser.SQLParser.match` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_لوك_اهيد` | `pgsql_parser.sqlparser.SQLParser.look_ahead` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_بارسير_هل_عند_نهاية` | `pgsql_parser.sqlparser.SQLParser.is_at_end` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_ليكسير` | `pgsql_parser.sqlparser.SQLLexer` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_ليكسير_توكينيز` | `pgsql_parser.sqlparser.SQLLexer.tokenize` | دالة |
| `بجسقل_بارسير_سقلبارسير_SQL_ليكسير_قسّم_سقل_ستاتيمينتس` | `pgsql_parser.sqlparser.SQLLexer.split_sql_statements` | دالة |
| `بجسقل_بارسير_سقلبارسير_بريماري_مفتاح` | `pgsql_parser.sqlparser.PrimaryKey` | دالة |
| `بجسقل_بارسير_سقلبارسير_تابل` | `pgsql_parser.sqlparser.Table` | دالة |
| `بجسقل_بارسير_سقلبارسير_تابل_أضف_كولومن` | `pgsql_parser.sqlparser.Table.add_column` | دالة |
| `بجسقل_بارسير_سقلبارسير_تابل_جلب_كواليفيد_اسم` | `pgsql_parser.sqlparser.Table.get_qualified_name` | دالة |
| `بجسقل_بارسير_سقلبارسير_توكين` | `pgsql_parser.sqlparser.Token` | دالة |
| `بجسقل_بارسير_سقلبارسير_توكين_نوع` | `pgsql_parser.sqlparser.TokenType` | دالة |
| `بجسقل_بارسير_سقلبارسير_فهرس` | `pgsql_parser.sqlparser.Index` | دالة |
| `بجسقل_بارسير_سقلبارسير_فوريجن_مفتاح` | `pgsql_parser.sqlparser.ForeignKey` | دالة |
| `بجسقل_بارسير_سقلبارسير_كولومن` | `pgsql_parser.sqlparser.Column` | دالة |
| `بجسقل_بارسير_سقلبارسير_كونسترينت` | `pgsql_parser.sqlparser.Constraint` | دالة |
| `بجسقل_بارسير_موديلس_بريماري_مفتاح` | `pgsql_parser.models.PrimaryKey` | دالة |
| `بجسقل_بارسير_موديلس_تابل` | `pgsql_parser.models.Table` | دالة |
| `بجسقل_بارسير_موديلس_تابل_أضف_كولومن` | `pgsql_parser.models.Table.add_column` | دالة |
| `بجسقل_بارسير_موديلس_تابل_جلب_كواليفيد_اسم` | `pgsql_parser.models.Table.get_qualified_name` | دالة |
| `بجسقل_بارسير_موديلس_توكين` | `pgsql_parser.models.Token` | دالة |
| `بجسقل_بارسير_موديلس_توكين_نوع` | `pgsql_parser.models.TokenType` | دالة |
| `بجسقل_بارسير_موديلس_توكين_وفال` | `pgsql_parser.models.Token.uval` | دالة |
| `بجسقل_بارسير_موديلس_ستاتيمينت` | `pgsql_parser.models.Statement` | دالة |
| `بجسقل_بارسير_موديلس_ستاتيمينت_جلب_ستاتيمينت_است` | `pgsql_parser.models.Statement.get_statement_ast` | دالة |
| `بجسقل_بارسير_موديلس_فهرس` | `pgsql_parser.models.Index` | دالة |
| `بجسقل_بارسير_موديلس_فوريجن_مفتاح` | `pgsql_parser.models.ForeignKey` | دالة |
| `بجسقل_بارسير_موديلس_كولومن` | `pgsql_parser.models.Column` | دالة |
| `بجسقل_بارسير_موديلس_كولومن_وفال` | `pgsql_parser.models.Column.uval` | دالة |
| `بجسقل_بارسير_موديلس_كونسترينت` | `pgsql_parser.models.Constraint` | دالة |
