# Generated manually to add image_url field

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0001_initial'),
    ]

    operations = [
        migrations.RunSQL(
            sql='ALTER TABLE app_blogpost ADD COLUMN image_url varchar(200) NULL;',
            reverse_sql='ALTER TABLE app_blogpost DROP COLUMN image_url;',
        ),
    ]

