from django.test import TestCase
from datetime import timedelta
from unittest.mock import Mock
from django.utils import timezone

from habits.serializers import HabitsSerializer
from habits.models import Habit
from users.models import MyUser


class HabitSerializerBaseTest(TestCase):

    def setUp(self):
        self.user = MyUser.objects.create(email="test@example.com", password='test')
        request = Mock()
        request.user = self.user
        self.context = {'request': request}

    def valid_data(self, **overrides):
        self.test = None
        data = {
            'name': 'Зарядка',
            'place': 'Дом',
            'time': (timezone.now() + timedelta(days=1)).isoformat(),
            'action': 'Сделать зарядку',
            'pleasant_beneficial_habit': False,
            'periodicity': 1,
            'execution_time': 60,
        }
        data.update(overrides)
        return data

    def create_habit(self, pleasant=False, **overrides):
        return Habit.objects.create(
            user=self.user,
            name='Приятное',
            action='Съесть конфету',
            place='Дом',
            time=timezone.now() + timedelta(days=1),
            periodicity=1, execution_time=60,
            pleasant_beneficial_habit=pleasant,
            **overrides,
        )


class HabitSerializerTest(HabitSerializerBaseTest):

    def test_valid_data_create_habit(self):
        serializers = HabitsSerializer(data=self.valid_data(), context=self.context)
        self.assertTrue(serializers.is_valid(), serializers.errors)

    def test_time_in_past_rejected(self):
        data = self.valid_data(time=(timezone.now() - timedelta(days=1)).isoformat())
        serializer = HabitsSerializer(data=data, context=self.context)
        self.assertFalse(serializer.is_valid())
        self.assertIn('time', serializer.errors)

    def test_related_and_award_together_rejected(self):
        pleasant = self.create_habit(pleasant=True)
        data = self.valid_data(related_habit=pleasant.id, award='Шоколадка')
        serializer = HabitsSerializer(data=data, context=self.context)
        self.assertFalse(serializer.is_valid())

    def test_user_assigned_from_request(self):
        serializer = HabitsSerializer(data=self.valid_data(), context=self.context)
        serializer.is_valid()
        habit = serializer.save()
        self.assertEqual(habit.user, self.user)

    def test_related_must_reference_pleasant_habit(self):
        common = self.create_habit(pleasant=False)
        data = self.valid_data(related_habit=common.id)
        serializer = HabitsSerializer(data=data, context=self.context)
        self.assertFalse(serializer.is_valid())
        self.assertIn('related_habit', serializer.errors)