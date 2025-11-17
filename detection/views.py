import cv2, os, uuid
import numpy as np
from django.conf import settings
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import Event
from .inference import predict_label


def camera_page(request):
    return render(request, 'detection/camera.html')


def dashboard_page(request):
    events = Event.objects.all().order_by('-created_at')[:200]
    return render(request, 'detection/dashboard.html', {'events': events})


@csrf_exempt
@authentication_classes([])      # Disable SessionAuthentication → disables CSRF
@permission_classes([AllowAny])  # Allow all requests
@api_view(['POST'])              # DRF POST endpoint
def detect_mask(request):

    try:
        file = request.FILES.get('frame')
        if not file:
            return Response({"error": "No frame"}, status=400)

        # Convert bytes → numpy image
        data = file.read()
        arr = np.frombuffer(data, np.uint8)
        bgr = cv2.imdecode(arr, cv2.IMREAD_COLOR)

        # Predict
        label, conf = predict_label(bgr)
        allowed = (label == "no_mask")

        # Save image
        img_dir = os.path.join(settings.MEDIA_ROOT, 'events')
        os.makedirs(img_dir, exist_ok=True)

        fname = f"{uuid.uuid4().hex}.jpg"
        fpath = os.path.join(img_dir, fname)
        cv2.imwrite(fpath, bgr)
        relpath = f"events/{fname}"

        # Save event in DB
        Event.objects.create(
            label=label,
            confidence=conf,
            allowed=allowed,
            image_path=relpath
        )

        return Response({
            "label": label,
            "confidence": float(conf),
            "allowed": allowed,
            "image": relpath
        })

    except Exception as e:
        return Response({"error": str(e)}, status=500)
