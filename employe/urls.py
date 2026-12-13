from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home_view, name='home'),

    # Department
    path('department/', views.department_view, name='department'),
    path('department/add/', views.department_add, name='department_add'),
    path('department/edit/<int:id>/', views.department_edit, name='department_edit'),
    path('department/delete/<int:id>/', views.department_delete, name='department_delete'),

    # Employee
    path('employee/', views.employee_view, name='employee'),
    path('employee/add/', views.employee_add, name='employee_add'),
    path('employee/edit/<int:id>/', views.employee_edit, name='employee_edit'),
    path('employee/delete/<int:id>/', views.employee_delete, name='employee_delete'),
]