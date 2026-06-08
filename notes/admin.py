from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at') # Показывать заголовок и дату в списке
    search_fields = ('title', 'content')   # Добавить поиск по сайту