# Диаграммы учебного стенда

Колотушкин Никита Алексеевич, ПИ 4-1.

## reports/lab_01/chinook_erd.mermaid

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

## reports/lab_02/eshop_initial.mermaid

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

## reports/lab_02/roles.mermaid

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

## reports/lab_10/eshop_final.mermaid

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

