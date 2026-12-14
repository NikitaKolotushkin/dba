#!/bin/bash
set -euo pipefail
# Run with Git Bash. Credentials come from a private environment.
: "${DBA_BACKUP_DIR:?Set dedicated backup directory}"
: "${DBA_PG_BIN:?Set PostgreSQL 18 bin directory}"
: "${PGPASSWORD:?Load local password without printing it}"
export PATH="$DBA_PG_BIN:$PATH"
BACKUP_DIR="$DBA_BACKUP_DIR"
DB="eshop"
RETAIN_DAYS=14
mkdir -p "$BACKUP_DIR"
cd "$BACKUP_DIR"
test "$(pwd -P)" = "$DBA_BACKUP_DIR_REAL"
DATE=$(date +%Y%m%d_%H%M%S)
DEST="$BACKUP_DIR/eshop_${DATE}.dump"
pg_dump -w -h 127.0.0.1 -p 55433 -U postgres -Fc "$DB" -f "$DEST"
pg_restore --list "$DEST" > "$DEST.toc.txt"
test -s "$DEST"
find "$BACKUP_DIR" -maxdepth 1 -type f -name "eshop_*.dump" -mtime +$RETAIN_DAYS -print -delete
echo "Готово: $DEST"
