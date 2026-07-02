import os
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Project, Testimonial
from .forms import ContactForm

def home(request):
    services = Service.objects.all().order_by('order')[:6]
    testimonials = Testimonial.objects.all().order_by('-date')[:3]
    return render(request, 'core/home.html', {
        'services': services,
        'testimonials': testimonials
    })

def services(request):
    services = Service.objects.all().order_by('order')
    why_us = [
        {'icon': 'fas fa-shield-alt', 'title': 'Licensed & Certified', 'desc': 'Fully certified electricians you can trust with any job.'},
        {'icon': 'fas fa-clock',      'title': 'On-Time Delivery',     'desc': 'We respect your time and always meet deadlines.'},
        {'icon': 'fas fa-dollar-sign','title': 'Affordable Rates',     'desc': 'Top quality work at the most competitive prices.'},
        {'icon': 'fas fa-headset',    'title': '24/7 Support',         'desc': 'We are always available whenever you need us.'},
    ]
    return render(request, 'core/services.html', {'services': services, 'why_us': why_us})
def about(request):
    return render(request, 'core/about.html')

def gallery(request):
    projects = Project.objects.all().order_by('-date_completed')
    return render(request, 'core/gallery.html', {'projects': projects})

def testimonials(request):
    testimonials = Testimonial.objects.all().order_by('-date')
    return render(request, 'core/testimonials.html', {'testimonials': testimonials})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            recipient = os.getenv('CONTACT_EMAIL', 'your-email@example.com')
            try:
                send_mail(
                    subject=f'New contact message from {contact_message.name}',
                    message=(
                        f'Name: {contact_message.name}\n'
                        f'Email: {contact_message.email}\n'
                        f'Phone: {contact_message.phone or "N/A"}\n'
                        f'Service Needed: {contact_message.service_needed or "N/A"}\n\n'
                        f'Message:\n{contact_message.message}'
                    ),
                    from_email=os.getenv('DEFAULT_FROM_EMAIL', 'webmaster@localhost'),
                    recipient_list=[recipient],
                    fail_silently=False,
                )
            except Exception:
                messages.warning(request, 'Message saved, but email could not be sent at this time.')
            else:
                messages.success(request, "Message sent! We'll get back to you shortly.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})

# Create your views here.
