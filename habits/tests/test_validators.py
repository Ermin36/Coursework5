import datetime
from django.test import TestCase
from django.utils import timezone
from rest_framework import serializers

from habits.validators import (
    TimeValidator, PleasantHabitConstraintsValidator,
    MinimumFrequencyValidator, ExecutionTimeValidator,
    ExclusiveRewardValidator, PleasantHabitOnlyValidator
)
from users.models import MyUser
from habits.models import Habit


class TestExclusiveRewardValidator(TestCase):

    """Проверка исключения одновременного выбора связанной привычки и вознаграждения"""

    def setUp(self):
        self.validator = ExclusiveRewardValidator()

    def test_correct_validation(self):

        self.validator({'related_habit': 1, 'award': None})

        self.validator({"related_habit": None, "award": 1})

    def test_incorrect_validation(self):
        with self.assertRaises(serializers.ValidationError):
            self.validator({"related_habit": 1, "award": 1})


class TestExecutionTimeValidator(TestCase):

    """Тест исключения времени выходящего за пределы диапазона"""

    def setUp(self):
        self.validator = ExecutionTimeValidator(max_seconds=120)

    def test_correct_validation(self):

        self.validator(1)

        self.validator(120)

    def test_incorrect_validation(self):
        with self.assertRaises(serializers.ValidationError):
            self.validator(121)

        with self.assertRaises(serializers.ValidationError):
            self.validator(-5)


class TestTimeValidator(TestCase):

    """Тест исключения добавления даты в прошедшем времени"""

    def setUp(self):
        self.validator = TimeValidator()

    def test_correct_validation(self):

        self.validator(timezone.now() + datetime.timedelta(seconds=1))

    def test_incorrect_validation(self):

        with self.assertRaises(serializers.ValidationError):
            self.validator(timezone.now() - datetime.timedelta(seconds=1))


class TestPleasantHabitOnlyValidator(TestCase):

    """Тест исключения, что в связанные привычки могут попадать только привычки с признаком приятной"""

    def setUp(self):
        self.user = MyUser.objects.create(email="test@example.com")
        self.validator = PleasantHabitOnlyValidator()
        base = dict(
            user=self.user,
            name='Тестовая привычка',
            action='Действие',
            place='Дом',
            time=timezone.now() + datetime.timedelta(days=1),
            periodicity=1,
            execution_time=60,
        )
        self.pleasant = Habit.objects.create(
            pleasant_beneficial_habit=True, **base)
        self.common = Habit.objects.create(
            pleasant_beneficial_habit=False, **base)

    def test_correct_validation(self):

        self.validator(self.pleasant)

        self.validator(None)

    def test_incorrect_validation(self):
        with self.assertRaises(serializers.ValidationError):
            self.validator(self.common)


class TestPleasantHabitConstraintsValidator(TestCase):

    """Тест исключения у приятной привычки вознаграждения или связанной привычки"""


    def setUp(self):
        self.validator = PleasantHabitConstraintsValidator()

        self.correct = dict(
            pleasant_beneficial_habit=True,
        )

        self.award = dict(
            **self.correct,
            award="test")
        self.related_habit = dict(
            **self.correct,
            related_habit="test"
        )

    def test_correct_validation(self):

        self.validator(self.correct)

    def test_incorrect_validation(self):
        with self.assertRaises(serializers.ValidationError):
            self.validator(self.award)

        with self.assertRaises(serializers.ValidationError):
            self.validator(self.related_habit)


class TestMinimumFrequencyValidator(TestCase):

    """Тест исключения превышения лимита выполнений в неделю"""

    def setUp(self):
        self.validator = MinimumFrequencyValidator()

    def test_correct_validation(self):
        self.validator(1)
        self.validator(7)

    def test_incorrect_validation(self):
        with self.assertRaises(serializers.ValidationError):
            self.validator(8)

        with self.assertRaises(serializers.ValidationError):
            self.validator(-1)