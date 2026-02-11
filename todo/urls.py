from django.urls import path
from .views import TaskListView, TaskDeleteView, TaskUpdateView, toggle_task


urlpatterns = [
    path("", TaskListView.as_view(), name="task-list"),
    path("toggle/<int:task_id>/", toggle_task, name="task-toggle"),
    path("edit/<int:pk>/", TaskUpdateView.as_view(), name="task-edit"),
    path("delete/<int:pk>/", TaskDeleteView.as_view(), name="task-delete"),
]
