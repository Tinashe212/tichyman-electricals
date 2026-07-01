from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100)  # e.g. FontAwesome class
    order = models.IntegerField(default=0)

    def __str__(self):
        return self.title

class Project(models.Model):  # Gallery
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='gallery/')
    date_completed = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

class Testimonial(models.Model):
    client_name = models.CharField(max_length=200)
    message = models.TextField()
    rating = models.IntegerField(default=5)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.client_name

class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    service_needed = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.submitted_at.date()}"

# Create your models here.
