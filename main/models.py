from django.db import models

class Profile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    private_note = models.TextField(blank=True)

    def __str__(self):
        return f'Profile #{self.pk} for {self.user}'
