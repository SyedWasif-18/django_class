from django.urls import path
from . import views
urlpatterns=[
    path('<int:id>/',views.employee_detail,name='employee_detail'),
    path('add/',views.emp_add,name='emp_add'),
    path('edit/<int:id>/',views.emp_edit,name='emp_edit'),
    path('delete/<int:id>/',views.emp_del,name='emp_delete'),
    
]

