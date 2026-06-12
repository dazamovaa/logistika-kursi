from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def title_lang(obj, lang):
    return obj.get_title(lang)


@register.filter
def desc_lang(obj, lang):
    return obj.get_description(lang)


@register.filter
def content_lang(obj, lang):
    return obj.get_content(lang)


@register.filter
def pptx_slides_html(lesson_file):
    """Extract PPTX slides and return HTML cards."""
    if not lesson_file.file:
        return mark_safe('<p>No file.</p>')
    try:
        from pptx import Presentation
        prs = Presentation(lesson_file.file.path)
        cards = []
        for i, slide in enumerate(prs.slides):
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
            if not shape_data:
                continue
            shape_data.sort(key=lambda x: -x[0])
            title = shape_data[0][1]
            body = [t for _, t in shape_data[1:]]
            body_html = ''.join(
                f'<p>{line.replace(chr(10), "<br>")}</p>'
                for line in body if line.strip()
            )
            cards.append(
                f'<div class="pptx-card">'
                f'<div class="pptx-card-num">Slide {i+1}</div>'
                f'<h4 class="pptx-card-title">{title}</h4>'
                f'<div class="pptx-card-body">{body_html}</div>'
                f'</div>'
            )
        return mark_safe(
            '<div class="pptx-cards-grid">' + ''.join(cards) + '</div>'
        )
    except Exception as e:
        return mark_safe(f'<p class="pptx-error">Error loading slides: {e}</p>')
