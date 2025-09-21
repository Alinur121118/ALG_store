from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.
from django.db import models
from apps.categories.models import Categories
User = get_user_model()



class Products(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank= True, verbose_name=  "Пользователь")
    title= models.CharField(max_length=255, verbose_name='Название продукта')
    image = models.ImageField(upload_to= 'products/', verbose_name='Фото продукта')
    description = models.TextField(verbose_name='Описание')
    amount = models.PositiveIntegerField(verbose_name='Сумма')
    categories = models.ForeignKey(Categories, on_delete=models.CASCADE,null=True, blank= True, verbose_name=" Категория ", related_name='product_category')
    

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'