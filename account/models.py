from django.db import models


class Project(models.Model):

    title = models.CharField(max_length=100)

    description = models.TextField()

    image = models.ImageField(upload_to='projects/')

    github = models.URLField()

    demo = models.URLField()

    def __str__(self):

        return self.title