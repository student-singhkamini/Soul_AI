from django.contrib import admin
from django.urls import path
from project import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('support/', views.mental_support_page, name='support'),
    path('smartphone_test/', views.smartphone_test, name='smartphone_test'),
    path('about/', views.about_page, name='about'),
    
    path('emergency/', views.help_page, name='emergency'),
    path('chat/', views.chat_page, name='chat'),
    path('logout/', views.logout_view, name='logout'),
    path('change_password/', views.change_pass, name='change_password'),
    path('guided_meditation/', views.guided_meditation, name='guided_meditation'),
    path('stress_management/', views.stress_management, name='stress_management'),
    path('daily_self_care/', views.daily_self_care, name='daily_self_care'),
    path('vision/', views.vision, name='vision'),
    path('mission/', views.mission, name='mission'),
    path('vision/', views.vision, name='vision'),
    path('journal/', views.journal_page, name='journal'),
    path("my-journal/", views.my_journal_entries, name="my_journal"),
    path("survey/", views.smartphone_survey, name="smartphone_survey"),
    path('survey/results/', views.view_results, name='view_results'),
 



]