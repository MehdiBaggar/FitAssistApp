from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from datetime import date
class User(AbstractUser):
    SEX_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),

    ]
    ACTIVITY_LEVEL_CHOICES = [
        ('NVA', 'Not Very Active'),
        ('LA', 'Lightly Active'),
        ('A', 'Active'),
        ('VA', 'Very Active'),
    ]
    Training_Choices = [
        (1, 'Daily'),
        (2, '2 days per week'),
        (3, '3 days per week'),
        (4, '4 days per week'),
        (5, '5 days per week'),
        (6, '6 days per week'),
        (7, '7 days per week'),
    ]
    TRAINING_PLAN_CHOICES = [
        ('bro_split', 'Bro-Split'),
        ('push_pull_legs', 'Push-Pull-Legs'),
        ('upper_lower_split', 'Upper-Lower Split'),
        ('body_part_split', 'Body Part Split'),
        ('custom', 'Custom Plan'),
    ]

    height = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    date_of_birth = models.DateField(default=date.today)
    sex = models.CharField(max_length=1, choices=SEX_CHOICES,null=True)
    training_plan = models.CharField(max_length=20, choices=TRAINING_PLAN_CHOICES, default='bro_split',null=True, blank=True)
    training_frequency = models.IntegerField(default=1,choices=Training_Choices)
    goal_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    health_conditions = models.TextField(null=True, blank=True)
    activity_level = models.CharField(max_length=3, choices=ACTIVITY_LEVEL_CHOICES, null=True, blank=True)
    weekly_plan = models.JSONField(default=dict, blank=True, null=True)
    groups = models.ManyToManyField(Group, related_name='user_custom_set', blank=True)
    user_permissions = models.ManyToManyField(Permission, related_name='user_custom_set', blank=True)