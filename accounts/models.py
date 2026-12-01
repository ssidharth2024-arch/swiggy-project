from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """
    OOP Concept: Composition and 1-to-1 Relationship
    Extends standard Django User model with delivery address and contact info.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, default='New Delhi')
    pincode = models.CharField(max_length=10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile for {self.user.username}"

    # OOP Concept: Encapsulation
    @property
    def full_address(self):
        parts = [self.address, self.city, self.pincode]
        return ", ".join([p.strip() for p in parts if p and p.strip()])


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Signal receiver: Ensures a UserProfile is created automatically whenever a new User registers.
    """
    if created:
        UserProfile.objects.create(user=instance)
    else:
        # Save profile if it exists, or create it if missing
        UserProfile.objects.get_or_create(user=instance)
