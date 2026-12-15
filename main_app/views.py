from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView, ListView , DetailView, UpdateView, DeleteView
from .models import Day , Task , Note
from .forms import DayForm,TaskForm,NoteForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect

# Create your views here.
class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  

def homepage(request):
    return render(request, "homepage.html")

class DayListView(LoginRequiredMixin,ListView):
    model=Day
    template_name='day_list.html'
    context_object_name='days'
    def get_queryset(self):
        return Day.objects.filter(created_by=self.request.user)

class DayCreateView(LoginRequiredMixin,CreateView):
    model=Day
    template_name='day_form.html'
    form_class=DayForm
    success_url='/days'
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

class DayDetailView(LoginRequiredMixin,DetailView):
    model=Day
    template_name='day_details.html'
    context_object_name = 'day'
    pk_url_kwarg = 'id'

class DayUpdateView(LoginRequiredMixin,UpdateView):
    model = Day
    template_name = 'day_form.html'
    form_class = DayForm
    pk_url_kwarg = 'id'
    def get_form_kwargs(self):
            kwargs = super().get_form_kwargs()
            kwargs["user"] = self.request.user
            return kwargs
    def get_success_url(self):
            return f'/days/{self.object.id}'
    

class DayDeleteView(LoginRequiredMixin,DeleteView):
    model= Day
    success_url='/days'
    pk_url_kwarg='id'

class TaskCreateView(LoginRequiredMixin,CreateView):
    model=Task
    template_name='task_form.html'
    form_class=TaskForm
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs
    
    def get_success_url(self):
        return f'/days/{self.object.day.id}'

class AlldaysAllTasksListView(LoginRequiredMixin, ListView):
    model = Day
    template_name = 'alldays_alltasks.html'
    context_object_name = 'days'

    def get_queryset(self):
        return Day.objects.filter(
            created_by=self.request.user
        ).prefetch_related('tasks')

class TaskDetailView(LoginRequiredMixin,DetailView):
    model=Task
    template_name='task_details.html'
    context_object_name = 'task'
    pk_url_kwarg = 'id'
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST":
        task.isDone = not task.isDone  
        task.save()
    return redirect(f'/tasks/{task.id}/')


class TaskUpdateView(LoginRequiredMixin,UpdateView):
    model = Task
    template_name = 'task_form.html'
    form_class = TaskForm
    success_url = ("/days/")
    pk_url_kwarg = 'id'
    def get_form_kwargs(self):
            kwargs = super().get_form_kwargs()
            kwargs["user"] = self.request.user
            return kwargs
    def get_success_url(self):
        return f"/tasks/{self.object.id}/"

class TaskDeleteView(LoginRequiredMixin,DeleteView):
    model= Task
    success_url='/days'
    pk_url_kwarg='id'
    def get_success_url(self):
            return f'/days/{self.object.day.id}'

class NoteCreateView(LoginRequiredMixin,CreateView):
    model=Note
    template_name='note_form.html'
    form_class=NoteForm
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs
    def get_success_url(self):
        return f'/tasks/{self.object.task.id}/'

class NoteDeleteView(LoginRequiredMixin,DeleteView):
    model= Note
    pk_url_kwarg='id'
    def get_success_url(self):
            return f'/tasks/{self.object.task.id}'

