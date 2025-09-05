from django.contrib import admin
from django.utils.html import format_html
from .models import Issue, UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """
    Admin configuration for UserProfile model.
    """
    list_display = ['user', 'points', 'created_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['user__username', 'user__email', 'user__first_name', 'user__last_name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Profile Details', {
            'fields': ('points', 'bio')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    """
    Admin configuration for Issue model.
    Includes filters, search, and custom display methods.
    """
    list_display = ['title', 'reported_by', 'location', 'status_badge', 'created_at']
    list_filter = ['status', 'created_at', 'updated_at', 'reported_by']
    search_fields = ['title', 'description', 'location', 'reported_by__username']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Issue Information', {
            'fields': ('title', 'description', 'location')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Status & Reporter', {
            'fields': ('status', 'reported_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def status_badge(self, obj):
        """
        Display status as a colored badge in the admin list.
        """
        colors = {
            'pending': 'orange',
            'in_progress': 'blue',
            'resolved': 'green',
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def get_queryset(self, request):
        """
        Optimize queries by selecting related objects.
        """
        return super().get_queryset(request).select_related('reported_by')
    
    def save_model(self, request, obj, form, change):
        """
        Automatically set the reporter if not set and user is creating the issue.
        """
        if not change and not obj.reported_by:
            obj.reported_by = request.user
        super().save_model(request, obj, form, change)


# Customize admin site header and title
admin.site.site_header = "Civic Pulse Admin"
admin.site.site_title = "Civic Pulse Admin"
admin.site.index_title = "Welcome to Civic Pulse Administration"