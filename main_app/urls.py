from django.urls import path
from . import views


urlpatterns = [
   path('',views.homepage),
   path('auth/signup/', views.SignUpView.as_view()),
   path('days/',views.DayListView.as_view()),
   path('days/create',views.DayCreateView.as_view()),
   path('days/<int:id>',views.DayDetailView.as_view()),
   path('days/<int:id>/delete/',views.DayDeleteView.as_view()),
   path('days/<int:id>/edit/',views.DayUpdateView.as_view()),
   path('tasks/create',views.TaskCreateView.as_view()),
   path('alldaysalltasks/',views.AlldaysAllTasksListView.as_view()),
   path('tasks/<int:id>/',views.TaskDetailView.as_view()),
   path('tasks/<int:task_id>/toggle/', views.toggle_task, name='toggle_task'),
   path('tasks/<int:id>/edit/',views.TaskUpdateView.as_view()),
   path('tasks/<int:id>/delete/',views.TaskDeleteView.as_view()),
   path('notes/create',views.NoteCreateView.as_view()),
   path('notes/<int:id>/delete/',views.NoteDeleteView.as_view()),
]
