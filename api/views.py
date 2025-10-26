from django.core.mail import send_mail, BadHeaderError
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def send_email(request):
    data=request.data
    receiver_email = data.get('receiver_email')
    subject = data.get('subject')
    body_text = data.get('body_text')

    if not receiver_email or not subject or not body_text:
        return Response(
            {"error": "Missing required fields."},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        send_mail(
            subject=subject,
            message=body_text,
            from_email=None,  # Uses DEFAULT_FROM_EMAIL from settings.py
            recipient_list=[receiver_email],
            fail_silently=False,
        )
        return Response({"success": "Email sent successfully."}, status=status.HTTP_200_OK)
    except BadHeaderError:
        return Response({"error": "Invalid header found."}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
