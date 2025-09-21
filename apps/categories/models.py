from django.db import models

class Categories(models.Model):
    title = models.CharField(max_length=255, verbose_name=" Название катигории ")

    def __str__(self):
        return self.title



    class Meta:
        verbose_name = 'Катигория'
        verbose_name_plural = 'Катигории'