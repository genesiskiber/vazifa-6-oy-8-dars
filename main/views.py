from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView, CreateView, DeleteView, UpdateView
from django.urls import reverse_lazy
from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin

from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required


from .models import Todo, Register
from .forms import TodoRegister

class TodoListView(LoginRequiredMixin, View):
	login_url = '/login/'
	def get(self, request, pk = None): 
		if pk: 
			todo = get_object_or_404(Todo, pk = pk)
			return render(request, 'detail.html', {"todos": todo})

		todos = Todo.objects.all()

		if not todos.exists():
			return render(request, 'no-task.html')

		return render(request, 'index.html', {"todos": todos}) 
	
	def post(self, request):
		return render(request, 'index.html')  
	

class CreateTodoView(CreateView): 
	model = Todo 
	template_name = "create.html"
	fields = ['title', 'desc']
	context_object_name = "create" 
	success_url = reverse_lazy('home')

class DeleteTodoView(DeleteView): 
	model = Todo
	template_name = 'delete.html'
	success_url = reverse_lazy('home')

class UpdateTodoView(UpdateView): 
	model = Todo 
	template_name = 'update.html'
	fields = ['title', 'desc', 'status']
	widgets = {
				'title': forms.TextInput(attrs={'class': 'form-control rounded-md'}),
				'desc': forms.Textarea(attrs={'class': 'form-control rounded-md', 'rows': 3}),
				'status': forms.Select(attrs={'class': 'form-select rounded-md'}),
			}
	success_url = reverse_lazy('home')


class RegisterView(CreateView):
	form_class = TodoRegister
	template_name  = 'register.html'
	success_url = reverse_lazy('home')


class Login(LoginView): 
	template_name  = 'index.html' 


class logout(LogoutView):
	next_page = "login.html"