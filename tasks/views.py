from django.shortcuts import render,redirect
from django.http import HttpResponse  
from .forms import TaskForm
from .models import Task
# Create your views here.
def home(request):
    completed=Task.objects.filter(completed=True)
    incompleted=Task.objects.filter(completed=False)
    return render(request,'home.html',{'completed':completed,'incompleted':incompleted})
def create(request):
    if request.method=='POST':
        form=TaskForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('home')
    form=TaskForm()
    return render(request,'create.html',{'form':form})
def edit(request,pk):
    task=Task.objects.get(pk=pk)
    if request.method=='POST':
        form=TaskForm(request.POST,instance=task)
        if form.is_valid():
            form.save()
            return redirect("home")
    form=TaskForm(instance=task)
    return render(request,'edit.html',{"form":form})
def delete(request,pk):
    task=Task.objects.get(pk=pk)
    if request.method=='POST':
        task.delete()
        return redirect("home")
    return render(request,'delete.html',{
        'task':task
    })
def mark_as_completed(request,pk):
    task=Task.objects.get(pk=pk)
    task.completed=True
    task.save()
    return redirect('home')
def mark_as_incompleted(request,pk):
    task=Task.objects.get(pk=pk)
    task.completed=False
    task.save()
    return redirect('home')