
from django.db import models
from django.utils import timezone

class Place(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва")
    description = models.TextField(verbose_name="Повний опис")
    short_description = models.CharField(max_length=50, null=True,verbose_name="Короткий опис")
    place_type = models.CharField(max_length=100,default='other', verbose_name="Тип місця")
    location = models.CharField(max_length=200, verbose_name="Локація", blank=True)
    rating = models.IntegerField(default=1, verbose_name="Рейтинг")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата створення")
    image = models.ImageField(upload_to='places/', blank=True, null=True)

    def __str__(self):
        return self.name

    def get_rating_stars(self):
        return '★' * self.rating + '☆' * (5 - self.rating)
    class Meta:
        verbose_name = "Place"
        verbose_name_plural = "Places"