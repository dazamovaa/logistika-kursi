from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from .models import Section, Lesson, LessonFile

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
        'lesson_index': idx + 1,
        'section_total': len(section_lessons),
    })


def slides_view(request, file_pk):
    """Render a PPTX file as a standalone HTML slide viewer."""
    lf = get_object_or_404(LessonFile, pk=file_pk, file_type='slides')
    slides = []
    try:
        from pptx import Presentation
        prs = Presentation(lf.file.path)
        for i, slide in enumerate(prs.slides):
            # collect (max_font_size, text) for each shape
            shape_data = []
            for shape in slide.shapes:
                if not shape.has_text_frame:
                    continue
                text = shape.text_frame.text.strip()
                if not text:
                    continue
                max_size = 0
                for para in shape.text_frame.paragraphs:
                    for run in para.runs:
                        if run.font.size:
                            max_size = max(max_size, run.font.size)
                shape_data.append((max_size, text))
            # largest font size → title
            if shape_data:
                shape_data.sort(key=lambda x: -x[0])
                title_text = shape_data[0][1]
                body_lines = [t for _, t in shape_data[1:]]
            else:
                title_text = ''
                body_lines = []
            slides.append({'num': i + 1, 'title': title_text, 'body': body_lines})
    except Exception as e:
        slides = [{'num': 1, 'title': 'Error', 'body': [str(e)]}]

    html = _render_slides_html(lf.title, slides)
    return HttpResponse(html, content_type='text/html')


def _render_slides_html(title, slides):
    slide_cards = ''
    for s in slides:
        body_html = ''
        for line in s['body']:
            for part in line.split('\n'):
                part = part.strip()
                if part:
                    body_html += f'<p>{part}</p>'
        slide_cards += f'''
<div class="slide-card">
  <div class="slide-num">Slide {s["num"]}</div>
  {"<h3>" + s["title"] + "</h3>" if s["title"] else ""}
  <div class="slide-body">{body_html}</div>
</div>'''

    return f'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{font-family:'Segoe UI',system-ui,sans-serif;background:#f0f4f8;padding:20px;}}
.slides-wrap{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px;max-width:1200px;margin:0 auto;}}
.slide-card{{
  background:#fff;border-radius:12px;padding:24px;
  border:1px solid #d8e2ee;
  box-shadow:0 2px 8px rgba(0,0,0,0.07);
  transition:box-shadow .2s;
}}
.slide-card:hover{{box-shadow:0 6px 20px rgba(26,102,204,0.14);}}
.slide-num{{font-size:10px;font-weight:700;color:#7888a0;text-transform:uppercase;letter-spacing:.6px;margin-bottom:8px;}}
.slide-card h3{{font-size:15px;font-weight:700;color:#1a3a6b;margin-bottom:12px;line-height:1.4;}}
.slide-body p{{font-size:12.5px;color:#3d4f68;line-height:1.75;margin-bottom:6px;}}
.slide-body p:last-child{{margin-bottom:0;}}
</style>
</head>
<body>
<div class="slides-wrap">{slide_cards}</div>
</body>
</html>'''


def search_view(request):
    lang = get_lang(request)
    query = request.GET.get('q', '').strip()
    results = []
    if query:
        results = Lesson.objects.select_related('section').filter(
            Q(title_uz__icontains=query) |
            Q(title_ru__icontains=query) |
            Q(title_en__icontains=query) |
            Q(description_uz__icontains=query) |
            Q(description_ru__icontains=query) |
            Q(description_en__icontains=query)
        ).order_by('section__order', 'order')
    return render(request, 'courses/search_results.html', {
        'query': query,
        'results': results,
        'sections': Section.objects.prefetch_related('lessons').all(),
        'lang': lang,
        'languages': LANGUAGES,
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def present_mode(request, pk):
    lang = get_lang(request)
    lesson = get_object_or_404(Lesson.objects.prefetch_related('files'), pk=pk)
    return render(request, 'courses/present.html', {
        'lesson': lesson,
        'lang': lang,
        'languages': LANGUAGES,
    })
