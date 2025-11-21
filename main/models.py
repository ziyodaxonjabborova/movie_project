from django.db import models

class Movie(models.Model):
    image=models.FileField(upload_to="images")
    title=models.CharField(max_length=200)
    year=models.IntegerField()
    genre=models.CharField(max_length=100)
    duration=models.CharField(max_length=100)
    desc=models.TextField()
    director=models.CharField(max_length=200)
    created_at=models.DateTimeField(auto_now_add=True)
    is_active=models.BooleanField(default=True)
    
    def __str__(self):
        return self.title
    
