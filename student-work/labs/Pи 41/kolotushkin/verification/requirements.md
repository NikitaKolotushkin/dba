# Проверка требований преподавателя

**Колотушкин Никита Алексеевич, ПИ 4-1.**

Формулировки взяты из оригинальных чек-листов source/labs. «Подтверждено» означает локальный технический факт, а не отметку преподавателя в LMS. Открытые организационные поля не скрыты.

| Пункт | Требование | Статус | Доказательство |
| --- | --- | --- | --- |
| 01.01 | PostgreSQL установлен, экземпляр запущен. | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 01.02 | DBeaver установлен, соединение с локальным сервером работает. | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 01.03 | База `chinook` создана скриптом, таблицы и данные на месте. | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 01.04 | Создан файл резервной копии (`.sql`). | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 01.05 | База `chinook` удалена. | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 01.06 | База `chinook` восстановлена из копии; данные совпадают с исходными. | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 01.07 | ERD схемы `chinook` построена (Mermaid или DBeaver). | Подтверждено | [Отчёт](../reports/lab_01/lab_01_kolotushkin.md), [доказательства](../reports/lab_01/evidence/INDEX.md) |
| 02.01 | База `eshop` создана, 4 таблицы с данными. | Подтверждено | [Отчёт](../reports/lab_02/lab_02_kolotushkin.md), [доказательства](../reports/lab_02/evidence/INDEX.md) |
| 02.02 | Роли `eshop_readonly`, `eshop_app`, `analyst_ivanova`, `app_backend` созданы. | Подтверждено | [Отчёт](../reports/lab_02/lab_02_kolotushkin.md), [доказательства](../reports/lab_02/evidence/INDEX.md) |
| 02.03 | `analyst_ivanova` может выполнять SELECT, но не INSERT на `customers`. | Подтверждено | [Отчёт](../reports/lab_02/lab_02_kolotushkin.md), [доказательства](../reports/lab_02/evidence/INDEX.md) |
| 02.04 | RLS включён: `analyst_ivanova` с `app.current_region='MSK'` видит 2 клиента из 3. | Подтверждено | [Отчёт](../reports/lab_02/lab_02_kolotushkin.md), [доказательства](../reports/lab_02/evidence/INDEX.md) |
| 02.05 | ERD схемы сгенерирована в DBeaver. | Подтверждено | [Отчёт](../reports/lab_02/lab_02_kolotushkin.md), [доказательства](../reports/lab_02/evidence/INDEX.md) |
| 03.01 | `eshop_plain.sql` — plain-дамп создан, файл открывается в VS Code. | Подтверждено | [Отчёт](../reports/lab_03/lab_03_kolotushkin.md), [доказательства](../reports/lab_03/evidence/INDEX.md) |
| 03.02 | `eshop_YYYYMMDD.dump` — custom-дамп создан; `pg_restore --list` выводит объекты. | Подтверждено | [Отчёт](../reports/lab_03/lab_03_kolotushkin.md), [доказательства](../reports/lab_03/evidence/INDEX.md) |
| 03.03 | `globals.sql` — содержит роли `analyst_ivanova` и `app_backend`. | Подтверждено | [Отчёт](../reports/lab_03/lab_03_kolotushkin.md), [доказательства](../reports/lab_03/evidence/INDEX.md) |
| 03.04 | `basebackup/` — папка создана, содержит подкаталог `base/` и файлы WAL. | Подтверждено | [Отчёт](../reports/lab_03/lab_03_kolotushkin.md), [доказательства](../reports/lab_03/evidence/INDEX.md) |
| 03.05 | `pg_stat_archiver.failed_count = 0` — архивирование работает. | Подтверждено | [Отчёт](../reports/lab_03/lab_03_kolotushkin.md), [доказательства](../reports/lab_03/evidence/INDEX.md) |
| 03.06 | `backup_policy.md` — регламент заполнен. | Подтверждено | [Отчёт](../reports/lab_03/lab_03_kolotushkin.md), [доказательства](../reports/lab_03/evidence/INDEX.md) |
| 04.01 | `order_items` восстановлена выборочно из дампа: COUNT(*) = 4. | Подтверждено | [Отчёт](../reports/lab_04/lab_04_kolotushkin.md), [доказательства](../reports/lab_04/evidence/INDEX.md) |
| 04.02 | `eshop_restore_test` создана, полное восстановление выполнено, данные совпадают. | Подтверждено | [Отчёт](../reports/lab_04/lab_04_kolotushkin.md), [доказательства](../reports/lab_04/evidence/INDEX.md) |
| 04.03 | `eshop` возвращена в исходное состояние (3 заказа, 4 позиции, PK/FK на месте). | Подтверждено | [Отчёт](../reports/lab_04/lab_04_kolotushkin.md), [доказательства](../reports/lab_04/evidence/INDEX.md) |
| 04.04 | `failover_runbook.md` создан: контактная таблица заполнена, разделы «шаги аналитика» содержат чек-листы. | Частично | [Отчёт](../reports/lab_04/lab_04_kolotushkin.md), [доказательства](../reports/lab_04/evidence/INDEX.md); технический runbook готов, контакты не предоставлены |
| 04.05 | Контрольные вопросы (4.2) разобраны письменно в разделе «Вопросы аналитика к DBA». | Подтверждено | [Отчёт](../reports/lab_04/lab_04_kolotushkin.md), [доказательства](../reports/lab_04/evidence/INDEX.md) |
| 04.06 | Таблица сценариев (часть 5) заполнена. | Подтверждено | [Отчёт](../reports/lab_04/lab_04_kolotushkin.md), [доказательства](../reports/lab_04/evidence/INDEX.md) |
| 05.01 | Блокировка смоделирована: запрос из 1.3 показал `blocker_pid` в состоянии `idle in transaction`. | Подтверждено | [Отчёт](../reports/lab_05/lab_05_kolotushkin.md), [доказательства](../reports/lab_05/evidence/INDEX.md) |
| 05.02 | Показано, что `pg_cancel_backend` на блокировщике **не** снимает блокировку, и объяснено почему. | Подтверждено | [Отчёт](../reports/lab_05/lab_05_kolotushkin.md), [доказательства](../reports/lab_05/evidence/INDEX.md) |
| 05.03 | Блокировка снята через `ROLLBACK` или `pg_terminate_backend`. | Подтверждено | [Отчёт](../reports/lab_05/lab_05_kolotushkin.md), [доказательства](../reports/lab_05/evidence/INDEX.md) |
| 05.04 | Мёртвые строки созданы и убраны `VACUUM ANALYZE products`; размеры до и после `VACUUM` и `VACUUM FULL` записаны и объяснены. | Подтверждено | [Отчёт](../reports/lab_05/lab_05_kolotushkin.md), [доказательства](../reports/lab_05/evidence/INDEX.md) |
| 05.05 | `log_min_duration_statement = 500ms` применён; медленный запрос найден в логе. | Подтверждено | [Отчёт](../reports/lab_05/lab_05_kolotushkin.md), [доказательства](../reports/lab_05/evidence/INDEX.md) |
| 05.06 | `db_health_report.md` заполнен числами. | Подтверждено | [Отчёт](../reports/lab_05/lab_05_kolotushkin.md), [доказательства](../reports/lab_05/evidence/INDEX.md) |
| 06.01 | `pg_stat_statements` подключён: `SELECT count(*) FROM pg_stat_statements` выполняется без ошибки. | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 06.02 | Файл отчёта `lab06_report.md` создан; все таблицы и ответы перенесены в него. | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 06.03 | Таблица топ-запросов (п. 1.3) заполнена, включая `страниц / calls`. | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 06.04 | Для запросов Q1–Q3 определено, какие читают таблицы целиком (п. 1.4). | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 06.05 | `EXPLAIN ANALYZE` выполнен до и после создания индексов; таблица сравнения (п. 2.4) заполнена. | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 06.06 | Итоговый анализ проблемного запроса (часть 4) оформлен. | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 06.07 | Значение `log_min_duration_statement` возвращено к исходному (если выполнялась часть 3). | Подтверждено | [Отчёт](../reports/lab_06/lab_06_kolotushkin.md), [доказательства](../reports/lab_06/evidence/INDEX.md) |
| 07.01 | Заданный SQL распределения и VACUUM выполнены; все пять эталонных чисел совпали | Подтверждено | [Исходный вывод](../reports/lab_07/evidence/02_distribution.txt) |
| 07.02 | Частичный индекс `idx_orders_active` создан; его размер сравнён с полным; `EXPLAIN` для `'pending'` показывает `Bitmap Index Scan` или `Index Scan` по `idx_orders_active`. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.03 | `idx_orders_status_created` создан; планы до и после сравнены по Buffers; объяснено правило порядка столбцов. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.04 | `idx_order_items_product` создан через `CONCURRENTLY`, `indisvalid = true`; планы до и после сравнены. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.05 | Показано, что `idx_customers_email_lower` используется только для `LOWER(email) = …`. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.06 | `autovacuum_vacuum_scale_factor = 0.01` выставлен на `orders`; показан рост `autovacuum_count` после превышения нового порога. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.07 | PgBouncer запущен на порту 6432; `SELECT count(*)` через 6432 работает. | Адаптация | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md); отдельный порт 6433 вместо занятого 6432 |
| 07.08 | `SHOW POOLS` показывает пул `eshop` с `cl_active > 0`. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.09 | Таблица из 3.6 заполнена; через PgBouncer backend-процессов ≤ 15. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 07.10 | `pgbouncer_justification.md` создан с измеренными числами. | Подтверждено | [Отчёт](../reports/lab_07/lab_07_kolotushkin.md), [доказательства](../reports/lab_07/evidence/INDEX.md) |
| 08.01 | `pgaudit` установлен; строки с `AUDIT` появляются в логе после INSERT/DDL. | Подтверждено | [Отчёт](../reports/lab_08/lab_08_kolotushkin.md), [доказательства](../reports/lab_08/evidence/INDEX.md) |
| 08.02 | `ssl = on`; `pg_stat_ssl` показывает `ssl = true` для текущего соединения. | Подтверждено | [Отчёт](../reports/lab_08/lab_08_kolotushkin.md), [доказательства](../reports/lab_08/evidence/INDEX.md) |
| 08.03 | `pgcrypto` установлен; `phone_encrypted` заполнен зашифрованными значениями. | Подтверждено | [Отчёт](../reports/lab_08/lab_08_kolotushkin.md), [доказательства](../reports/lab_08/evidence/INDEX.md) |
| 08.04 | Расшифровка работает: `pgp_sym_decrypt` возвращает исходный телефон. | Подтверждено | [Отчёт](../reports/lab_08/lab_08_kolotushkin.md), [доказательства](../reports/lab_08/evidence/INDEX.md) |
| 08.05 | `ib_checklist.md` заполнен. | Подтверждено | [Отчёт](../reports/lab_08/lab_08_kolotushkin.md), [доказательства](../reports/lab_08/evidence/INDEX.md) |
| 09.01 | `flyway.toml` создан с `cleanDisabled = true`. | Подтверждено | [Отчёт](../reports/lab_09/lab_09_kolotushkin.md), [доказательства](../reports/lab_09/evidence/INDEX.md) |
| 09.02 | `flyway baseline` выполнен; `flyway_schema_history` содержит запись. | Подтверждено | [Отчёт](../reports/lab_09/lab_09_kolotushkin.md), [доказательства](../reports/lab_09/evidence/INDEX.md) |
| 09.03 | V002 и V003 применены; `flyway info` показывает Success для обоих. | Подтверждено | [Отчёт](../reports/lab_09/lab_09_kolotushkin.md), [доказательства](../reports/lab_09/evidence/INDEX.md) |
| 09.04 | `R__orders_summary_view` создан; view `orders_summary` существует. | Подтверждено | [Отчёт](../reports/lab_09/lab_09_kolotushkin.md), [доказательства](../reports/lab_09/evidence/INDEX.md) |
| 09.05 | `flyway validate` выявляет изменённый файл (checksum mismatch). | Подтверждено | [Отчёт](../reports/lab_09/lab_09_kolotushkin.md), [доказательства](../reports/lab_09/evidence/INDEX.md) |
| 09.06 | `migration_plan_V003.md` и runbook заполнены. | Частично | [Отчёт](../reports/lab_09/lab_09_kolotushkin.md), [доказательства](../reports/lab_09/evidence/INDEX.md); конкретная цель и репетиция готовы, будущее окно/оператор/DBA-review отсутствуют |
| 10.01 | V006–V008 (исправление, ADD NOT NULL, RENAME COLUMN) — applied, Success; V005 отозвана. | Подтверждено | [Отчёт](../reports/lab_10/lab_10_kolotushkin.md), [доказательства](../reports/lab_10/evidence/INDEX.md) |
| 10.02 | `idx_orders_total_amount` создан CONCURRENTLY; `indisvalid = true`. | Подтверждено | [Отчёт](../reports/lab_10/lab_10_kolotushkin.md), [доказательства](../reports/lab_10/evidence/INDEX.md) |
| 10.03 | `vacuumdb --full` выполнен; `reindexdb --concurrently` выполнен. | Подтверждено | [Отчёт](../reports/lab_10/lab_10_kolotushkin.md), [доказательства](../reports/lab_10/evidence/INDEX.md) |
| 10.04 | `flyway info` — все актуальные миграции Applied/Success; failed-записей нет. | Подтверждено | [Отчёт](../reports/lab_10/lab_10_kolotushkin.md), [доказательства](../reports/lab_10/evidence/INDEX.md) |
| 10.05 | `eshop_project_report.md` — все разделы заполнены. | Подтверждено | [Отчёт](../reports/lab_10/lab_10_kolotushkin.md), [доказательства](../reports/lab_10/evidence/INDEX.md) |
| 10.06 | Устная защита: ответы на 3 вопроса преподавателя. | Внешний этап | Устная защита не проводилась; [23ответа для подготовки](../defense_answers.md) |

