from django.contrib import admin

from djangoprojectapp.dj_models.customer_group import CustomerGroup, CustomerGroupAdmin

admin.site.register(CustomerGroup, CustomerGroupAdmin)
