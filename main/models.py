from django.db import models

class Selection(models.TextChoices):
	new = "new", "New"
	in_progress = "in_progress", "In Progress" 
	finished = "finished", "Finished"

class Todo(models.Model): 
	title = models.CharField(max_length=255) 
	desc = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)
	status  = models.CharField(max_length=50, choices=Selection.choices,default=Selection.new)

	def __str__(self):
		return self.title
	


class Register(models.Model):
	username  = models.CharField(max_length=100)
	email = models.EmailField(max_length=300)
	password = models.CharField(max_length=20)
	