from django.contrib import admin

from .models import Service, Project, Testimonial, ContactMessage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'service_needed', 'submitted_at', 'is_read']
    list_filter = ['is_read']

admin.site.register(Service)
admin.site.register(Project)
admin.site.register(Testimonial)