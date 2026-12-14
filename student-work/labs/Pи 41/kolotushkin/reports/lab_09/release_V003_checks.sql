SELECT code,discount_pct,valid_until,is_active FROM promo_codes ORDER BY code;
SELECT count(*) AS incorrect_codes FROM promo_codes WHERE NOT ((code='WELCOME10' AND discount_pct=10 AND valid_until=DATE '2025-12-31' AND is_active) OR (code='SALE20' AND discount_pct=20 AND valid_until=DATE '2024-10-01' AND is_active));
SELECT data_type,is_nullable FROM information_schema.columns WHERE table_schema='public' AND table_name='orders' AND column_name='promo_code_id';
SELECT conname,convalidated,pg_get_constraintdef(oid) FROM pg_constraint WHERE conrelid='public.orders'::regclass AND contype='f' AND confrelid='public.promo_codes'::regclass;
SELECT version,script,success FROM flyway_schema_history WHERE version::integer=3;
SELECT count(*) AS orders_count FROM orders;
