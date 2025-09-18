from django.urls import path
from . import views

app_name = 'school'

urlpatterns = [
    # 页面路由
    path('', views.index, name='index'),
    path('schools/', views.school_list, name='school_list'),
    path('schools/<int:school_id>/', views.school_detail, name='school_detail'),
    path('classes/', views.class_list, name='class_list'),
    path('classes/<int:class_id>/', views.class_detail, name='class_detail'),
    path('students/', views.student_list, name='student_list'),
    path('students/<int:student_id>/', views.student_detail, name='student_detail'),
    
    # API路由
    path('api/school-stats/', views.api_school_stats, name='api_school_stats'),
    path('api/schools/<int:school_id>/classes/', views.api_class_by_school, name='api_class_by_school'),
]
