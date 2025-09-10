from django.db import models

# Create your models here.


class crud_css(models.Model):
  name = models.CharField(max_length=255)
  email = models.CharField(max_length=255)
  mno  = models.CharField(max_length=255)
  password = models.CharField(max_length=255)

  def __str__(self):
      return self.name