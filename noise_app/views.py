from django.shortcuts import render
from django.conf import settings
import os

from .forms import AudioUploadForm
from .utils import apply_filter


def upload_audio(request):
    if request.method == "POST":
        form = AudioUploadForm(request.POST, request.FILES)

        if form.is_valid():
            audio = request.FILES["audio_file"]
            filter_type = form.cleaned_data["filter_type"]

            # Make sure media directory exists
            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

            # Create full file path
            file_path = os.path.join(settings.MEDIA_ROOT, audio.name)

            # Save uploaded audio to media folder
            with open(file_path, "wb+") as destination:
                for chunk in audio.chunks():
                    destination.write(chunk)

            # Apply noise reduction filter
            output_file = apply_filter(file_path, filter_type)

            # Send results to template
            return render(request, "result.html", {
                "original": audio.name,
                "filtered": os.path.basename(output_file)
            })

    else:
        form = AudioUploadForm()

    return render(request, "upload.html", {"form": form})
