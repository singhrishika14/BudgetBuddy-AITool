from django.contrib import admin
from .models import Expense, Notification, SavingsGoal

admin.site.register(Expense)
admin.site.register(Notification)
admin.site.register(SavingsGoal)

