from django.contrib import admin
'''
Steps in Admin Panel CRUD Operation

1) Import the model we created
2) Register the model in admin site
3) perform CREATE operation
4) Create one Admin who is responsible for displaying the actual data --- READ Opertion
5) Select one data and update that data . Note: We can update only one record at a time
5) Select the data and delete it

'''

# Register your models here.
from .models import Article

class ArticleAdmin(admin.ModelAdmin):
    list_display=['id','title','author_name','desc','page_no']

admin.site.register(Article,ArticleAdmin)


