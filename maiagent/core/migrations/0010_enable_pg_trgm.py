"""
Migration 說明: 啟用 PostgreSQL pg_trgm extension，支援 Trigram 全文搜尋
"""

from django.db import migrations


class Migration(migrations.Migration):
    """
    啟用 PostgreSQL pg_trgm extension
    """

    dependencies = [
        ("core", "0009_grouppost"),
    ]

    operations = [
        migrations.RunSQL(
            sql="CREATE EXTENSION IF NOT EXISTS pg_trgm;",
            reverse_sql="DROP EXTENSION IF EXISTS pg_trgm;",
        ),
    ]
