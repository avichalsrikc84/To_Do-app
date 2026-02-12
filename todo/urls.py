from django.urls import path
from .views import (
    TodoListView,
    TaskListView,
    TaskCreateView,
    TaskDeleteView,
    TaskUpdateView,
    toggle_task,
    TodoListCreateView,
    TodoListDeleteView
)

urlpatterns = [
    path("", TodoListView.as_view(), name="lists"),

    path("list/<int:list_id>/", TaskListView.as_view(), name="task-list"),
    path("list/<int:list_id>/add/", TaskCreateView.as_view(), name="task-add"),
    path("lists/create/", TodoListCreateView.as_view(), name="list-create"),
    path("toggle/<int:task_id>/", toggle_task, name="task-toggle"),
    path("edit/<int:pk>/", TaskUpdateView.as_view(), name="task-edit"),
    path("delete/<int:pk>/", TaskDeleteView.as_view(), name="task-delete"),
    path("lists/delete/<int:pk>/", TodoListDeleteView.as_view(), name="list-delete"),

]
