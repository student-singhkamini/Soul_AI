from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone






class JournalEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.CharField(max_length=50, blank=True, null=True)
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Journal by {self.user.username} on {self.created_at.strftime('%Y-%m-%d %H:%M')}"


    


class ChatHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    user_message = models.TextField()
    bot_reply = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.timestamp}"


class MoodTracking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.CharField(max_length=50)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mood}"


class DailyReflection(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.CharField(max_length=50)
    entry_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)



class SurveyResponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    college = models.CharField(max_length=255)

    # Behavioural + Emotional Indicators (numeric values)
    anxious_without_phone = models.IntegerField(default=0)
    need_more_usage = models.IntegerField(default=0)
    lose_track_of_time = models.IntegerField(default=0)
    irritable_without_phone = models.IntegerField(default=0)
    failed_to_cut_down = models.IntegerField(default=0)

    # Impact on daily life
    affected_academics = models.IntegerField(default=0)
    less_physical_activity = models.IntegerField(default=0)
    concentration_difficulty = models.IntegerField(default=0)
    relationship_issues = models.IntegerField(default=0)

    # Self perception
    consider_addicted = models.IntegerField(default=0)
    use_to_escape = models.IntegerField(default=0)

    comments = models.TextField(blank=True, null=True)
    total_score = models.IntegerField(default=0)
    addiction_level = models.CharField(max_length=50, blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.total_score}"

