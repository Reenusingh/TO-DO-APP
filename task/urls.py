from .views import index, delete_task
from django.urls import path

urlpatterns=[
    path('', index, name ='index'),
    path('delete/<slug:slug>/', delete_task, name='delete_task'),

]