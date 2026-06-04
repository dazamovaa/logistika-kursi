from django.db import models


class Section(models.Model):
    title_uz = models.CharField(max_length=300, verbose_name="Nomi (UZ)")
    title_ru = models.CharField(max_length=300, blank=True, verbose_name="Nomi (RU)")
    title_en = models.CharField(max_length=300, blank=True, verbose_name="Nomi (EN)")
    description_uz = models.TextField(blank=True, verbose_name="Tavsif (UZ)")
    description_ru = models.TextField(blank=True, verbose_name="Tavsif (RU)")
    description_en = models.TextField(blank=True, verbose_name="Tavsif (EN)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Bo'lim"
        verbose_name_plural = "Bo'limlar"

    def __str__(self):
        return self.title_uz

    def get_title(self, lang='uz'):
        return getattr(self, f'title_{lang}') or self.title_uz

    def get_description(self, lang='uz'):
        return getattr(self, f'description_{lang}') or self.description_uz


class Lesson(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='lessons', verbose_name="Bo'lim")
    title_uz = models.CharField(max_length=300, verbose_name="Nomi (UZ)")
    title_ru = models.CharField(max_length=300, blank=True, verbose_name="Nomi (RU)")
    title_en = models.CharField(max_length=300, blank=True, verbose_name="Nomi (EN)")
    description_uz = models.TextField(blank=True, verbose_name="Qisqa tavsif (UZ)")
    description_ru = models.TextField(blank=True, verbose_name="Qisqa tavsif (RU)")
    description_en = models.TextField(blank=True, verbose_name="Qisqa tavsif (EN)")
    content_uz = models.TextField(blank=True, verbose_name="Matn qo'llanma (UZ)")
    content_ru = models.TextField(blank=True, verbose_name="Matn qo'llanma (RU)")
    content_en = models.TextField(blank=True, verbose_name="Matn qo'llanma (EN)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']
        verbose_name = "Dars"
        verbose_name_plural = "Darslar"

    def __str__(self):
        return f"{self.section.title_uz} — {self.title_uz}"

    def get_title(self, lang='uz'):
        return getattr(self, f'title_{lang}') or self.title_uz

    def get_description(self, lang='uz'):
        return getattr(self, f'description_{lang}') or self.description_uz

    def get_content(self, lang='uz'):
        return getattr(self, f'content_{lang}') or self.content_uz


class LessonFile(models.Model):
    FILE_TYPES = [
        ('video', 'Video'),
        ('slides', 'Slaydlar (PPTX/PDF)'),
        ('pdf', 'PDF hujjat'),
        ('other', 'Boshqa'),
    ]

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='files', verbose_name="Dars")
    title = models.CharField(max_length=200, verbose_name="Fayl nomi")
    file_type = models.CharField(max_length=20, choices=FILE_TYPES, default='other', verbose_name="Fayl turi")
    file = models.FileField(upload_to='lessons/', blank=True, null=True, verbose_name="Fayl")
    video_url = models.URLField(blank=True, verbose_name="Video URL (YouTube)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Fayl"
        verbose_name_plural = "Fayllar"

    def __str__(self):
        return f"{self.lesson.title_uz} — {self.title}"

    def is_youtube(self):
        return 'youtube.com' in self.video_url or 'youtu.be' in self.video_url

    def youtube_embed_url(self):
        url = self.video_url
        if 'youtu.be/' in url:
            video_id = url.split('youtu.be/')[1].split('?')[0]
        elif 'v=' in url:
            video_id = url.split('v=')[1].split('&')[0]
        else:
            return url
        return f"https://www.youtube.com/embed/{video_id}"
