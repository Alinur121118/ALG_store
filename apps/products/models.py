from django.db import models

# Create your models here.
class Products(models.Model):
    product = models.CharField(max_length=255, verbose_name='Название продукта')
    image = models.ImageField(verbose_name='Фото продукта')
    description = models.TextField(verbose_name='Описание')
    amount = models.IntegerField(verbose_name='Сумма')

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'