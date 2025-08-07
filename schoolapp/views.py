from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Student
import qrcode
import base64
from io import BytesIO

def index(request):
    students = Student.objects.all()
    return render(request, 'schoolapp/student_list.html', {'students': students})

def generate_qr(request, student_id):
    # QR code links to profile page, not just plain text
    student = get_object_or_404(Student, pk=student_id)
    url = request.build_absolute_uri(f"/student/{student.id}/profile/")
    qr = qrcode.make(url)
    
    buffer = BytesIO()
    qr.save(buffer, format='PNG')
    buffer.seek(0)
    qr_image_base64 = base64.b64encode(buffer.getvalue()).decode()

    return render(request, 'schoolapp/student_qr.html', {
        'student': student,
        'qr_image_base64': qr_image_base64
    })

def student_profile(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, 'schoolapp/student_profile.html', {'student': student})

student_url = f"https://your-app-name.onrender.com/student/{Student.id}/"
qr = qrcode.make(student_url)