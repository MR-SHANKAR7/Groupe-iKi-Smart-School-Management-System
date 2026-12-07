from django.db import models

from core.choices import Role


class BranchScopedQuerySet(models.QuerySet):
    """Base queryset for models carrying a direct branch_id column."""

    branch_field = "branch_id"

    def for_branch(self, branch):
        if branch is None:
            return self.none()
        return self.filter(**{self.branch_field: getattr(branch, "pk", branch)})

    def for_user(self, user):
        if not user or not getattr(user, "is_authenticated", False):
            return self.none()
        if getattr(user, "role", None) == Role.SUPER_ADMIN:
            return self
        branch_id = getattr(user, "branch_id", None)
        if not branch_id:
            return self.none()
        return self.filter(**{self.branch_field: branch_id})
