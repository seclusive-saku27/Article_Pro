from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from django.contrib import messages
from django.db.models import Q     # sakshi ----> sakshi
from django.contrib.auth.decorators import login_required

# Create your views here.
# CREATE OPERATION
@login_required(login_url='signin')
def home(request):  # 1 view
    if request.method == 'POST':

        title_data = request.POST['title']
        author_data = request.POST['author_name']
        desc_data = request.POST['desc']
        page_data = request.POST['page_no']

        Article.objects.create(title= title_data,author_name=author_data,desc=desc_data,page_no=page_data)
        messages.success(request,'Article Created Successfully!...')
        return redirect('read')
    return render(request,'home.html')

# READ OPERATION
@login_required(login_url='signin')
def read_page(request):
    search = request.GET.get('q')   
    # q ---> To target the each character 
    if search:
        data = Article.objects.filter(
            # __icontains   --- To make search operation to get free from case sensitivity
            Q(title__icontains = search ) |
            Q(author_name__icontains = search) |
            Q(desc__icontains = search) |
            Q(page_no__icontains = search) 
        )
    else:     
        data = Article.objects.all().order_by('-id')
    return render(request,'read_page.html',{'data':data})

# UPDATE OPERATION
@login_required(login_url='signin')
def update_page(request, pk):
    data = get_object_or_404(Article, id=pk)
    if request.method == 'POST':

        data.title = request.POST['title']
        data.author_name = request.POST['author_name']
        data.desc = request.POST['desc']
        data.page_no = request.POST['page_no']

        data.save()
        messages.success(request,'Article Updated Successfully!...')
        
        return redirect('read')
    return render(request,'update_page.html',{'data':data})

@login_required(login_url='signin')
def delete_page(request, pk):
    data = get_object_or_404(Article, id=pk)
    if request.method == 'POST':
        data.delete()
        messages.success(request,'Article Deleted Successfully!...')
        
        return redirect('read')
    return render(request,'delete_page.html',{'data':data})





