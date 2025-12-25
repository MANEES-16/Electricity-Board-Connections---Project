from django.db import models

# Create your models here.
from django.db import models

class Applicant(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    region = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    pincode = models.IntegerField()
    connection_type = models.CharField(max_length=20)
    id_proof = models.CharField(max_length=20)
    id_number = models.CharField(max_length=50)
    category = models.CharField(max_length=20)
    load = models.IntegerField()
    application_date = models.DateField()
    pdf_file = models.FileField(upload_to="pdf/", null=True, blank=True)

    def __str__(self):
        return self.name
