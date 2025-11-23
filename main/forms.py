from django import forms
from .models import Register
from django.contrib.auth.views import LoginView
from django.core.exceptions import ValidationError

class TodoRegister(forms.ModelForm):
	password = forms.CharField(widget=forms.PasswordInput)
	confirm_password = forms.CharField(widget=forms.PasswordInput)
	
	class Meta:
		model = Register 
		fields = ['username', 'email', 'password'] 
		
		widgets = {
			"password": forms.PasswordInput()
		}

	def clean(self):
		cleaned_data = super().clean() 
		password = cleaned_data.get('passoword') 
		confirm = cleaned_data.get('confirm_password')

		# if password != confirm:
		# 	raise ValidationError("Passoword don't match")
		
		return cleaned_data
	
class UserLoginView(LoginView):
	template_name  = 'login.html'