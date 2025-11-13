from django.shortcuts import render
from .models import Task
from django.shortcuts import redirect, get_object_or_404
from django.utils.text import slugify
# Create your views here.

def  index(request):
    tasks = Task.objects.all().order_by('-created_at')
    if request.method == 'POST':
        if 'add_task' in request.POST:
            title = request.POST.get('title')

            if title:
                Task.objects.create(title=title)
            
            return redirect('index')
        
        elif 'edit_task' in request.POST:
            slug= request.POST.get('slug')
            task = get_object_or_404(Task, slug=slug)
            new_title = request.POST.get('new_title')
            if new_title:
                task.title = new_title
                task.slug=slugify(new_title)
                task.save()
                
            return redirect('index')
        
        
    return render(request, 'task/index.html', {'tasks':tasks})

def delete_task(request, slug):
    task= get_object_or_404(Task, slug=slug)
    task.delete()
    return redirect('index')
