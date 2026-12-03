
from rest_framework import serializers
from .models import Expense, Notification, SavingsGoal


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at']


class SavingsGoalSerializer(serializers.ModelSerializer):
    progress = serializers.SerializerMethodField()

    class Meta:
        model = SavingsGoal
        fields = '__all__'
        read_only_fields = ['id', 'user', 'created_at', 'progress']

    def get_progress(self, obj):
        if obj.target_amount == 0:
            return 0

        return min(
            100,
            round(
                float(obj.current_amount / obj.target_amount) * 100,
                2
            )
        )
