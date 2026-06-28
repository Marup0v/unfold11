from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Maqola, Category, Book

@admin.register(Maqola)
class MaqolaAdmin(ModelAdmin):
    list_display = ["title"]

@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ["name"]

@admin.register(Book)
class BookAdmin(ModelAdmin):
    list_display = ["title"]