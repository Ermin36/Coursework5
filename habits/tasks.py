from datetime import timedelta
from celery import shared_task
from django.utils import timezone

from .models import Habit
from .services import send_vk_message


@shared_task
def check_reminders():
    """Каждые 10 минут ищет привычки, время которых наступило."""
    now = timezone.now()
    habits = (Habit.objects
              .filter(time__lte=now, user__vk_chat_id__isnull=False)
              .select_related('user'))
    for habit in habits:
        send_habit.delay(habit.id)
        habit.time = now + timedelta(days=habit.periodicity)
        habit.save(update_fields=['time'])

@shared_task
def send_habit(habit_id: int):
    habit = Habit.objects.get(id=habit_id)
    if habit and habit.user.vk_chat_id:
        send_vk_message(habit.user.vk_chat_id, f'Напоминание: {habit.action} в {habit.time} в {habit.place}')