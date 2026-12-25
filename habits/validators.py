from rest_framework import serializers
from django.utils import timezone


class ExclusiveRewardValidator:
    """Исключает одновременный выбор связанной привычки и вознаграждения."""
    message = 'Нельзя одновременно указывать связанную привычку и вознаграждение.'

    def __call__(self, attrs):
        if attrs.get('related_habit') and attrs.get('award'):
            raise serializers.ValidationError(self.message)


class ExecutionTimeValidator:
    """Время выполнения должно быть не больше 120 секунд."""
    message = 'Время выполнения должно быть в диапазоне от 1 до 120 секунд.'

    def __init__(self, max_seconds=120):
        self.max_seconds = max_seconds

    def __call__(self, value):
        if 1 > value or value > self.max_seconds:
            raise serializers.ValidationError(self.message)


class TimeValidator:

    message = "Время должно быть в будущем."

    def __call__(self, value):
        if value <= timezone.now():
            raise serializers.ValidationError(self.message)

class PleasantHabitOnlyValidator:
    """В связанные привычки могут попадать только приятные привычки."""
    message = 'В связанные привычки могут попадать только привычки с признаком приятной привычки.'

    def __call__(self, value):
        # value — объект Habit или None
        if value is not None and not value.pleasant_beneficial_habit:
            raise serializers.ValidationError(self.message)


class PleasantHabitConstraintsValidator:
    """У приятной привычки не может быть вознаграждения или связанной привычки."""
    message = 'У приятной привычки не может быть вознаграждения или связанной привычки.'

    def __call__(self, attrs):
        if attrs.get('pleasant_beneficial_habit') and (
            attrs.get('related_habit') or attrs.get('award')
        ):
            raise serializers.ValidationError(self.message)


class MinimumFrequencyValidator:
    """Нельзя выполнять привычку реже, чем 1 раз в 7 дней."""
    message = 'Нельзя выполнять привычку реже, чем 1 раз в 7 дней.'

    def __init__(self, max_days=7):
        self.max_days = max_days

    def __call__(self, value):
        if 0 > value or value > self.max_days:
            raise serializers.ValidationError(self.message)
