from django.contrib import admin

from habits.models import Habit


# Register your models here.
@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ('name', 'place', 'user', 'time', 'action', 'periodicity', 'execution_time')
    search_fields = ('name',)
    ordering = ('name',)