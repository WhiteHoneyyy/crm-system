from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("crm", "0001_initial"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.DeleteModel(name="Customer"),
                migrations.DeleteModel(name="Lead"),
                migrations.DeleteModel(name="Contract"),
                migrations.DeleteModel(name="Advertisement"),
                migrations.DeleteModel(name="Product"),
            ],
        ),
    ]
