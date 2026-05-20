from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import job, Application


def job_list(request, category):
    jobs = job.objects.filter(Category__name__iexact=category)
    return render(request, 'job_list.html', {'jobs': jobs, 'category': category})


def job_detail(request, id):
    job_obj = get_object_or_404(job, id=id)
    return render(request, 'job_detail.html', {'job': job_obj})


def apply_job(request, id):
    job_obj = get_object_or_404(job, id=id)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        skills = request.POST.get('skills', '').strip()
        experience = request.POST.get('experience', '').strip()
        resume = request.FILES.get('resume')

        if not all([name, email, phone, skills, experience, resume]):
            messages.error(request, 'Please fill all fields and upload a resume file.')
            return render(request, 'apply.html', {'job': job_obj})

        application = Application.objects.create(
            job=job_obj,
            name=name,
            email=email,
            phone=phone,
            resume=resume,
            skills=skills,
            experience=experience,
        )

        send_mail(
            subject='Thank You for Applying',
            message=(
                f'Hi {name},\n\n'
                f'Thank you for applying for {job_obj.title} at {job_obj.company}. '
                'We have received your application and will be in touch soon.\n\n'
                'Regards, \nSatya Job Portal Team'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=True,
        )

       
        admin_email = getattr(settings, 'ADMIN_EMAIL', settings.DEFAULT_FROM_EMAIL)
        send_mail(
            subject='New Job Application Received',
            message=(
                f'Job: {job_obj.title} ({job_obj.Category.name})\n'
                f'Applicant Name: {name}\n'
                f'Email: {email}\n'
                f'Phone: {phone}\n'
                f'Skills: {skills}\n'
                f'Experience: {experience}\n'
                f'Applied At: {application.created_at}\n'
                f'Resume URL: {application.resume.url if application.resume else "N/A"}\n'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[admin_email],
            fail_silently=True,
        )

        messages.success(request, 'Your application has been submitted successfully. Thank you!')
        return redirect('job_detail', id=job_obj.id)

    return render(request, 'apply.html', {'job': job_obj})





