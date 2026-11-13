from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    role_choices = (
        ('student', 'Student'),
        ('admin', 'Admin'),
        ('donor', 'Donor'),
    )
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    roleChoices = models.CharField(max_length=10, choices=role_choices, default='student')
    phone=models.CharField(max_length=15, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.username} (role: {self.roleChoices})'


class StudentProfile(models.Model): 
    id = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cnic = models.CharField(max_length=15, unique=True)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    cgpa = models.DecimalField(max_digits=4, decimal_places=2)
    monthly_income = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.TextField(null=True, blank=True)
   

    def __str__(self):
        return f"{self.user.username}'s Student Profile" 


class DonorProfile(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    organization_name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username}'s Donor Profile" 


class Scholarship(models.Model):
    id = models.AutoField(primary_key=True) 
    created_by_user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    eligibility_criteria = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    application_deadline = models.DateField()
    donor = models.ForeignKey(DonorProfile, on_delete=models.CASCADE)
    status_choices = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    )
    status = models.CharField(max_length=10, choices=status_choices, default='active')


    def __str__(self):
        return self.title 


class Application(models.Model):
    id = models.AutoField(primary_key=True)
    scholarship = models.ForeignKey(Scholarship, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    application_date = models.DateField(auto_now_add=True)
    status_choices = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    status = models.CharField(max_length=10, choices=status_choices, default='pending') 
    cgpa = models.DecimalField(max_digits=4, decimal_places=2)
    income = models.DecimalField(max_digits=10, decimal_places=2)
    media = models.FileField(upload_to='applications/', null=True, blank=True)
    def __str__(self):
        return f"Application for {self.scholarship.title} by {self.student.user.username}" 


class application_documents(models.Model):
    id = models.AutoField(primary_key=True)
    application_id = models.ForeignKey(Application, on_delete=models.CASCADE)
    varified_by_id = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    document_type = models.CharField(max_length=100)
    document = models.FileField(upload_to='application_documents/')
    file = models.FileField(upload_to='application_documents/', null=True, blank=True)
    varification_status_choices = (
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
    )
    verification_status = models.CharField(max_length=10, choices=varification_status_choices, default='pending')

    def __str__(self):
        return f"Document for {self.application.scholarship.title} by {self.application.student.user.username}"


class application_status_history(models.Model):
    id = models.AutoField(primary_key=True)
    application_id  = models.ForeignKey(Application, on_delete=models.CASCADE)
    changed_by_id = models.ForeignKey(User, on_delete=models.CASCADE)
    previous_status = models.CharField(max_length=10)
    new_status = models.CharField(max_length=10)
    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Status change for {self.application.scholarship.title} by {self.application.student.user.username} at {self.changed_at}"


class donor_funding(models.Model):
    id = models.AutoField(primary_key=True)
    donor_id = models.ForeignKey(DonorProfile, on_delete=models.CASCADE)
    scholarship_id = models.ForeignKey(Scholarship, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    remaing_amount = models.DecimalField(max_digits=10, decimal_places=2)
    number_of_students = models.IntegerField(default=0)
    preferred_city = models.CharField(max_length=100, null=True, blank=True)
    preferred_district = models.CharField(max_length=100, null=True, blank=True)
    funded_at = models.DateTimeField(auto_now_add=True)
    funded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
    minimum_cgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    preferred_degree = models.CharField(max_length=100, null=True, blank=True)
    maximum_income = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"Funding of {self.total_amount} for {self.scholarship.title} by {self.donor.user.username}"


class funding_match(models.Model):
    id = models.AutoField(primary_key=True)
    funding_id = models.ForeignKey(donor_funding, on_delete=models.CASCADE)
    application_id = models.ForeignKey(Application, on_delete=models.CASCADE)
    matched_at = models.DateTimeField(auto_now_add=True)
    allocated_amount = models.DecimalField(max_digits=10, decimal_places=2)
    selection_method_choices = (
        ('automatic', 'Automatic'),
        ('manual', 'Manual'),
    )
    selection_method = models.CharField(max_length=10, choices=selection_method_choices, default='automatic')
    status_choices = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    status = models.CharField(max_length=10, choices=status_choices, default='pending')

    def __str__(self):
        return f"Match of {self.funding.scholarship.title} with {self.application.scholarship.title} at {self.matched_at}"


class notification(models.Model):
    id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Notification for {self.user.username} at {self.created_at}" 


class MLModelRun(models.Model):

    algorithm = models.CharField(
        max_length=50,
        default='KNN'
    )

    model_version = models.CharField(
        max_length=50,
        default='1.0'
    )

    training_samples = models.PositiveIntegerField(default=0)

    accuracy = models.DecimalField(
        max_digits=5,
        decimal_places=4,
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=False)

    trained_at = models.DateTimeField(auto_now_add=True)

    notes = models.TextField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.algorithm} - Version {self.model_version}"


class MLRecommendation(models.Model):

    application = models.ForeignKey(
        Application,
        on_delete=models.CASCADE,
        related_name='ml_recommendations'
    )

    funding = models.ForeignKey(
        donor_funding,
        on_delete=models.CASCADE,
        related_name='ml_recommendations'
    )

    model_run = models.ForeignKey(
        MLModelRun,
        on_delete=models.CASCADE,
        related_name='recommendations'
    )

    eligibility_score = models.DecimalField(
        max_digits=5,
        decimal_places=4
    )

    predicted_eligible = models.BooleanField(default=False)

    recommendation_reason = models.TextField(
        null=True,
        blank=True
    )

    rank = models.PositiveIntegerField(default=1)

    recommended_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    'application',
                    'funding',
                    'model_run'
                ],
                name='unique_ml_recommendation'
            )
        ]

    def __str__(self):
        return (
            f"Recommendation for "
            f"{self.application.student.user.username}"
        )

    
    