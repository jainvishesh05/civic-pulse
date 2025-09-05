from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class UserProfile(models.Model):
    """
    Extended user profile for gamification features.
    Links to Django's built-in User model.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    points = models.IntegerField(default=0, help_text="Points earned for reporting issues")
    bio = models.TextField(max_length=500, blank=True, help_text="User's bio/description")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"


class Issue(models.Model):
    """
    Model representing a reported issue in the community.
    Each issue is linked to a user who reported it.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    title = models.CharField(max_length=200, help_text="Brief title of the issue")
    description = models.TextField(help_text="Detailed description of the issue")
    image = models.ImageField(
        upload_to='issue_images/', 
        blank=True, 
        null=True,
        help_text="Optional image showing the issue"
    )
    location = models.CharField(
        max_length=200, 
        help_text="Location where the issue was observed"
    )
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending',
        help_text="Current status of the issue"
    )
    reported_by = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='reported_issues',
        help_text="User who reported this issue"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.get_status_display()}"

    class Meta:
        ordering = ['-created_at']  # Most recent issues first
        verbose_name = "Issue"
        verbose_name_plural = "Issues"

    def get_status_badge_class(self):
        """
        Returns Bootstrap CSS class for status badge styling
        """
        status_classes = {
            'pending': 'badge-warning',
            'in_progress': 'badge-info',
            'resolved': 'badge-success',
        }
        return status_classes.get(self.status, 'badge-secondary')