from django.urls import path 
from . import views
urlpatterns=[
    path("",views.home,name='home'),
    path("create/",views.create,name='create'),
    path("<int:pk>/edit",views.edit,name='edit'),
    path("<int:pk>/delete",views.delete,name='delete'),
    path('<int:pk>/mark_as_completed',views.mark_as_completed,name='mark_as_completed'),
    path("<int:pk>/mark_as_incompleted",views.mark_as_incompleted,name='mark_as_incompleted')

    
]
