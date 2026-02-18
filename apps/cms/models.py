from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class MySkills(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название навыка")
    description = models.TextField(verbose_name="Описание навыка")
    image = models.ImageField(upload_to="image", verbose_name="Фото навыка")
    tags = models.ManyToManyField(Tag, verbose_name="Теги")
    level = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(100)], verbose_name="уровень владения навыком")
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Мой навык"
        verbose_name_plural = "Мои навыки"
        