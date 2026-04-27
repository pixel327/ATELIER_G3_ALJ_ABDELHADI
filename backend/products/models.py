from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=250,unique=True)
    slug = models.SlugField(max_length=50,unique=True)

    def __str__(self) -> str:
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=250)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,related_name='products',verbose_name="catégorie")
    image = models.ImageField(null=True,upload_to='products/')
    
    def __str__(self):
        return self.name
    

    