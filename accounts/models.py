from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.db import models
from django.db.models.functions import Lower

from branches.models import Branch
from core.choices import Role, Theme


class UserManager(DjangoUserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", Role.SUPER_ADMIN)
        extra_fields.setdefault("branch", None)
        extra_fields.setdefault("must_change_password", False)
        return super().create_superuser(username, email, password, **extra_fields)


class User(AbstractUser):
    role = models.CharField(
        max_length=20, choices=Role.choices, default=Role.STUDENT
    )
    branch = models.ForeignKey(
        Branch,
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="users",
    )
    must_change_password = models.BooleanField(default=False)
    password_changed_at = models.DateTimeField(null=True, blank=True)
    preferred_language = models.CharField(
        max_length=2,
        choices=[("fr", "Français"), ("ar", "العربية")],
        default="fr",
    )
    theme = models.CharField(
        max_length=5, choices=Theme.choices, default=Theme.LIGHT
    )

    objects = UserManager()

    class Meta:
        verbose_name = "utilisateur"
        verbose_name_plural = "utilisateurs"
        constraints = [
            models.UniqueConstraint(
                Lower("email"),
                condition=~models.Q(email=""),
                name="accounts_user_email_ci_unique",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(role=Role.SUPER_ADMIN, branch__isnull=True)
                    | (
                        ~models.Q(role=Role.SUPER_ADMIN)
                        & models.Q(branch__isnull=False)
                    )
                ),
                name="accounts_user_role_branch_consistency",
            ),
        ]

    def __str__(self):
        return self.email or self.username


class LoginEvent(models.Model):
    attempted_identifier = models.CharField(max_length=254)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="login_events",
    )
    branch = models.ForeignKey(
        Branch,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="login_events",
    )
    branch_code = models.CharField(max_length=32, blank=True)
    branch_name = models.CharField(max_length=150, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    success = models.BooleanField()
    failure_reason = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at"], name="login_event_created_idx"),
            models.Index(
                fields=["user", "-created_at"], name="login_event_user_created_idx"
            ),
        ]

    def __str__(self):
        return f"{self.attempted_identifier} — {'succès' if self.success else 'échec'}"
