from django.shortcuts import render, redirect, get_object_or_404
from tasks.models import Task


# Create your views here.
def add_task(request):
    task = request.POST["task"]
    Task.objects.create(task=task)
    return redirect("home")


def done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = True
    task.save()
    return redirect("home")


def not_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = False
    task.save()
    return redirect("home")


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect("home")


def edit_task(request, pk):
    get_task = get_object_or_404(Task, pk=pk)
    context = {"get_task": get_task}
    print(get_task)
    if request.method == "GET":
        return render(request, "todo/edit-task.html", context)
    else:
        task = request.POST["task"]
        get_task.task = task
        get_task.save()
        return redirect("home")
