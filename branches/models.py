from django.db import models

from core.choices import Role


class BranchQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True)

    def for_user(self, user):
        if not user or not getattr(user, "is_authenticated", False):
            return self.none()
        if getattr(user, "role", None) == Role.SUPER_ADMIN:
            return self
        branch_id = getattr(user, "branch_id", None)
        if not branch_id:
            return self.none()
        return self.filter(pk=branch_id)


class BranchManager(models.Manager.from_queryset(BranchQuerySet)):
    pass


class Branch(models.Model):
    code = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=150)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=32, blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = BranchManager()

    class Meta:
        ordering = ["name"]
        indexes = [models.Index(fields=["is_active"], name="branch_active_idx")]

    def __str__(self):
        return f"{self.code} — {self.name}"