## Самостоятельные задания и артефакты

| № | Где решение |
|---|---|
| 01 | ERD, типы/ключи/кардинальности в отчёте; DBeaver screenshots и полные 11 хешей послеGUIrestore |
| 02 | Ролевая схема, RLS активных orders, access_matrix;18 положительныхSIU и 6 отрицательныхDELETE |
| 03 | Разбор date/find/30 дней в backup_policy, реальный запуск scripts/backup_eshop.sh; процедура проверки дампа |
| 04 | Runbook,4 письменных ответа, таблица сценариев/RTO; pending-drill с зависимыми позициями и хешами |
| 05 | Числовой health report, пороги,4 состоянияVACUUM, блокировки/отмена, подсчёт всех логов поSHA |
| 06 | lab06_report:5 вызововQ1–Q3, страницы/calls, планы, наиболее медленныйQ1 и эквивалентность; разбросQ3 и контролируемые гипотезы;64kB: Hash Join Batches=1; отдельно Q1 HashAggregate Batches=5 |
| 07 | LOWER(products.name), session/transaction/statement, реальные 3 нагрузки и autovacuum; обратный составной индекс опционален |
| 08 | SELECT аналитика в OBJECTAUDIT, заполненный ib_checklist, категория данных и меры/компрометация ключа |
| 09 | V004 и отдельный plan, ALTERX-ошибка в отдельной БД, фактическая история послеrollback; имя с двойным подчёркиванием |
| 10 | Финальная схема/история,9 разделов проекта, forwardfix и ограничения zero-downtime; ответы к защите |

## Сдача

По docs/exam.md публикуются корневой eshop_project_report.md, reports и migrations в персональном публичном репозитории; в LMS отправляется ссылка. По student-work/INSTRUCTIONS.md лабораторные размещаются в student-work/labs/Pи 41/ в согласованной ветке группы и MR. В пакете предусмотрены навигационные файлы группы, ссылающиеся на полные отчёты. ZIP — передача материалов пользователю, не заявка о выполненной внешней сдаче.
