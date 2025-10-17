from django.db import models

# Create your models here.

# Model Creation

class Article(models.Model):   # Model
    title = models.CharField(max_length=100)   # Field
    author_name = models.CharField(max_length=100)
    desc = models.CharField(max_length=300)
    page_no = models.IntegerField()

# ORM --- Object Relational Mapping ---> Converting Python Code to SQL queries
'''
python manage.py makemigrations ---- python code got converted to SQL queries
python manage.py migrate  ---- It will run the SQL queries

To view the database --- Install the extension -> Sqlite Viewer

'''

'''
3 ways to perform CRUD --- Create, Read, Update and Delete operation

    1) Admin Panel  --- Create one Superuser to visit admin site
            # python manage.py createsuperuser
            
    2) Shell --- Get interactive console --- python manage.py shell
    
    3) Django views

'''










