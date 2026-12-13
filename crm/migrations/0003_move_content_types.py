from django.db import migrations


MODEL_APPLICATIONS = {
    "product": "products",
    "advertisement": "advertisements",
    "lead": "leads",
    "contract": "contracts",
    "customer": "customers",
}


def move_content_types(apps, schema_editor):
    content_type = apps.get_model("contenttypes", "ContentType")
    alias = schema_editor.connection.alias
    records = content_type.objects.using(alias)

    for model, application in MODEL_APPLICATIONS.items():
        old = records.filter(app_label="crm", model=model).first()

        if old is None:
            continue

        if records.filter(
            app_label=application, model=model
        ).exists():
            raise RuntimeError(
                f"Conflicting content type: {application}.{model}"
            )

        records.filter(pk=old.pk).update(app_label=application)


def restore_content_types(apps, schema_editor):
    content_type = apps.get_model("contenttypes", "ContentType")
    alias = schema_editor.connection.alias
    records = content_type.objects.using(alias)

    for model, application in MODEL_APPLICATIONS.items():
        records.filter(
            app_label=application,
            model=model,
        ).update(app_label="crm")


class Migration(migrations.Migration):

    dependencies = [
        ("crm", "0002_move_models"),
        ("contenttypes", "0002_remove_content_type_name"),
        ("products", "0001_initial"),
        ("advertisements", "0001_initial"),
        ("leads", "0001_initial"),
        ("contracts", "0001_initial"),
        ("customers", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            move_content_types,
            restore_content_types,
        ),
    ]
