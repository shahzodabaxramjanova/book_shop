from django.db import models
from django.core.validators import FileExtensionValidator, MaxValueValidator
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length = 120)
    desc = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['-id']

class Author(models.Model):
    name = models.CharField(max_length=120)
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    
class Product(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    desc = models.TextField(null=True, blank=True)
    page = models.IntegerField(validators=[MaxValueValidator(1000)])
    quantity = models.IntegerField(blank=True, default=1)
    is_ebook = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    photo = models.ImageField(
        upload_to='products/', 
        default='products/default_product.png',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'png', 'jpeg'])])

    book_file = models.FileField(
        upload_to='products/files/',
        null=True,
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'docx', 'jpg'])]
    )


    def __str__(self):
        return self.title
    

    class Meta:
        verbose_name_plural = 'Products'
        ordering = ['-id']  
        db_table = 'products'