from django.shortcuts import render
from tasks.models import Task


def home(request):
    total_tasks = len(Task.objects.all())
    pending_tasks = Task.objects.filter(completed=False).order_by("-updated_at")
    completed_tasks = Task.objects.filter(completed=True).order_by("-updated_at")
    pending_count = len(pending_tasks)
    completed_count = len(completed_tasks)
    context = {
        "pending_tasks": pending_tasks,
        "completed_tasks": completed_tasks,
        "pending_count": pending_count,
        "total_tasks": total_tasks,
        "completed_count": completed_count,
    }
    return render(request, "todo/home.html", context)
