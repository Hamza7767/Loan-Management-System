from django.db import models

# Create your models here.

from django.db import models


class Loan(models.Model):

    LOAN_TYPES = [
        ('home', 'Home Loan'),
        ('car', 'Car Loan'),
        ('business', 'Business Loan'),
        ('education', 'Education Loan'),
    ]

    applicant_name = models.CharField(max_length=100)

    loan_type = models.CharField(
        max_length=20,
        choices=LOAN_TYPES
    )

    loan_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    duration_months = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.applicant_name
