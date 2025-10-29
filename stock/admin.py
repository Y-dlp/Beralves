from django.contrib import admin
from . import models


class ExpenseModelAdmin(admin.ModelAdmin):
    list_display = ['description', 'date', 'value']


class GoodModelAdmin(admin.ModelAdmin):
    search_fields = ['name']


class IncomingModelAdmin(admin.ModelAdmin):
    list_display = ['date', 'good', 'purchase', 'quantity', 'sell_price']
    list_filter = ['date']


admin.site.register(models.Conf)
admin.site.register(models.Good, GoodModelAdmin)
admin.site.register(models.incoming, IncomingModelAdmin)
admin.site.register(models.Expense, ExpenseModelAdmin)