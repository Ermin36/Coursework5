from django.urls import path
from rest_framework import routers

from .apps import HabitsConfig as Config
from .views import HabitsViewSet, PublicHabitListAPIView

app_name = Config.name


router = routers.DefaultRouter()
router.register(r'habits', HabitsViewSet, basename='habits')

urlpatterns = [
    path('habits/public/', PublicHabitListAPIView.as_view(), name='habits-public'),
]

urlpatterns += router.urls