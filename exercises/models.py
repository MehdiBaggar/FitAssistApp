from django.db import models

class Exercise(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    photo = models.ImageField(upload_to='exercise_photos/', blank=True, null=True)
    target_muscle = models.CharField(max_length=100,default="")

    def __str__(self):
        return self.name
