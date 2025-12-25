from django.shortcuts import render

# Create your views here.
import pandas as pd
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Applicant

@api_view(['POST'])
def upload_csv(request):
    csv_file = request.FILES.get('file')
    df = pd.read_csv(csv_file)

    for _, row in df.iterrows():
        Applicant.objects.create(
            name=row['name'],
            gender=row['gender'],
            region=row['region'],
            state=row['state'],
            pincode=row['pincode'],
            connection_type=row['connection_type'],
            id_proof=row['id_proof'],
            id_number=row['id_number'],
            category=row['category'],
            load=row['load'],
            application_date=row['application_date']
        )

    return Response({"message": "CSV Uploaded Successfully"})
