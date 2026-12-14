# Лабораторная работа 01. Chinook: сохранение, удаление, восстановление

**Колотушкин Никита Алексеевич, ПИ 4-1.** Опыты: 10–11.12.2026. Финальная проверка: 11.12.2026.

[Задание преподавателя](../../source/labs/lab_01/lab_01.md) · [Протоколы и артефакты](evidence/INDEX.md)

## Проверяемый результат

Отдельный PostgreSQL 18.7 работает на 127.0.0.1:55433. Он создан с UTF-8 и ICU ru: это позволяет LOWER корректно обрабатывать кириллицу в №7. Службы и базы других пользователей в экспериментах не участвовали. Дистрибутив и версия сервера зафиксированы в [начальной проверке](../../verification/initial_server.txt).

Выполнен приложенный chiknook.sql. Имя файла с опечаткой сохранено как в исходниках. Созданы все 11 таблиц Chinook. Команда psql \c выполнялась клиентом psql; в SQL-редактор DBeaver её переносить нельзя.

## Цикл сохранности

[Состояние до копии](evidence/02_before.txt) → [plain dump](chinook_backup.sql) → [DROP](evidence/04_drop.log) → [пустая база](evidence/05_empty.log) → [restore](evidence/06_restore.log) → [проверка после](evidence/07_after.txt). Дополнительно сохранён [реальный DDL](chinook_ddl.sql). Проверки GUI вынесены в [единый GUI-протокол](../../verification/GUI.md); только выполненные действия отмечаются там как подтверждённые.

## Схема и самостоятельная часть

~~~mermaid
erDiagram
    album {
        integer album_id PK "integer; NOT NULL"
        character_varying title "character varying(160); NOT NULL"
        integer artist_id FK "integer; NOT NULL"
    }
    artist {
        integer artist_id PK "integer; NOT NULL"
        character_varying name "character varying(120); NULL allowed"
    }
    customer {
        integer customer_id PK "integer; NOT NULL"
        character_varying first_name "character varying(40); NOT NULL"
        character_varying last_name "character varying(20); NOT NULL"
        character_varying company "character varying(80); NULL allowed"
        character_varying address "character varying(70); NULL allowed"
        character_varying city "character varying(40); NULL allowed"
        character_varying state "character varying(40); NULL allowed"
        character_varying country "character varying(40); NULL allowed"
        character_varying postal_code "character varying(10); NULL allowed"
        character_varying phone "character varying(24); NULL allowed"
        character_varying fax "character varying(24); NULL allowed"
        character_varying email "character varying(60); NOT NULL"
        integer support_rep_id FK "integer; NULL allowed"
    }
    employee {
        integer employee_id PK "integer; NOT NULL"
        character_varying last_name "character varying(20); NOT NULL"
        character_varying first_name "character varying(20); NOT NULL"
        character_varying title "character varying(30); NULL allowed"
        integer reports_to FK "integer; NULL allowed"
        timestamp_without_time_zone birth_date "timestamp without time zone; NULL allowed"
        timestamp_without_time_zone hire_date "timestamp without time zone; NULL allowed"
        character_varying address "character varying(70); NULL allowed"
        character_varying city "character varying(40); NULL allowed"
        character_varying state "character varying(40); NULL allowed"
        character_varying country "character varying(40); NULL allowed"
        character_varying postal_code "character varying(10); NULL allowed"
        character_varying phone "character varying(24); NULL allowed"
        character_varying fax "character varying(24); NULL allowed"
        character_varying email "character varying(60); NULL allowed"
    }
    genre {
        integer genre_id PK "integer; NOT NULL"
        character_varying name "character varying(120); NULL allowed"
    }
    invoice {
        integer invoice_id PK "integer; NOT NULL"
        integer customer_id FK "integer; NOT NULL"
        timestamp_without_time_zone invoice_date "timestamp without time zone; NOT NULL"
        character_varying billing_address "character varying(70); NULL allowed"
        character_varying billing_city "character varying(40); NULL allowed"
        character_varying billing_state "character varying(40); NULL allowed"
        character_varying billing_country "character varying(40); NULL allowed"
        character_varying billing_postal_code "character varying(10); NULL allowed"
        numeric total "numeric(10,2); NOT NULL"
    }
    invoice_line {
        integer invoice_line_id PK "integer; NOT NULL"
        integer invoice_id FK "integer; NOT NULL"
        integer track_id FK "integer; NOT NULL"
        numeric unit_price "numeric(10,2); NOT NULL"
        integer quantity "integer; NOT NULL"
    }
    media_type {
        integer media_type_id PK "integer; NOT NULL"
        character_varying name "character varying(120); NULL allowed"
    }
    playlist {
        integer playlist_id PK "integer; NOT NULL"
        character_varying name "character varying(120); NULL allowed"
    }
    playlist_track {
        integer playlist_id PK,FK "integer; NOT NULL"
        integer track_id PK,FK "integer; NOT NULL"
    }
    track {
        integer track_id PK "integer; NOT NULL"
        character_varying name "character varying(200); NOT NULL"
        integer album_id FK "integer; NULL allowed"
        integer media_type_id FK "integer; NOT NULL"
        integer genre_id FK "integer; NULL allowed"
        character_varying composer "character varying(220); NULL allowed"
        integer milliseconds "integer; NOT NULL"
        integer bytes "integer; NULL allowed"
        numeric unit_price "numeric(10,2); NOT NULL"
    }
    artist ||--o{ album : "album_artist_id_fkey"
    employee |o--o{ customer : "customer_support_rep_id_fkey"
    employee |o--o{ employee : "employee_reports_to_fkey"
    customer ||--o{ invoice : "invoice_customer_id_fkey"
    invoice ||--o{ invoice_line : "invoice_line_invoice_id_fkey"
    track ||--o{ invoice_line : "invoice_line_track_id_fkey"
    playlist ||--o{ playlist_track : "playlist_track_playlist_id_fkey"
    track ||--o{ playlist_track : "playlist_track_track_id_fkey"
    album |o--o{ track : "track_album_id_fkey"
    genre |o--o{ track : "track_genre_id_fkey"
    media_type ||--o{ track : "track_media_type_id_fkey"
~~~


Точная структура получена из pg_attribute и pg_constraint, а не из упрощённого шаблона. У playlist_track составной PK: playlist_id + track_id; эта таблица реализует N:M между плейлистом и треком. artist → album и invoice → invoice_line — 1:N. Nullable FK не превращаются на диаграмме в обязательного родителя. Отсутствие дочерних строк разрешено, поэтому на стороне множества o{. Полный каталог с типами и nullability сохранён отдельно.

ERD помогает проверить полноту восстановления: число строк само по себе не подтверждает PK/FK и DEFAULT. Эти свойства сопоставляются с DDL и каталогом. Local Client должен использовать утилиты той же основной версии PostgreSQL, что сервер; plain SQL восстанавливается psql, custom — pg_restore.

Итог: логический dump восстанавливает объекты и данные в заранее созданную базу; это не физическая копия всего кластера. Устное знакомство и личный опыт не заполнялись вымышленными сведениями.

Диаграмма прошла mermaid.parse и фактический рендер: [SVG с масштабированием](chinook_erd.svg), [PNG](chinook_erd.png), [квитанция](../../verification/mermaid_render.json).
