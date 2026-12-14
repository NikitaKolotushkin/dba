# Индексы и autovacuum: измерения

**Колотушкин Никита Алексеевич, ПИ 4-1.**

Исходные 20000/1000/200000/600000 строк сохранены. Перед опытом удалён дополнительный status-индекс из №6, но четыре обязательных индекса №6 оставлены. Распределение статусов получено заданным UPDATE/setseed(0.42); после него VACUUM ANALYZE. [Фактические counts](evidence/02_distribution.txt) сохранены. Все пять чисел точно совпали с эталоном: delivered170033,cancelled10098,shipped10036,processing5911,pending3922; повторное перераспределение не требовалось.

## Полный и частичный индексы

| Вариант | Узел/индекс | Execution Time, ms | Буферы |
| --- | --- | --- | --- |
| Без status-индекса | Parallel Seq Scan on orders | 74.245 | Buffers: shared hit=3717 |
| Полный B-tree | Bitmap Heap Scan on orders; Bitmap Index Scan on idx_orders_status | 11.873 | Buffers: shared hit=1644 read=6 |
| Частичный | Bitmap Heap Scan on orders; Bitmap Index Scan on idx_orders_active | 8.921 | Buffers: shared hit=1644 read=5 |
| delivered, частичный не подходит | Seq Scan on orders | 89.189 | Buffers: shared hit=3717 |

Полный status: 1433600 B; частичный: 90112 B; отношение 15.91×. Ускорение B-tree относительно отсутствия status-индекса: 6.25× по этим двум запускам. Предикат pending логически входит в условие частичного индекса, delivered — нет. Для неизвестного параметра в generic plan это доказательство может не сработать.

## Составной, FK и функциональный индексы

| Опыт | План | ms | Буферы |
| --- | --- | --- | --- |
| Одностолбцовые индексы | Bitmap Heap Scan on orders; Bitmap Index Scan on idx_orders_active; Bitmap Index Scan on idx_orders_created_at | 7.562 | Buffers: shared hit=194 |
| (status,created_at) | Index Scan using idx_orders_status_created on orders | 1.008 | Buffers: shared hit=147 read=4 |
| product_id без индекса | Parallel Seq Scan on order_items | 1558.693 | Buffers: shared hit=5000 |
| product_id с CONCURRENTLY | Bitmap Heap Scan on order_items; Bitmap Index Scan on idx_order_items_product | 4.507 | Buffers: shared hit=572 |
| LOWER(email) до | Seq Scan on customers | 46.278 | Buffers: shared hit=217 |
| LOWER(email) после | Index Scan using idx_customers_email_lower on customers | 0.183 | Buffers: shared hit=1 read=2 |
| email с другим регистром | Index Scan using customers_email_key on customers | 1.024 | Buffers: shared hit=2 |

Равенство status стоит перед диапазоном created_at. idx_order_items_product построен CONCURRENTLY вне транзакции, indisvalid/indisready проверены. LOWER(email) требует индекса по тому же выражению; обычный email с заглавными буквами вернул 0 строк. Неиспользуемые неконстрейнтные индексы проверены отдельным запросом с исключением UNIQUE и pg_constraint. Нулевой счётчик за учебный интервал не является командой удалить индекс.

Самостоятельный LOWER(products.name) проверен с enable_seqscan=off и последующим RESET. ICU ru обеспечивает нижний регистр кириллицы; это проверено результатом по товару 42. Индекс по исходному name не хранит lower(name), поэтому не заменяет индекс по выражению. Обратный порядок составного индекса — опциональный опыт, не выполнялся.

## Три состояния autovacuum

| Состояние | n_dead_tup | autovacuum_count | Порог 20% | Порог 1% |
| --- | --- | --- | --- | --- |
| Исходное состояние | 0 | 1 | 40050 | 2050 |
| После 1000 обновлений и 2 минут | 1000 | 1 | 40050 | 2050 |
| После ещё 4000, настроенный порог | 0 | 2 | 40050 | 2050 |

Ручной VACUUM увеличивает vacuum_count, а не autovacuum_count. При 1000 обновлений порог около 40050 не достигнут; после настройки 0.01/0.005 и ещё 4000 достигнут порог около 2050, фактически вырос фоновый счётчик. Обе выборки сделаны после ожидания, а не заполнены ожидаемыми числами. Затем выполнены ручные VACUUM ANALYZE и vacuumdb --analyze --verbose.
