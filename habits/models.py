from django.db import models

from users.models import MyUser

# Create your models here.
class Habit(models.Model):

    name = models.CharField(max_length=50, verbose_name="Название") # Название
    user = models.ForeignKey(MyUser, on_delete=models.CASCADE, verbose_name="Пользователь") #Пользователь
    place = models.CharField(max_length=100, verbose_name="Место") # Место
    time = models.DateTimeField(verbose_name="Время") # Время
    action = models.CharField(max_length=50, verbose_name="Действие") # Действие
    pleasant_beneficial_habit = models.BooleanField(default=False,
        verbose_name="Признак приятной привычки") # Признак приятной привычки
    related_habit = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        verbose_name="Связанные привычки"
    ) # связанная привычка
    periodicity = models.IntegerField(verbose_name="Переодичность") # Переодичность
    award = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="Вознаграждение"
    ) # Вознаграждение
    execution_time = models.IntegerField(verbose_name="Время на выполнение") # Время на выполнение в секунду
    published = models.BooleanField(default=False, verbose_name="Признак публичности") # Признак публичности

    class Meta:
        verbose_name = "Привычка"
        verbose_name_plural = "Привычки"
