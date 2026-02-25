from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    USER_TYPE=[
        ('Admin', 'Admin'),
        ('Seeker', 'Seeker'),
        ('Employer', 'Employer'),
    ]
    full_name=models.CharField(max_length=100, null=True)
    user_types=models.CharField(max_length=100, null=True, choices=USER_TYPE)
    dp=models.ImageField(null=True, upload_to="pics")

    def __str__(self):
        return self.full_name
    
class RecruitersModel(models.Model):
    user=models.OneToOneField(CustomUser, on_delete=models.CASCADE, null=True, related_name="Recruiters")
    company_name=models.CharField(max_length=100, null=True)
    image=models.ImageField(null=True, upload_to="pics")
    phone=models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.user.username
    
class SeekerModel(models.Model):
    user=models.OneToOneField(CustomUser, on_delete=models.CASCADE, null=True, related_name="Seekers")
    address=models.CharField(max_length=100, null=True)
    image=models.ImageField(null=True, upload_to="pics")
    phone=models.CharField(max_length=100, null=True)
    bio=models.TextField(null=True)

    def __str__(self):
        return self.user.username
    
class JobModel(models.Model):
    title=models.CharField(max_length=100, null=True)
    category=models.CharField(max_length=100, null=True)
    no_openings=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)
    salary=models.DecimalField(max_digits=10, decimal_places=2, null=True)
    address=models.CharField(max_length=100, null=True)
    posted_by=models.ForeignKey(RecruitersModel, on_delete=models.CASCADE, null=True)
    created_at=models.DateField(auto_now_add=True )
    deadline=models.DateField(null=True )

    def __str__(self):
        return self.title
    
class ApplicationModel(models.Model):
    STATUS=[
        ('Pending', 'Pending'),
        ('Shortlisted', 'Shortlisted'),
        ('Confirm', 'Confirm'),
        ('Rejected', 'Rejected'),
    ]
    apply_by=models.ForeignKey(SeekerModel, on_delete=models.CASCADE, null=True)
    applied_at=models.DateField(auto_now_add=True)
    resume=models.FileField(null=True , upload_to="resume")
    status=models.CharField(max_length=100, null=True, choices=STATUS)
    job=models.ForeignKey(JobModel, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"{self.apply_by.user.username}-{self.job.title}"

