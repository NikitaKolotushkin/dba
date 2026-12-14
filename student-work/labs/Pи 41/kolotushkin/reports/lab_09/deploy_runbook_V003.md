# Runbook деплоя V003

**Колотушкин Никита Алексеевич, ПИ 4-1.** Проверка 11.12.2026.

Контур: только k_v003_target/public,127.0.0.1:55433. Это подготовленная будущая учебная цель; основной eshop уже прошёл V003–V008. Не применять target003 к основной базе и не редактировать её историю.

1. Получить согласованное окно/оператора и DBA-review; они не предоставлены. Зафиксировать начало, время Europe/Moscow, SHA релиза и backup.
2. Из корня пакета загрузить FLYWAY_PASSWORD только в локальную среду. Проверить порт/имя/схему, существующую BASELINE1+V002 и отсутствие объектовV003.
3. Выполнить команду ниже, затем аналогичную info. Убедиться, что ожидается толькоV003.
4. Проверить свежую копию, отсутствие долгих транзакций/блокировок. При изменении данных после подготовленной копии сделать новую копию перед запуском.
5. Выполнить migrate. Сохранить stdout/stderr/exit. lock_timeout3s/statement_timeout90s включены в JDBC-конфиг.
6. При 55P03/57014 остановиться, проверить rollback схемы/истории, устранить причину. Не повторять циклически без диагностики и не запускать clean/repair вместо неё.
7. При успехе выполнить validate/info и SQL-проверки плана:2 кода, FK и nullableinteger, counts200000, обычная INSERT безpromo сROLLBACK. Не заменять сравнение данных только статусомFlyway.
8. Решение о дальнейшей работе принять после предметного smoke-теста. Для успешного дефектного релиза выпускать новуюV или согласовать restore; автоматического undo нет.
9. Зафиксировать длительность, результат, фактическое RPO/потери, журналы и коммуникацию. Уведомления и внешнее размещение в этом опыте не выполнялись.

~~~text
flyway -configFiles=reports/lab_09/flyway_V003_plan.toml -ignoreMigrationPatterns=*:pending validate
flyway -configFiles=reports/lab_09/flyway_V003_plan.toml info
flyway -configFiles=reports/lab_09/flyway_V003_plan.toml migrate
flyway -configFiles=reports/lab_09/flyway_V003_plan.toml validate
~~~

Репетиция выполнена на k_v003_trial: [успех](evidence/rehearsal/trial_success.txt), [SQL](evidence/rehearsal/trial_sql.txt), [отказ по блокировке](evidence/rehearsal/trial_blocked_expected.txt). Будущее окно и оператор не выдумывались.
