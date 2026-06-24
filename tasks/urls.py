from django.urls import path
from tasks.views import add_task, done, not_done, delete_task, edit_task

urlpatterns = [
    path("add_task/", add_task, name="add_task"),
    path("done/<int:pk>/", done, name="done"),
    path("not_done/<int:pk>/", not_done, name="not_done"),
    path("delete_task/<int:pk>/", delete_task, name="delete_task"),
    path("edit_task/<int:pk>/", edit_task, name="edit_task"),
]
