# Проверки в DBeaver

**Колотушкин Никита Алексеевич, ПИ 4-1.** Действия выполнены 10–11.12.2026.

Использована отдельная рабочая область DBeaver 26.2.5 и новый сервер 127.0.0.1:55433. Скриншоты отражают выполненные действия.

| Действие | Доказательство |
|---|---|
| Native backup Chinook, Plain SQL | [Настройки](../reports/lab_01/evidence/gui_01_dump_settings.jpg), [завершение](../reports/lab_01/evidence/gui_02_dump_completed.jpg) |
| Проверка GUI-дампа до удаления | [SHA и все 11 таблиц](../reports/lab_01/evidence/gui_before.json), [изолированный restore](../reports/lab_01/evidence/gui_dump_precheck.txt) |
| DROP DATABASE chinook в GUI, только порт 55433 | [Preview SQL](../reports/lab_01/evidence/gui_03_drop_preview.jpg), [отсутствие базы](../reports/lab_01/evidence/gui_04_absent.txt), [дерево](../reports/lab_01/evidence/gui_05_absent_tree.jpg) |
| Создание пустой базы в GUI | [Создание](../reports/lab_01/evidence/gui_06_create_receiver.jpg), [0таблиц](../reports/lab_01/evidence/gui_07_empty_receiver.txt) |
| Tools → Execute script: native psql | [Окончание](../reports/lab_01/evidence/gui_09_restore_completed.jpg), [11 одинаковых хешей](../reports/lab_01/evidence/gui_after.json), [ограничения](../reports/lab_01/evidence/gui_10_restored_catalog.txt) |
| ERD Chinook | [DBeaver,11таблиц](../reports/lab_01/evidence/gui_11_erd.jpg), [точные поля Mermaid](../reports/lab_01/chinook_erd.mermaid) |
| version(), current_database(), inet_server_port() | [PostgreSQL18.7, eshop_restore_test,55433](../reports/lab_01/evidence/gui_12_version.jpg) |
| ERD ранней eshop | [6таблиц после №2](../reports/lab_02/evidence/gui_initial_erd.jpg): eshop_restore_test, включая audit_log/price_history |
| Реальное приложение через PgBouncer | [app_backend / eshop /9833/ backend_tls=true](../reports/lab_07/evidence/gui_pool_tls.jpg), профиль 127.0.0.1:6433 |

Plain SQL восстановлен через Execute script, запускающий psql. Пункт Restore/pg_restore предназначен для архивных форматов. Нативный клиент — PostgreSQL18. На снимке version() выбрана ранняя восстановленная eshop_restore_test: это не снимок Chinook. Все 11 таблиц Chinook отдельно сверены после GUI-цикла.

Поле backend_tls на пулерном скриншоте подтверждает TLS между PgBouncer и PostgreSQL. Шифрование frontend до PgBouncer этим полем не измеряется.
