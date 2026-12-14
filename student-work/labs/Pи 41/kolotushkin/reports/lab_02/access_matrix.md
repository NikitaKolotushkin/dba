# Фактическая матрица доступа

| Роль | Таблица | CONNECT | USAGE public | S | I | U | D |
| --- | --- | --- | --- | --- | --- | --- | --- |
| analyst_ivanova | audit_log | True | True | True | False | False | False |
| analyst_ivanova | categories | True | True | True | False | False | False |
| analyst_ivanova | customers | True | True | True | False | False | False |
| analyst_ivanova | flyway_schema_history | True | True | True | False | False | False |
| analyst_ivanova | order_items | True | True | True | False | False | False |
| analyst_ivanova | orders | True | True | True | False | False | False |
| analyst_ivanova | price_history | True | True | True | False | False | False |
| analyst_ivanova | products | True | True | True | False | False | False |
| analyst_ivanova | promo_codes | True | True | True | False | False | False |
| analyst_petrov | audit_log | True | True | True | False | False | False |
| analyst_petrov | categories | True | True | True | False | False | False |
| analyst_petrov | customers | True | True | True | False | False | False |
| analyst_petrov | flyway_schema_history | True | True | True | False | False | False |
| analyst_petrov | order_items | True | True | True | False | False | False |
| analyst_petrov | orders | True | True | True | False | False | False |
| analyst_petrov | price_history | True | True | True | False | False | False |
| analyst_petrov | products | True | True | True | False | False | False |
| analyst_petrov | promo_codes | True | True | True | False | False | False |
| app_backend | audit_log | True | True | False | False | False | False |
| app_backend | categories | True | True | False | False | False | False |
| app_backend | customers | True | True | True | False | False | False |
| app_backend | flyway_schema_history | True | True | False | False | False | False |
| app_backend | order_items | True | True | True | True | True | False |
| app_backend | orders | True | True | True | True | True | False |
| app_backend | price_history | True | True | False | False | False | False |
| app_backend | products | True | True | True | False | False | False |
| app_backend | promo_codes | True | True | False | False | False | False |
| eshop_app | audit_log | True | True | False | False | False | False |
| eshop_app | categories | True | True | False | False | False | False |
| eshop_app | customers | True | True | True | False | False | False |
| eshop_app | flyway_schema_history | True | True | False | False | False | False |
| eshop_app | order_items | True | True | True | True | True | False |
| eshop_app | orders | True | True | True | True | True | False |
| eshop_app | price_history | True | True | False | False | False | False |
| eshop_app | products | True | True | True | False | False | False |
| eshop_app | promo_codes | True | True | False | False | False | False |
| eshop_manager | audit_log | True | True | True | True | True | False |
| eshop_manager | categories | True | True | False | False | False | False |
| eshop_manager | customers | True | True | True | True | True | False |
| eshop_manager | flyway_schema_history | True | True | False | False | False | False |
| eshop_manager | order_items | True | True | True | True | True | False |
| eshop_manager | orders | True | True | True | True | True | False |
| eshop_manager | price_history | True | True | True | True | True | False |
| eshop_manager | products | True | True | True | True | True | False |
| eshop_manager | promo_codes | True | True | False | False | False | False |
| eshop_readonly | audit_log | True | True | True | False | False | False |
| eshop_readonly | categories | True | True | True | False | False | False |
| eshop_readonly | customers | True | True | True | False | False | False |
| eshop_readonly | flyway_schema_history | True | True | True | False | False | False |
| eshop_readonly | order_items | True | True | True | False | False | False |
| eshop_readonly | orders | True | True | True | False | False | False |
| eshop_readonly | price_history | True | True | True | False | False | False |
| eshop_readonly | products | True | True | True | False | False | False |
| eshop_readonly | promo_codes | True | True | True | False | False | False |
| eshop_report | audit_log | True | True | True | False | False | False |
| eshop_report | categories | True | True | True | False | False | False |
| eshop_report | customers | True | True | True | False | False | False |
| eshop_report | flyway_schema_history | True | True | True | False | False | False |
| eshop_report | order_items | True | True | True | False | False | False |
| eshop_report | orders | True | True | True | False | False | False |
| eshop_report | price_history | True | True | True | False | False | False |
| eshop_report | products | True | True | True | False | False | False |
| eshop_report | promo_codes | True | True | True | False | False | False |

Это ACL после всех работ. RLS применяется дополнительно к табличным GRANT: наличие SELECT не гарантирует видимость строк. eshop_manager получил SIU на шесть таблиц, существовавших в №2; это не право обходить RLS и не автоматический GRANT на будущую историю Flyway. USAGE на sequences выдан для вставок с serial/bigserial. CONNECT и USAGE schema не заменяют табличные права.

После исправления K01 отдельные manager-политики дают полный SIU-доступ к customers/orders при включённой RLS. Подтверждены реальные операции всех 6 таблиц сrollback и запретыDELETE, не только ACL.
