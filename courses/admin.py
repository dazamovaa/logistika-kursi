from django.contrib import admin
from .models import Section, Lesson, LessonFile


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
