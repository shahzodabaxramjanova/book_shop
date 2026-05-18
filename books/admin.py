from django.contrib import admin
from .models import Category, Author, Product
# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'price', 'quantity', 'is_ebook']
    list_filter = ['category', 'author', 'is_ebook']
    search_fields = ['title', 'desc']

admin.site.register(Category)
admin.site.register(Author)