from django.db import models
from django.contrib import admin


class CustomerGroup(models.Model):
    code = models.CharField(max_length=50, unique=True, blank=True, null=True)
    name = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name = "Customer Group"
        verbose_name_plural = "Customer Group"
        db_table = "customer group"

    def __str__(self):
        return self.name


class CustomerGroupAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name"
    )
