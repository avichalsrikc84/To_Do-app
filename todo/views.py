from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DeleteView, UpdateView, CreateView

from .models import TodoList, Task


# =========================
# LISTS PAGE (HOME)
# =========================
class TodoListView(LoginRequiredMixin, ListView):
    model = TodoList
    template_name = "todo/lists.html"
    context_object_name = "lists"

    def get_queryset(self):
        return TodoList.objects.filter(user=self.request.user).order_by("-created_at")

class TodoListCreateView(LoginRequiredMixin, CreateView):
    model = TodoList
    fields = ["name"]
    template_name = "todo/list_create.html"
    success_url = reverse_lazy("lists")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

# =========================
# TASKS INSIDE A LIST
# =========================
class TaskListView(ListView):
    model = Task
    template_name = "todo/tasks.html"
    context_object_name = "tasks"

    def get_queryset(self):
        list_id = self.kwargs["list_id"]
        todo_list = get_object_or_404(TodoList, id=list_id, user=self.request.user)

        return Task.objects.filter(list=todo_list).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        list_id = self.kwargs["list_id"]
        context["todo_list"] = get_object_or_404(TodoList, id=list_id, user=self.request.user)

        return context

# =========================
# CREATE TASK UNDER LIST
# =========================
class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    fields = ["title"]

    def form_valid(self, form):
        todo_list = get_object_or_404(
            TodoList,
            id=self.kwargs["list_id"],
            user=self.request.user
        )
        form.instance.todo_list = todo_list
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("task-list", kwargs={"list_id": self.kwargs["list_id"]})


# =========================
# TOGGLE DONE / UNDONE
# =========================
def toggle_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        todo_list__user=request.user
    )
    task.is_done = not task.is_done
    task.save()
    return redirect("task-list", list_id=task.todo_list.id)


# =========================
# EDIT TASK
# =========================
class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    fields = ["title"]
    template_name = "todo/task_edit.html"

    def get_queryset(self):
        return Task.objects.filter(todo_list__user=self.request.user)

    def get_success_url(self):
        return reverse("task-list", kwargs={"list_id": self.object.todo_list.id})


# =========================
# DELETE TASK
# =========================
class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = "todo/task_confirm_delete.html"

    def get_queryset(self):
        return Task.objects.filter(todo_list__user=self.request.user)

    def get_success_url(self):
        return reverse("task-list", kwargs={"list_id": self.object.todo_list.id})

from django.urls import reverse_lazy
from django.views.generic import DeleteView
from .models import TodoList

class TodoListDeleteView(DeleteView):
    model = TodoList
    template_name = "todo/list_delete.html"
    success_url = reverse_lazy("lists")
