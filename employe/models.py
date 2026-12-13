from django.db import models

class Department(models.Model):
    title = models.CharField(max_length=100)

    is_Active = models.IntegerField(
        choices=[
            (1, 'Active'),
            (0, 'Inactive')
        ],
        default=1
    )

    def __str__(self):
        return self.title


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name
