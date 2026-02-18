from django.db import models
# Create your models here.

class MyBaseInfo(models.Model):
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    last_name = models.CharField(max_length=30, verbose_name = "Фамилия")
    descriptions = models.TextField(verbose_name="Описание")
    image = models.ImageField(upload_to="image",verbose_name="Фото")
    age = models.IntegerField(verbose_name="Возраст")
    hobby = models.CharField(max_length=500, verbose_name="Хобби")
    work = models.CharField(max_length=250, verbose_name="Направление деятельности")
    profession = models.CharField(max_length=250, verbose_name="Профессия")
    phone_number = models.IntegerField(verbose_name="Номер телефона")
    email = models.EmailField(verbose_name="Электронная почта")
    
    def __str__(self):
        return self.first_name

    class Meta:
        verbose_name = "Базовая информация обо мне"
        verbose_name_plural = "Базовые инфо обо мне"