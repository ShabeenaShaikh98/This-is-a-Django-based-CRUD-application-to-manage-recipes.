from django.db import models
from django.contrib.auth.models import User

class Recipe(models.Model):
   
    recipe_name = models.CharField(max_length=100)
    recipe_description = models.TextField()
    recipe_image = models.ImageField(upload_to='recipe/', null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.recipe_name
