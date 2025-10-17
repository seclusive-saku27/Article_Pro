# (InteractiveConsole)
# >>> from base.models import Article
# >>>
# >>> # CREATE OPERATION
# >>>
# >>> a = Article(title='Shell CRUD',author_name='Manish',desc='easy to learn',page_no=123)
# >>> a.save()
# >>>
# >>>
# >>> Article.objects.create(title='CRUD',author_name='krishna Kumari',desc='easy to learn',page_no=12)    
# <Article: Article object (8)>
# >>>
# >>>
# >>> # READ OPERATION
# >>>
# >>> # get(), all(), filter()
# >>>
# >>> a = Article.objects.get(id = 8)
# >>> a.id
# 8
# >>> a.title
# 'CRUD'
# >>> a.author_name
# 'krishna Kumari'
# >>> a.desc
# 'easy to learn'
# >>> a.page_no
# 12
# >>>
# >>> 
# >>> a = Article.objects.all()
# >>> for i in a:
# ...     print(i.id,i.title,i.author_name,i.desc,i.page_no)
# ... 
# 1 Models Sakshi Deals with database 7
# 2 CRUD Sakshi Create, Read, Update and Delete 11
# 3 Context Rajat To send data from views to  templates 5
# 5 Backup Sakshi Don't ask too much doubts please 12
# 6 Read Operation Laxmi Repeatition 2
# 7 Shell CRUD Manish easy to learn 123
# 8 CRUD krishna Kumari easy to learn 12
# >>> Article.objects.create(title='CRUD',author_name='krishna Kumari',desc='easy to learn',page_no=12)
# <Article: Article object (9)>
# >>>                 
# >>> 
# >>> a = Article.objects.filter(author_name = 'Sakshi')                                               
# >>> a
# <QuerySet [<Article: Article object (1)>, <Article: Article object (2)>, <Article: Article object (5)>]>
# >>> for i in a:
# ...     print(i.id,i.title,i.author_name,i.desc,i.page_no)
# ... 
# 1 Models Sakshi Deals with database 7
# 2 CRUD Sakshi Create, Read, Update and Delete 11
# 5 Backup Sakshi Don't ask too much doubts please 12
# >>>
# >>> 
# >>> 
# >>> # UPDATE OPERATION  --- We can update only one record at a time.
# >>> # 1) Extract the data    2) Update the data 
# >>> 
# >>> a = Article.objects.get(id = 9)
# >>> a.title
# 'CRUD'
# >>> a.title = 'Django'
# >>> a.save()
# >>> 
# >>> # After updating the data save it to see the changes.
# >>> 
# >>> 
# >>> # DELETE OPERATION
# >>> # 1) Extract the data --- get(), all(), filter()   2) Delete the data 
# >>> 
# >>> 
# >>> a = Article.objects.get(id = 3)
# >>> a.delete()
# (1, {'base.Article': 1})
# >>>
# >>> a = Article.objects.filter(author_name = 'krishna Kumari')
# >>> a.delete()
# (2, {'base.Article': 2})
# >>>
# >>> 
# >>> a = Article.objects.all()
# >>> a.delete()
# (5, {'base.Article': 5})