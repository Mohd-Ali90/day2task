from django.urls import path
from . import views


urlpatterns = [
   path('',views.homepage),
   path('auth/signup/', views.SignUpView.as_view()),
]
