from django.db import models

class TodoItem(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название задачи")
    is_completed = models.BooleanField(default=False, verbose_name="Выполнено")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title