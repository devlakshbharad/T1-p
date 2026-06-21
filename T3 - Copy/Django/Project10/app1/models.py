from django.db import models


from django.db import models

class Music(models.Model):
    song=models.CharField(max_length=100)

    year=models.IntegerField()

    artist=models.CharField(max_length=100)

    def __str__(self):
        return self.song


# Create your models here.
