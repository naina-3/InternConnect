
from django.db import models
from django.contrib.auth.models import User


# 1. Users Table (Previously Student Table)
class Users(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    college = models.CharField(max_length=100)
    course = models.CharField(max_length=50)

    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


# 2. Company Table
class Company(models.Model):

    name = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    location = models.CharField(max_length=100)
    website = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


# 3. Internship Table
class Internship(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='internships'
    )

    title = models.CharField(max_length=150)
    description = models.TextField()
    duration = models.CharField(max_length=50)

    stipend = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        db_default=0
    )

    location = models.CharField(max_length=100)
    mode = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(stipend__gte=0),
                name='stipend_non_negative'
            ),
            models.CheckConstraint(
                condition=~models.Q(duration=''),
                name='duration_not_empty'
            )
        ]

    def __str__(self):
        return self.title


# 4. Skill Table
class Skill(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


# 5. Application Table
class Application(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='applications',
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    college = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    internship = models.CharField(max_length=100)
    mode = models.CharField(max_length=20)
    skills = models.TextField()

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


# 6. ApplicationSkill Junction Table
class ApplicationSkill(models.Model):

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name='application_skills'
    )

    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name='skill_applications'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['application', 'skill'],
                name='unique_application_skill'
            )
        ]

    def __str__(self):
        return f"{self.application.name} - {self.skill.name}"
