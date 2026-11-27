from io import BytesIO
import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from PIL import Image

from .models import Profile


class CoverPhotoUploadTests(TestCase):
    def setUp(self):
        self.media_dir = tempfile.TemporaryDirectory()
        self.settings_override = override_settings(MEDIA_ROOT=self.media_dir.name)
        self.settings_override.enable()
        self.addCleanup(self.settings_override.disable)
        self.addCleanup(self.media_dir.cleanup)

    def test_cover_photo_upload_saves_and_displays_photo(self):
        image_bytes = BytesIO()
        Image.new('RGB', (2, 2), color='blue').save(image_bytes, format='PNG')

        response = self.client.post('/', {
            'cover_photo': SimpleUploadedFile(
                'cover.png',
                image_bytes.getvalue(),
                content_type='image/png',
            ),
        })

        self.assertRedirects(response, '/')
        profile = Profile.objects.get(full_name='Facebook User')
        self.assertTrue(profile.cover_photo.name.startswith('cover_photos/'))

        response = self.client.get('/')
        self.assertContains(response, profile.cover_photo.url)
        self.assertContains(response, 'class="cover-photo"')
        self.assertContains(response, 'id="id_cover_photo"')
