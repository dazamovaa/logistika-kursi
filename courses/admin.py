from django.contrib import admin
from .models import Section, Lesson, LessonFile, Quiz, Question


class LessonFileInline(admin.TabularInline):
    model = LessonFile
    extra = 1
    fields = ['title', 'file_type', 'file', 'video_url', 'order']


class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 0
    show_change_link = True
    fields = ['title_uz', 'title_ru', 'title_en', 'order']


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ['order', 'title_uz', 'title_ru', 'title_en']
    list_editable = ['title_uz']
    ordering = ['order']
    inlines = [LessonInline]
    fieldsets = [
        ('O\'zbek', {'fields': ['title_uz', 'description_uz']}),
        ('Русский', {'fields': ['title_ru', 'description_ru']}),
        ('English', {'fields': ['title_en', 'description_en']}),
        ('Tartib', {'fields': ['order']}),
    ]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['order', 'title_uz', 'section']
    list_filter = ['section']
    ordering = ['section__order', 'order']
    inlines = [LessonFileInline]
    fieldsets = [
        ('Bo\'lim va tartib', {'fields': ['section', 'order']}),
        ('O\'zbek', {'fields': ['title_uz', 'description_uz', 'content_uz']}),
        ('Русский', {'fields': ['title_ru', 'description_ru', 'content_ru']}),
        ('English', {'fields': ['title_en', 'description_en', 'content_en']}),
    ]


@admin.register(LessonFile)
class LessonFileAdmin(admin.ModelAdmin):
    list_display = ['title', 'file_type', 'lesson']
    list_filter = ['file_type', 'lesson__section']


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 2
    fields = ['order', 'text_uz', 'opt_a_uz', 'opt_b_uz', 'opt_c_uz', 'opt_d_uz', 'correct']


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['lesson', 'title_uz', 'question_count']
    inlines = [QuestionInline]

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = "Savollar soni"


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['order', 'text_uz', 'correct', 'quiz']
    list_filter = ['quiz__lesson__section', 'correct']
    ordering = ['quiz', 'order']
    fieldsets = [
        ('Savol', {'fields': ['quiz', 'order', 'text_uz', 'text_ru', 'text_en']}),
        ('A javob', {'fields': ['opt_a_uz', 'opt_a_ru', 'opt_a_en']}),
        ('B javob', {'fields': ['opt_b_uz', 'opt_b_ru', 'opt_b_en']}),
        ('C javob (ixtiyoriy)', {'fields': ['opt_c_uz', 'opt_c_ru', 'opt_c_en']}),
        ('D javob (ixtiyoriy)', {'fields': ['opt_d_uz', 'opt_d_ru', 'opt_d_en']}),
        ("To'g'ri javob", {'fields': ['correct']}),
    ]
