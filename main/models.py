from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar" # <--- "Categorys" so'zini almashtiradi

    def __str__(self):
        return self.name

class Maqola(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    class Meta:
        verbose_name = "Maqola"
        verbose_name_plural = "Maqolalar" # <--- "Maqolas" so'zini almashtiradi

    def __str__(self):
        return self.title

class Book(models.Model):
    title = models.CharField(max_length=200)

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar" # <--- "Books" so'zini almashtiradi

    def __str__(self):
        return self.title