from django.db import models

# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to="Profile/", blank=True, null=True)
    skills = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    def __str__(self):
        return self.name
    
class Project(models.Model):
        title = models.CharField(max_length=200)
        descriptions = models.TextField()
        tech_stack = models.CharField(max_length=200, blank=True)
        link_demo = models.URLField(blank=True)
        link_source = models.URLField(blank=True)
        image = models.ImageField(upload_to="project/", blank=True, null=True)
        created_at = models.DateField(auto_now_add=True)
        is_published = models.BooleanField(default=True)

        def __str__(self):
            return self.title