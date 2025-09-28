from unicodedata import category
from django.contrib.auth import get_user_model
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=30, verbose_name="Название категории", blank=False,null=False)
    slug = models.SlugField(verbose_name= "Слаг",unique=True, blank=False,null=False)
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории" 
    def __str__(self):
        return self.name    

class Product(models.Model):
    name = models.CharField(max_length=30, verbose_name="Название продукта", blank=False,null=False)
    slug = models.SlugField(verbose_name= "Слаг",unique=True, blank=False,null=False)
    image = models.ImageField(verbose_name='Картинка', upload_to='product_image/', blank = True, null=True)
    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты" 
    def __str__(self):
        return self.name    
class Recipes(models.Model):
    name = models.CharField(max_length=30, verbose_name="Название продукта", blank=False,null=False)
    category = models.ForeignKey(to = Category,on_delete=models.CASCADE, verbose_name="Категория",
                                 null = False,blank=False, related_name='recipes_by_cat')
    created_at = models.DateField(auto_now_add=True, verbose_name="Дата создания")
    image = models.ImageField(verbose_name='Картинка', upload_to='recipe_image/', blank = True, null=True)
    products = models.ManyToManyField(to = Product, verbose_name="Список продуктов",related_name='recipes_by_product')
    cook_time = models.IntegerField(verbose_name="Время приготовления (в минутах)")
    text = models.TextField(verbose_name="Текст рецепта",null=False,blank=False)
    author = models.ForeignKey(to = get_user_model(), on_delete=models.SET_NULL,verbose_name='Автор', related_name='recipes_by_author')
    slug = models.SlugField(verbose_name= "Слаг",unique=True, blank=False,null=False)
    description = models.TextField(verbose_name="Краткое описание",null=False,blank=False)

    class Meta:
        verbose_name = "Рецепт"
        verbose_name_plural = "Рецепты"
    def __str__(self):
        return self.name   

class Comment(models.Model):
    author = models.ForeignKey(to = get_user_model(), on_delete=models.SET_NULL,verbose_name='Автор', related_name='comments_by_author') 
    text = models.TextField(verbose_name="Текст рецепта",null=False,blank=False)
    recipe = models.ForeignKey(to = Recipes, verbose_name='Рецепт',on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время создания")

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
    def __str__(self):
        return f'{self.author.username} - {self.recipe.name}'   