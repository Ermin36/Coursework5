from rest_framework import serializers

from .models import Habit
from .validators import (ExclusiveRewardValidator,
                         ExecutionTimeValidator,
                         PleasantHabitOnlyValidator,
                         PleasantHabitConstraintsValidator,
                         MinimumFrequencyValidator,
                         TimeValidator)


class HabitsSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    time = serializers.DateTimeField(validators=[TimeValidator()])
    execution_time = serializers.IntegerField(
        min_value=1,
        validators=[ExecutionTimeValidator()],
    )
    periodicity = serializers.IntegerField(
        min_value=1,
        validators=[MinimumFrequencyValidator()],
    )
    related_habit = serializers.PrimaryKeyRelatedField(
        queryset=Habit.objects.all(),
        required=False,
        allow_null=True,
        validators=[PleasantHabitOnlyValidator()],
    )

    class Meta:
        model = Habit
        fields = ('name', 'place', 'time', 'action',
                  'pleasant_beneficial_habit', 'related_habit',
                  'periodicity', 'award', 'execution_time',
                  'published', 'user')
        validators = [
            ExclusiveRewardValidator(),
            PleasantHabitConstraintsValidator(),
        ]

