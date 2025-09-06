from django.db import models
from django.contrib.auth.models import User
from PIL import Image


# Extending User Model Using a One-To-One Link
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(default='default.jpg', upload_to='profile_images')
    bio = models.TextField()

    def __str__(self):
        return self.user.username

    # resizing images
    def save(self, *args, **kwargs):
        super().save()

        img = Image.open(self.avatar.path)

        if img.height > 100 or img.width > 100:
            new_img = (100, 100)
            img.thumbnail(new_img)
            img.save(self.avatar.path)


class UserPredictModel(models.Model):
    aluminium     = models.FloatField()
    ammonia       = models.FloatField()
    arsenic = models.FloatField()
    barium = models.FloatField()
    cadmium = models.FloatField()
    chloramine = models.FloatField()
    chromium = models.FloatField()
    copper = models.FloatField()
    flouride = models.FloatField()
    bacteria = models.FloatField()
    viruses = models.FloatField()
    lead = models.FloatField()
    nitrates = models.FloatField()
    nitrites = models.FloatField()
    mercury = models.FloatField()
    perchlorate = models.FloatField()
    radium = models.FloatField()
    selenium = models.FloatField()
    silver = models.FloatField()
    uranium = models.FloatField()
    is_safe = models.CharField(max_length=100)  # This will store the prediction result

    def __str__(self):
        return f"Prediction: {self.is_safe}"
    


