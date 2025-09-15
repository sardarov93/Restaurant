from django.db import models
from django.conf import settings  # нужно для handled_by

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ожидание'),
        ('confirmed', 'Подтверждено'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)  # 📱 телефон
    guests = models.IntegerField(default=1)
    date = models.DateField()
    time = models.TimeField()
    comment = models.TextField(blank=True, null=True)  # 💬 комментарий
    created_at = models.DateTimeField(auto_now_add=True)

    # новые поля
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )
    handled_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='handled_bookings'
    )

    def __str__(self):  # у тебя было _str_, надо исправить на __str__
        return f"{self.name} - {self.date} {self.time}"