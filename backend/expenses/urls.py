
from django.urls import path

from .views import (
    expense_list,
    expense_detail,
    notification_list,
    notification_read,
    expense_analytics,
    savings_goal_list,
    savings_goal_detail,
)

urlpatterns = [
    # Expense URLs
    path('', expense_list, name='expense-list'),
    path('<int:pk>/', expense_detail, name='expense-detail'),

    # Notification URLs
    path('notifications/', notification_list, name='notification-list'),
    path(
        'notifications/<int:pk>/read/',
        notification_read,
        name='notification-read'
    ),

    # Expense Analytics
    path('analytics/', expense_analytics, name='expense-analytics'),

    # Savings Goal URLs
    path('savings-goals/', savings_goal_list, name='savings-goal-list'),
    path(
        'savings-goals/<int:pk>/',
        savings_goal_detail,
        name='savings-goal-detail'
    ),
]
