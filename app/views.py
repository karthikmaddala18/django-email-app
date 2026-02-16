from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import Register
from .models import Contact

def register_view(request):
    context = {}

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')

        if name and email:
            # Save to database
            user = Register.objects.create(name=name, email=email)

            try:
                send_mail(
                    'Welcome to Our Platform',
                    'Hello, your registration is successful.',
                    settings.EMAIL_HOST_USER,
                    [email],
                    fail_silently=False,
                )
                context['result'] = 'Registration successful & email sent!'
            except Exception as e:
                context['result'] = f'User saved but email failed: {e}'
        else:
            context['result'] = 'All fields are required'

    return render(request, "register.html", context)


def contact_view(request):
    context = {}

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        if name and email and message:
            # Save to database
            Contact.objects.create(
                name=name,
                email=email,
                message=message
            )

            try:
                send_mail(
                    "New Contact Query",
                    f"Message from {name}\nEmail: {email}\n\nMessage:\n{message}",
                    settings.EMAIL_HOST_USER,
                    [settings.EMAIL_HOST_USER],  # Admin receives mail
                    fail_silently=False,
                )
                context["result"] = "Message sent successfully!"
            except Exception as e:
                context["result"] = f"Saved but email failed: {e}"
        else:
            context["result"] = "All fields are required."

    return render(request, "contact.html", context)