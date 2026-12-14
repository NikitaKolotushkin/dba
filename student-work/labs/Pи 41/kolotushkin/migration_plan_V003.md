# Migration Plan: V003 — промокоды

**Колотушкин Никита Алексеевич, ПИ 4-1.** Проверка 11.12.2026.

## Цель и релиз

Создать promo_codes(code UNIQUE, discount_pct, valid_until,is_active), добавить nullable orders.promo_code_id с FK. Старые INSERT без промокода продолжают работать. Сама миграция не рассчитывает скидку. Предписанные даты кодов сохранены; на дату проверки они могут быть просрочены.

[SQL V003](reports/lab_09/release_V003/V003__create_promo_codes.sql). Релиз содержит только V002/V003, target=003; R__,V004–V008 туда не входят. [Конфиг](reports/lab_09/flyway_V003_plan.toml): k_v003_target/public,127.0.0.1:55433; cleanDisabled=true,validateOnMigrate=true,outOfOrder=false.

## Организационные поля

Будущее окно с часовым поясом, оператор запуска/остановки и DBA-review не предоставлены. ФИО студента не подставляется вместо утверждённого ответственного. План технически подготовлен и отрепетирован; будущий согласованный production-деплой не заявляется выполненным.

## Предусловия

1. Проверить current_database=k_v003_target, inet_server_port=55433, схему public; отказаться при отличии.
2. Подтвердить BASELINE1/V002, PendingV003; promo_codes и orders.promo_code_id ещё отсутствуют.
3. Проверить backup до релиза, доступное место, роли/права, зависимости и клиентов. [Копия](reports/lab_09/evidence/rehearsal/state.json) прочитана pg_restore:12352823 байта, SHA-256 a87d16c733c4d96af0024a1b1c04f82437929714162c0236738b524e72aa89ed.
4. Выполнить validate с явным ignoreMigrationPatterns=*:pending для известного Pending в Flyway10.22; затем info. Checksum mismatch не игнорируется.
5. Проверить согласованное окно и ответственного перед будущим запуском. Их отсутствие оставляет организационный этап открытым.

## Риски и лимиты

ALTER orders получает ACCESS EXCLUSIVE и ждёт активные транзакции. FK может проверять строки и блокировать связанные операции. JDBC options задают lock_timeout=3s и statement_timeout=90s; initSql проверяет реальные значения именно в соединении Flyway, connectRetries=0. Лимиты подтверждены [JDBC-логом](reports/lab_09/evidence/rehearsal/JDBC_limits.txt).

На k_v003_trial воспроизведён конфликт: через 3s получен 55P03, объекты и история V003 откатились. Отдельный statement_timeout200ms дал 57014. После снятия блокировки migrate и validate завершились успешно. Репетиция не меняла Pending будущей цели.

## Критерии успеха

V003 Success; два кода с заданными полями; orders.promo_code_id integer nullable; FK валиден; сохранены 200000 заказов; INSERT без промокода внутри BEGIN/ROLLBACK проходит. Коды UNIQUE; прикладные GRANT и доступность чтения новых таблиц проверяются до включения функции в приложении.

## При сбое

Остановить дальнейший rollout. Зафиксировать SQLSTATE, info и фактическую схему. При транзакционном rollback — устранить причину, подтвердить отсутствие частичных объектов/Failed и только затем повторить. При успешном DDL с дефектом — новая корректирующая V-миграция либо согласованный полный restore схемы, данных и истории. Удаление promo_code_id теряет назначенные коды; DROP+repair не является откатом.

## MR-чек-лист

- [x] Имя, SQL, неизменность ранее применённой V002 проверены.
- [x] Отдельная репетиция послеV002 и проверки результата выполнены.
- [x] Блокировки, лимиты, backup, cleanDisabled, секреты и критерии успеха рассмотрены.
- [ ] Согласование DBA, окно и оператор: сведения отсутствуют.

[Пошаговый runbook](reports/lab_09/deploy_runbook_V003.md), [машинное состояние](reports/lab_09/evidence/rehearsal/state.json), [протоколы](reports/lab_09/evidence/INDEX.md).

## Конкретные SQL-критерии после V003

~~~sql
SELECT code,discount_pct,valid_until,is_active FROM promo_codes ORDER BY code;
SELECT count(*) AS incorrect_codes FROM promo_codes WHERE NOT ((code='WELCOME10' AND discount_pct=10 AND valid_until=DATE '2025-12-31' AND is_active) OR (code='SALE20' AND discount_pct=20 AND valid_until=DATE '2024-10-01' AND is_active));
SELECT data_type,is_nullable FROM information_schema.columns WHERE table_schema='public' AND table_name='orders' AND column_name='promo_code_id';
SELECT conname,convalidated,pg_get_constraintdef(oid) FROM pg_constraint WHERE conrelid='public.orders'::regclass AND contype='f' AND confrelid='public.promo_codes'::regclass;
SELECT version,script,success FROM flyway_schema_history WHERE version::integer=3;
SELECT count(*) AS orders_count FROM orders;
~~~

Ожидаются ровно две строки: SALE20/20.00/2024-10-01/true и WELCOME10/10.00/2025-12-31/true; incorrect_codes=0; integer/YES; один валидный FK promo_code_id→promo_codes(id); версия 003, V003__create_promo_codes.sql,success=true; orders_count=200000. Фиксированные даты не означают, что коды действуют сегодня. SQL проверен на k_v003_trial: [вывод](verification/review_V003_SQL_checks.txt).
