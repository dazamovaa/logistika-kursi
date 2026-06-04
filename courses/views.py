from django.shortcuts import render, get_object_or_404, redirect
from .models import Section, Lesson

LANGUAGES = {
    'uz': {'name': "O'zbek", 'flag': '🇺🇿'},
    'ru': {'name': 'Русский', 'flag': '🇷🇺'},
    'en': {'name': 'English', 'flag': '🇺🇸'},
}


def get_lang(request):
    return request.session.get('lang', 'uz')


def set_language(request):
    lang = request.POST.get('lang', 'uz')
    if lang in LANGUAGES:
        request.session['lang'] = lang
    return redirect(request.POST.get('next', '/'))


def home(request):
    lang = get_lang(request)
    sections = Section.objects.prefetch_related('lessons').all()
    return render(request, 'courses/home.html', {
        'sections': sections,
        'lang': lang,
        'languages': LANGUAGES,
    })


def lesson_detail(request, pk):
    lang = get_lang(request)
    lesson = get_object_or_404(Lesson.objects.prefetch_related('files', 'section'), pk=pk)
    sections = Section.objects.prefetch_related('lessons').all()

    # prev/next lesson
    section_lessons = list(lesson.section.lessons.all())
    idx = next((i for i, l in enumerate(section_lessons) if l.pk == lesson.pk), 0)
    prev_lesson = section_lessons[idx - 1] if idx > 0 else None
    next_lesson = section_lessons[idx + 1] if idx < len(section_lessons) - 1 else None

    return render(request, 'courses/lesson_detail.html', {
        'lesson': lesson,
        'sections': sections,
        'lang': lang,
        'languages': LANGUAGES,
        'current_lesson': lesson,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
    })


def present_mode(request, pk):
    lang = get_lang(request)
    lesson = get_object_or_404(Lesson.objects.prefetch_related('files'), pk=pk)
    return render(request, 'courses/present.html', {
        'lesson': lesson,
        'lang': lang,
        'languages': LANGUAGES,
    })
