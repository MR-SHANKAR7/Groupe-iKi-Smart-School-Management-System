from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from core.permissions import can_view_audit, is_branch_admin, is_super_admin

from .forms import UserChangeForm, UserCreationForm
from .models import LoginEvent, User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    list_display = ("username", "email", "role", "branch", "is_active")
    list_filter = ("role", "branch", "is_active", "is_staff", "is_superuser")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("username",)
    readonly_fields = ("last_login", "date_joined", "password_changed_at")
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (
            "Informations personnelles",
            {"fields": ("first_name", "last_name", "email")},
        ),
        (
            "Rôle et périmètre",
            {
                "fields": (
                    "role",
                    "branch",
                    "must_change_password",
                    "password_changed_at",
                )
            },
        ),
        ("Préférences", {"fields": ("preferred_language", "theme")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("Dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "first_name",
                    "last_name",
                    "role",
                    "branch",
                    "password1",
                    "password2",
                ),
            },
        ),
    )

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if is_super_admin(request.user):
            return queryset
        return queryset.none()

    def has_module_permission(self, request):
        return is_super_admin(request.user)

    def has_view_permission(self, request, obj=None):
        return is_super_admin(request.user)

    def has_add_permission(self, request):
        return is_super_admin(request.user)

    def has_change_permission(self, request, obj=None):
        return is_super_admin(request.user)

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(LoginEvent)
class LoginEventAdmin(admin.ModelAdmin):
    list_display = (
        "created_at",
        "attempted_identifier",
        "user",
        "branch_code",
        "success",
        "ip_address",
    )
    list_filter = ("success", "branch")
    search_fields = ("attempted_identifier", "user__username", "ip_address")
    readonly_fields = tuple(field.name for field in LoginEvent._meta.fields)
    ordering = ("-created_at",)

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if is_super_admin(request.user):
            return queryset
        if is_branch_admin(request.user):
            return queryset.filter(branch_id=request.user.branch_id)
        return queryset.none()

    def has_module_permission(self, request):
        return can_view_audit(request.user)

    def has_view_permission(self, request, obj=None):
        return can_view_audit(request.user)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
