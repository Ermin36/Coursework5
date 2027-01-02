from rest_framework import viewsets, generics

from .models import Habit
from .paginations import HabitsPagination
from .serializers import HabitsSerializer


class HabitsViewSet(viewsets.ModelViewSet):
    """CRUD привычек текущего пользователя."""
    serializer_class = HabitsSerializer
    pagination_class = HabitsPagination

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PublicHabitListAPIView(generics.ListAPIView):
    """Список публичных привычек."""
    queryset = Habit.objects.filter(published=True)
    serializer_class = HabitsSerializer
    pagination_class = HabitsPagination
