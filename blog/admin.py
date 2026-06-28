from django.contrib import admin
from .models import Category, Post, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = [
        'title',
        'author',
        'category',
        'status',
        'published_at'
    ]

    list_filter = [
        'status',
        'category',
        'created_at'
    ]

    search_fields = [
        'title',
        'content'
    ]

    prepopulated_fields = {
        'slug': ('title',)
    }

    raw_id_fields = ['author']

    date_hierarchy = 'published_at'

    ordering = ['-published_at']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = [
        'author',
        'post',
        'created_at',
        'is_active'
    ]

    list_filter = [
        'is_active',
        'created_at'
    ]

    search_fields = [
        'body',
        'author__username'
    ]
