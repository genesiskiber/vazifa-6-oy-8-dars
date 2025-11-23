from django.urls import path 
from . import views
from django.contrib.auth.views import LoginView

urlpatterns = [
	path('', views.TodoListView.as_view(), name="home"),
	path('create/', views.CreateTodoView.as_view(),name="create"), 
	path('detail/<int:pk>/', views.TodoListView.as_view(), name = "detail"),
	path('delete/<int:pk>/', views.DeleteTodoView.as_view(), name="delete"), 
	path('update/<int:pk>', views.UpdateTodoView.as_view(), name='update'),
	path('register/', views.RegisterView.as_view(), name='register'), 
	path('login/', LoginView.as_view(template_name = 'login.html'), name= 'login')
]