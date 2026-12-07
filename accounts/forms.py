from django.contrib.auth.forms import UserChangeForm as DjangoUserChangeForm
from django.contrib.auth.forms import UserCreationForm as DjangoUserCreationForm

from core.choices import Role

from .models import User


class RoleBranchValidationMixin:
    def clean(self):
        cleaned_data = super().clean()
        role = cleaned_data.get("role")
        branch = cleaned_data.get("branch")
        if role is None:
            return cleaned_data
        if role == Role.SUPER_ADMIN and branch is not None:
            self.add_error(
                "branch", "Un Super Admin ne peut pas être rattaché à une branche."
            )
        if role != Role.SUPER_ADMIN and branch is None:
            self.add_error("branch", "Une branche est obligatoire pour ce rôle.")
        return cleaned_data


class UserCreationForm(RoleBranchValidationMixin, DjangoUserCreationForm):
    class Meta(DjangoUserCreationForm.Meta):
        model = User
        fields = ("username", "email", "first_name", "last_name", "role", "branch")


class UserChangeForm(RoleBranchValidationMixin, DjangoUserChangeForm):
    class Meta(DjangoUserChangeForm.Meta):
        model = User
        fields = "__all__"
