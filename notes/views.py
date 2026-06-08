from django.shortcuts import render
from .models import Note

def notes_home(request):
    # Забираем абсолютно все заметки из базы данных
    notes_from_db = Note.objects.all().order_by('-created_at')
    # Передаем их в шаблон под именем 'all_notes'
    return render(request, 'notes_list.html', {'all_notes': notes_from_db})