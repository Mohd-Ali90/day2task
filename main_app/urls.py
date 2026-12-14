from django.urls import path
from . import views


urlpatterns = [
   path('',views.homepage),
   path('auth/signup/', views.SignUpView.as_view()),
   path('days/',views.DayListView.as_view()),
   path('days/create',views.DayCreateView.as_view()),
]
