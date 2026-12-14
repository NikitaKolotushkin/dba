# Итоговый отчёт по проекту eshop

**Колотушкин Никита Алексеевич, группа ПИ 4-1.** Опыты 10–11.12.2026; финальная проверка 11.12.2026, Europe/Moscow.

Отдельный PostgreSQL18.7 работает на 55433, PgBouncer —6433. Предписанные SQL и данные сохранены, метрики получены заново. Учебные логины analyst_ivanova/app_backend обозначают роли модели, а не автора работы. [Все10лабораторных](README.md), [приёмка дампа](verification/delivery_restore_receipt.json), [особенности требований](discrepancies.md).

## 1. База данных eshop

База хранит покупателей, каталог товаров, заказы и позиции интернет-магазина. Аналитик получает региональный срез, приложение — разрешённые активные заказы, DBA обслуживает схему. order_items реализует N:M между заказом и товаром; categories классифицирует продукты, promo_codes — необязательная связь заказа с промокодом. Сервер не гарантирует, что заказ уже имеет позиции, поэтому кратность допускает 0 дочерних строк.

~~~mermaid
erDiagram
    audit_log {
        bigint id PK "bigint; NOT NULL"
        text action "text; NULL allowed"
        timestamptz created_at "timestamp with time zone; NULL allowed"
    }
    categories {
        integer id PK "integer; NOT NULL"
        text name UK "text; NOT NULL"
    }
    customers {
        bigint id PK "bigint; NOT NULL"
        text email UK "text; NOT NULL"
        text phone "text; NULL allowed"
        text region "text; NOT NULL"
        timestamptz created_at "timestamp with time zone; NULL allowed"
        bytea phone_encrypted "bytea; NULL allowed"
        integer loyalty_points "integer; NULL allowed"
        text full_name "text; NOT NULL"
    }
    flyway_schema_history {
        integer installed_rank PK "integer; NOT NULL"
        character_varying version "character varying(50); NULL allowed"
        character_varying description "character varying(200); NOT NULL"
        character_varying type "character varying(20); NOT NULL"
        character_varying script "character varying(1000); NOT NULL"
        integer checksum "integer; NULL allowed"
        character_varying installed_by "character varying(100); NOT NULL"
        timestamp_without_time_zone installed_on "timestamp without time zone; NOT NULL"
        integer execution_time "integer; NOT NULL"
        boolean success "boolean; NOT NULL"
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
        integer promo_code_id FK "integer; NULL allowed"
        integer manager_id "integer; NOT NULL"
        timestamptz confirmed_at "timestamp with time zone; NOT NULL"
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
        integer category_id FK "integer; NULL allowed"
    }
    promo_codes {
        integer id PK "integer; NOT NULL"
        text code UK "text; NOT NULL"
        numeric discount_pct "numeric(5,2); NOT NULL"
        date valid_until "date; NULL allowed"
        boolean is_active "boolean; NOT NULL"
    }
    orders ||--o{ order_items : "order_items_order_id_fkey"
    categories |o--o{ products : "products_category_id_fkey"
    customers ||--o{ orders : "orders_customer_id_fkey"
    products ||--o{ order_items : "order_items_product_id_fkey"
    promo_codes |o--o{ orders : "orders_promo_code_id_fkey"
~~~

Поля PK/FK и nullable взяты из каталога. Итоговое имя покупателя —full_name; name удалено V008. manager_id хранит учебный 0 и не объявляется FK на несуществующую managers. audit_log,price_history и flyway_schema_history присутствуют на диаграмме.

| Таблица | Строк |
| --- | --- |
| audit_log | 0 |
| categories | 3 |
| customers | 20000 |
| flyway_schema_history | 9 |
| order_items | 600000 |
| orders | 200000 |
| price_history | 0 |
| products | 1000 |
| promo_codes | 2 |

[Полный DDL](reports/lab_10/eshop_final_schema.sql), [каталог типов и ограничений](verification/catalog.json). Финальное восстановление сверило constraints,indexes,views,ACL,RLS и все значения sequences. Разрывы физических ordinal_position после DROP COLUMN нормализованы до логического порядка. Дополнительные права на представления расширения возвращаются [отдельным SQL](restore/post_restore_extension_acl.sql), который также проверен при restore.

## 2. Роли и RLS

| Роль | Тип | Назначение |
| --- | --- | --- |
| eshop_readonly | NOLOGIN | CONNECT, USAGE public, SELECT; customers ограничены RLS |
| eshop_app | NOLOGIN | SELECT customers/products; SELECT/INSERT/UPDATE orders/order_items; USAGE sequences; RLS orders |
| analyst_ivanova | LOGIN | Наследует eshop_readonly; отрицательная INSERT проверена |
| app_backend | LOGIN | Наследует eshop_app; прямой и пулерный входы проверены |

Используется RBAC для группы прав и атрибутное условие региона/статуса в RLS. GRANT открывает операцию, RLS ограничивает строки: отсутствие применимой политики запрещает видимость. Суперпользователь обходит RLS и не подходит для проверки аналитика. Для отсутствующего app.current_region current_setting(...,true) даёт NULL, равенство не TRUE, строк не видно.

~~~sql
CREATE POLICY customers_by_region ON customers FOR SELECT TO eshop_readonly USING ((region = current_setting('app.current_region'::text, true)));
CREATE POLICY manager_insert ON customers FOR INSERT TO eshop_manager WITH CHECK (true);
CREATE POLICY manager_select ON customers FOR SELECT TO eshop_manager USING (true);
CREATE POLICY manager_update ON customers FOR UPDATE TO eshop_manager USING (true) WITH CHECK (true);
CREATE POLICY app_active_orders ON orders FOR SELECT TO eshop_app USING ((status = ANY (ARRAY['pending'::text, 'processing'::text])));
CREATE POLICY app_insert_orders ON orders FOR INSERT TO eshop_app WITH CHECK ((status = ANY (ARRAY['pending'::text, 'processing'::text])));
CREATE POLICY app_update_orders ON orders FOR UPDATE TO eshop_app USING ((status = ANY (ARRAY['pending'::text, 'processing'::text]))) WITH CHECK ((status = ANY (ARRAY['pending'::text, 'processing'::text])));
CREATE POLICY manager_insert ON orders FOR INSERT TO eshop_manager WITH CHECK (true);
CREATE POLICY manager_select ON orders FOR SELECT TO eshop_manager USING (true);
CREATE POLICY manager_update ON orders FOR UPDATE TO eshop_manager USING (true) WITH CHECK (true);
~~~

[Полная матрица](reports/lab_02/access_matrix.md) показывает реальные права на каждую таблицу. eshop_manager получил SIU на шесть начальных таблиц, запрет DELETE проверен 6 раз; доступ к sequences проверен вставкой с откатом. DEFAULT PRIVILEGES относится к будущим объектам конкретного создателя.

## 3. Резервное копирование

| Уровень | Команда | Частота регламента | Хранение | Локальное назначение |
|---|---|---|---|---|
| Логический | pg_dump -Fc | каждый день | 14 дней | backups/*.dump |
| Физический | pg_basebackup -Fp -Xs --checkpoint=fast | раз в неделю | 4 недели | backups/basebackup_complete |
| Глобальные объекты | pg_dumpall --globals-only | раз в неделю | 4 недели | private/globals_private.sql |
| WAL | archive_command | непрерывно | не менее 7 дней и до удаления зависимых basebackup | wal_archive |

Цели логического режима: RPO≤24 ч/RTO≤30 мин; физический+WAL: RPO≤1 мин/RTO≤60 мин при исправном архиве. Это учебные целевые величины. Полное восстановление финальной копии заняло 16.141 с на данном стенде, без времени восстановления инфраструктуры. Все 9 таблиц, каталог и sequences совпали. failed_count архиватора 0; basebackup_complete проверен pg_verifybackup. Первая физическая попытка с удалённым WAL сохранена как неудачная; затем выполнена полная новая копия с fast checkpoint.

Логический dump переносит объекты одной БД, globals — роли кластера, basebackup+WAL позволяют восстановить кластер и точку времени при непрерывной цепочке. В №4 выполнена учебная логическая симуляция safe_point, а не настоящий физический PITR. Самостоятельный pending-drill вернул только утраченные заказы и каскадные позиции: до/после совпали хеши.

[Регламент](reports/lab_03/backup_policy.md), [daily-script](scripts/backup_eshop.sh), [runbook двух аварий](reports/lab_04/failover_runbook.md), [реестр локальных копий](BACKUPS.md). Контактные каналы не предоставлены. Публичные дампы синтетические; отдельная локальная копия зашифрована с обратным сравнением. Одно устройство D не реализует 3-2-1.

## 4. Мониторинг

Начальный снимок №5 отделён от больших данных №6: cache hit99.97%,1 клиентское соединение,0idle in transaction,max_connections210. У трёх orders было 3 живых/3 мёртвых версии:50% не трактуется как авария без абсолютного объёма. У products после 20UPDATE dead60→0 послеVACUUM; размер оставался 8192B даже послеFULL.

| Метрика | Предлагаемый сигнал | Проверка |
| --- | --- | --- |
| Соединения | >80% предупреждение, >90% критично | pg_stat_activity/max_connections |
| Idle in transaction | >60s | pg_stat_activity; idle-cancel не завершает транзакцию |
| Ожидание блокировки | >5s | pg_blocking_pids, log_lock_waits |
| Cache hit | <99% устойчиво | pg_stat_database и профиль нагрузки |
| Dead tuples | >20% при существенном числе | pg_stat_user_tables, последние vacuum/autovacuum |
| Медленный SQL | ≥500ms журналировать | log_min_duration_statement=500 |

Все журналы выделенного экземпляра за 10–11 декабря прочитаны по завершённым строкам: 120 SQL-duration ≥500ms на момент 2026-12-11 16:19:40.07435+03. AUDIT, parse/bind и фоновые сообщения не прибавлялись. [SHA каждого snapshot и распределение по БД](verification/slow_count.json). [Health report](reports/lab_05/db_health_report.md) содержит 4 состояния VACUUM и размеры. pgBadger/auto_explain опциональны и не устанавливались.

## 5. Производительность

Зерно 0.42, 20 000 customers / 1000 products / 200 000 orders / 600 000 order_items. Серии Q1–Q3 по 5 вызовов отделены от отдельных EXPLAIN. В выбранной серии после индексов самым медленным по mean был Q1; максимальный относительный разброс был у Q3. Для Q1 выполнена предварительная агрегация и EXCEPT ALL в обе стороны:0 различий. Для Q3 отдельно рассмотрены прогрев и конкуренция с реальным монитором активных сеансов. Наблюдаемый разброс сам по себе не доказывает конкретную причину.

| Вариант | Узел/индекс | Execution Time, ms | Буферы |
| --- | --- | --- | --- |
| Без status-индекса | Parallel Seq Scan on orders | 74.245 | Buffers: shared hit=3717 |
| Полный B-tree | Bitmap Heap Scan on orders; Bitmap Index Scan on idx_orders_status | 11.873 | Buffers: shared hit=1644 read=6 |
| Частичный | Bitmap Heap Scan on orders; Bitmap Index Scan on idx_orders_active | 8.921 | Buffers: shared hit=1644 read=5 |
| delivered, частичный не подходит | Seq Scan on orders | 89.189 | Buffers: shared hit=3717 |

Частичный status='pending' экономит размер и пригоден при доказуемом предикате. В составном индексе равенство status предшествует диапазону created_at. CONCURRENTLY для product_id подтверждён valid; LOWER(email) требует такого же выражения. При work_mem=64kB оба Hash Join дали Batches=1: spill в этом опыте не наблюдался. Отдельный Q1 HashAggregate дал Batches=5, Disk Usage=656kB. Глобальное увеличение work_mem для каждого узла и клиента опасно.

Autovacuum orders: scale_factor=0.01 и analyze_scale_factor=0.005;1000 изменений ниже исходного порога≈40050, ещё 4000 выше нового≈2050. Реально вырос autovacuum_count, а не только счётчик ручного vacuum.

| Режим | Backend именно нагрузки | Другие app backend | sv_active | cl_waiting | TPS | latency,ms | Интервал снимка UTC |
|---|---|---|---|---|---|---|---|
| transaction | 10 | 0 | 10 | 40 | 1362.555906 | 36.696 | 2026-12-11T14:17:02.118577+00:00 — 2026-12-11T14:17:11.133103+00:00 |
| direct | 50 | 10 | 0 | 0 | 1119.867274 | 44.648 | 2026-12-11T14:17:27.474940+00:00 — 2026-12-11T14:17:30.661822+00:00 |
| session | 15 | 0 | 15 | 35 | 1187.043308 | 42.121 | 2026-12-11T14:18:14.336051+00:00 — 2026-12-11T14:18:25.778719+00:00 |

Итог PgBouncer —transaction,default_pool_size=10, reserve_pool_size=5, max_client_conn=200. В новой серии наблюдались 50 прямых backend, а 10idle-соединений пулера учтены отдельно; session показал очередь во время нагрузки. Выборки ограничены реальными UTC-интервалами и живым процессом pgbench. Пул ограничивает процессы и создаёт очередь; ускорение локального COUNT не гарантируется. SQL PREPARE/SET могут зависеть от закреплённого backend, SET LOCAL предпочтителен внутри транзакции. Protocol prepared statements JDBC и SQL PREPARE различаются.

[Полные планы и метрики](reports/lab_06/lab06_report.md), [индексы](reports/lab_07/index_comparison.md), [обоснование пула](reports/lab_07/pgbouncer_justification.md).

## 6. Информационная безопасность

SCRAM,RLS,loopback-only,ssl=on,hostssl/hostnossl-reject для app_backend, backend TLS для PgBouncer, pgAudit write/ddl/role и объектный SELECT. Положительный и отрицательный TLS-тесты повторены на финальном стенде. phone_encrypted заполнен 20000 раз; исходная расшифровка сверена до замены phone на***.

~~~ini
pgaudit.log = 'write,ddl,role'
pgaudit.log_catalog = off
pgaudit.log_relation = on
~~~

Пример собственного аудита:

~~~text
2026-12-10 22:24:46 MSK [23568]: [1-1] user=analyst_ivanova,db=eshop,app=psql,client=127.0.0.1 LOG:  AUDIT: OBJECT,1,1,READ,SELECT,TABLE,public.customers,"SELECT current_user,id,name,phone FROM customers ORDER BY id LIMIT 3",<not logged>
~~~

В учебной классификации сочетание ФИО/email/телефона —общие ПДн. Реальный уровень защищённости и организационные меры нельзя объявить реализованными одним SQL. Демонстрационный ключ задания находится в SQL/аудите и не подходит промышленной системе. Подписанные согласия, назначенный ответственный, география и год хранения не вымышлены. [Заполненный ИБ-чек-лист](reports/lab_08/ib_checklist.md) показывает технические факты и ограничения.

## 7. Миграции Flyway

Миграции после применения неизменяемы; validate защищает checksum. В опыте изменение комментария V002 вызвало ошибку, затем восстановлены исходные байты. Repeatable R__ зависит от текущей схемы и после V008 использует full_name; старая запись Superseded нормальна.

~~~text
A more recent version of Flyway is available. Find out more about Flyway 13.14.0 at https://rd.gt/3rXiSlV

Flyway OSS Edition 10.22.0 by Redgate

See release notes here: https://rd.gt/416ObMi
Database: jdbc:postgresql://127.0.0.1:55433/eshop (PostgreSQL 18.7)
WARNING: Flyway upgrade recommended: PostgreSQL 18.7 is newer than this version of Flyway and support has not been tested. The latest supported version of PostgreSQL is 17.
Schema version: 008

+------------+---------+-----------------------------+----------+---------------------+------------+----------+
| Category   | Version | Description                 | Type     | Installed On        | State      | Undoable |
+------------+---------+-----------------------------+----------+---------------------+------------+----------+
|            | 1       | initial_eshop_schema        | BASELINE | 2026-12-10 22:25:29 | Baseline   | No       |
| Versioned  | 002     | add products category       | SQL      | 2026-12-10 22:25:55 | Success    | No       |
| Versioned  | 003     | create promo codes          | SQL      | 2026-12-10 22:27:54 | Success    | No       |
| Repeatable |         | orders summary view         | SQL      | 2026-12-10 22:28:06 | Superseded |          |
| Versioned  | 004     | add customer loyalty points | SQL      | 2026-12-10 22:30:05 | Success    | No       |
| Versioned  | 006     | fix manager id              | SQL      | 2026-12-10 22:30:56 | Success    | No       |
| Versioned  | 007     | add confirmed at safe       | SQL      | 2026-12-10 22:31:27 | Success    | No       |
| Versioned  | 008     | rename customer name        | SQL      | 2026-12-10 22:31:59 | Success    | No       |
| Repeatable |         | orders summary view         | SQL      | 2026-12-10 22:32:00 | Success    |          |
+------------+---------+-----------------------------+----------+---------------------+------------+----------+


EXIT 0
~~~

BASELINE1 регистрирует уже созданную схему, не выполняет V001. V005 отозвана после 23502 и транзакционного rollback; оставлен.sql.bak, V006 nullable→заполнение 0→NOT NULL успешно исправила путь. Failed-записей 0. Несуществующие V001/V005 Success не добавлялись ради шаблона.

[V003 Plan](migration_plan_V003.md) содержит конкретную Pending-цель, backup SHA,3s/90s, репетицию 55P03/57014; [Runbook](reports/lab_09/deploy_runbook_V003.md), [V004 Plan](reports/lab_09/migration_plan_V004.md). Будущее окно и оператор отсутствуют; согласование не заявляется.

## 8. Zero-downtime и rollback

| Операция | Риск прямого варианта | Более безопасная последовательность |
| --- | --- | --- |
| NOT NULL | Ошибка на NULL, сильный lock при проверке | Nullable → пакетный backfill → CHECK NOT VALID/VALIDATE → SET NOT NULL с лимитами |
| Переименование | Старые клиенты теряют колонку | Новая колонка → совместимые версии/двойная запись → backfill → переключение → удаление старой в следующем релизе |
| Индекс | Обычный CREATE INDEX блокирует запись | CONCURRENTLY вне транзакции; проверить indisvalid и убрать неудачный INVALID |
| Тип столбца | Возможна полная перезапись | Новая колонка нужного типа, пакетное заполнение, переключение клиентов |
| DROP TABLE | Потеря данных и зависимостей | Проверить зависимости/backup, отключить использование, согласовать удаление |
| VACUUM FULL | ACCESS EXCLUSIVE, перезапись | Окно обслуживания; обычный VACUUM для повторного использования места |

V007/V008 выполнены в точной последовательности задания, но один большой транзакционный файл не доказывает отсутствие простоя. DEFAULT now() в V007 уже заполняет старые строки текущим временем, поэтому следующий WHERE IS NULL не обязан перенести created_at; DROP DEFAULT заставляет новые INSERT указывать confirmed_at. После V008 R__ обновлена до full_name. CONCURRENTLY-индекс valid; vacuumdb --full --analyze и reindexdb --concurrently выполнены.

Forward fix сохраняет историю и данные лучше механического DROP поля. repair меняет метаданные, а не отменяет DDL. Undo рассмотрен как альтернатива до исправления, поверх V006 он не запускался.

## 9. Выводы

Существенные проверки — отрицательные: запрет INSERT/DELETE, idle-cancel не освобождает lock, незашифрованный app-вход отвергается, изменение checksum обнаруживается, блокируемая V003 откатывается, V005 не проходит NOT NULL. Успех утилиты дополнен сравнением данных и каталога.

При повторном проекте следует разделить совместимость клиентов и удаление старой колонки по релизам, защищать ключи и аудит внешним хранилищем, автоматизировать внешние копии и плановый restore. Контакты, согласованный будущий деплой и устная защита не заменяются выдуманными фактами. [Реестр требований](verification/requirements.md) показывает статус каждого чек-листа. Архив — перенос файлов пользователю; по условиям курса сдаётся ссылка на публичный репозиторий.

Проверка K01: отдельные manager-политики обеспечивают настоящие SIU на customers/orders; все шесть таблиц проверены с ROLLBACK, DELETE запрещён. [Протокол](verification/review_manager_real_SIU.txt).
