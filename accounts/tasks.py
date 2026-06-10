from celery import shared_task
from django.core.mail import send_mail
# from accounts.tasks import weekly_movie_digest

@shared_task
def weekly_movie_digest():
    send_mail(
        subject="Weekly Top Movies 🎬",
        message="Here are this week's top movies...",
        from_email="khizrashoukat40@gmail.com",
        recipient_list=["test@example.com"],
        fail_silently=False,
    )