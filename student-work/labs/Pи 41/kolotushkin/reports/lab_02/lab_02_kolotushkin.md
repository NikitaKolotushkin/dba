# Лабораторная работа 02. Доступ к eshop: роли, ACL и строки

**Колотушкин Никита Алексеевич, ПИ 4-1.** Опыты: 10–11.12.2026. Финальная проверка: 11.12.2026.

[Задание преподавателя](../../source/labs/lab_02/lab_02.md) · [Протоколы и артефакты](evidence/INDEX.md)

## Исходная схема

На этапе №2 в eshop были 3 покупателя, 3 товара, 3 заказа и 4 позиции. Это учебные данные задания. После №6 база расширена, поэтому начальный и итоговый объёмы разделены по времени в протоколах.

~~~mermaid
erDiagram
    audit_log {
        bigint id PK "bigint; NOT NULL"
        text action "text; NULL allowed"
        timestamptz created_at "timestamp with time zone; NULL allowed"
    }
    customers {
        bigint id PK "bigint; NOT NULL"
        text name "text; NOT NULL"
        text email UK "text; NOT NULL"
        text phone "text; NULL allowed"
        text region "text; NOT NULL"
        timestamptz created_at "timestamp with time zone; NULL allowed"
    }
    order_items {
        bigint id PK "bigint; NOT NULL"
        bigint order_id FK "bigint; NOT NULL"
        bigint product_id FK "bigint; NOT NULL"
        integer quantity "integer; NOT NULL"
        numeric unit_price "numeric(10,2); NOT NULL"
    }
    orders {
        bigint id PK "bigint; NOT NULL"
        bigint customer_id FK "bigint; NOT NULL"
        text status "text; NOT NULL"
        numeric total_amount "numeric(12,2); NOT NULL"
        timestamptz created_at "timestamp with time zone; NULL allowed"
    }
    price_history {
        bigint id PK "bigint; NOT NULL"
        bigint product_id "bigint; NULL allowed"
        numeric old_price "numeric(10,2); NULL allowed"
        timestamptz changed_at "timestamp with time zone; NULL allowed"
    }
    products {
        bigint id PK "bigint; NOT NULL"
        text name "text; NOT NULL"
        text description "text; NULL allowed"
        numeric price "numeric(10,2); NOT NULL"
        integer stock_qty "integer; NOT NULL"
        timestamptz created_at "timestamp with time zone; NULL allowed"
    }
    orders ||--o{ order_items : "order_items_order_id_fkey"
    products ||--o{ order_items : "order_items_product_id_fkey"
    customers ||--o{ orders : "orders_customer_id_fkey"
~~~


[Схема и наполнение](schema_data.sql), [создание ролей с локальным вводом секретов](roles.sql), [матрица прав](access_matrix.md), [политики из каталога](policies.sql).

## Что проверено

analyst_ivanova наследует eshop_readonly: SELECT разрешён, INSERT customers завершается 42501. customers_by_region оставляет 2 строки при MSK и 1 при SPB на начальных данных. Без app.current_region результат пуст: current_setting(...,true) возвращает NULL, а выражение политики не становится TRUE. postgres как суперпользователь видит все 3 строки. RLS оставлен включённым для следующих работ.

GRANT ON ALL TABLES относится к текущим объектам. ALTER DEFAULT PRIVILEGES относится к будущим объектам конкретного создателя — здесь postgres. audit_log унаследовал SELECT readonly; новая price_history не получила SELECT eshop_report до явного GRANT. После выдачи право проверено повторно. В information_schema.table_privileges видны табличные выдачи, а наследование проверяется has_table_privilege и реальным входом.

## Самостоятельная часть

~~~mermaid
flowchart LR
    DBA[postgres: администрирование] --> RO[eshop_readonly: чтение]
    DBA --> APP[eshop_app: приложение]
    DBA --> REPORT[eshop_report: отчётность]
    DBA --> MANAGER[eshop_manager: SELECT INSERT UPDATE]
    RO --> IV[analyst_ivanova]
    APP --> AB[app_backend]
    REPORT --> PE[analyst_petrov]
~~~


eshop_manager получил SELECT/INSERT/UPDATE на все шесть таблиц начального этапа и USAGE sequences. [Проверены все 18 положительных ACL и шесть запретов DELETE](../../verification/facts.json); [INSERT/UPDATE price_history откатились](../../verification/manager_write_rollback.txt). Последовательности нетранзакционны: использованный id может быть пропущен, это не потерянная строка.

app_backend видит orders только pending/processing; политики INSERT/UPDATE также ограничивают активные статусы и сохраняют исходные прикладные GRANT. Политика не является BYPASSRLS. Приложение не входит в eshop_readonly: на customers действует default-deny при отсутствии применимой политики, несмотря на табличный SELECT. Для manager RLS тоже не отключался.

Реальные входы с независимыми паролями подтверждены в [проверке аналитика](evidence/actual_login_analyst.txt) и [приложения](evidence/actual_login_app.txt). Пароли в архив отчётов не входят.

Готовые изображения: [начальная ERD, SVG](eshop_initial.svg), [роли, SVG](roles.svg). На ролевой схеме стрелки слева направо показывают администрирование/передачу прав; postgres администрирует группы, а не объявляется их MEMBER. LOGIN наследуют соответствующие групповые роли.

## Исправление менеджера по K01

Добавлены отдельные SELECT/INSERT/UPDATE-политики eshop_manager на customers/orders с USING/WITH CHECK(true), в соответствии с неограниченной SIU-моделью менеджера. RLS остаётся включённой, SUPERUSER/BYPASSRLS не выдавались. Реальные SELECT/INSERT/UPDATE проверены на всех шести таблицах, INSERT с явным отрицательным id и UPDATE откатились; шесть DELETE отклонены и тестовых строк нет. Защита аналитика/приложения сохранена. [Применённый SQL](../../restore/manager_policies.sql), [реальные SIU](../../verification/review_manager_real_SIU.txt), [запреты DELETE](../../verification/review_manager_DELETE_denied.txt).
