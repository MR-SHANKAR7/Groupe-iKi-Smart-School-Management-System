from django.db import models


class Role(models.TextChoices):
    SUPER_ADMIN = "SUPER_ADMIN", "Super Admin"
    BRANCH_ADMIN = "BRANCH_ADMIN", "Admin de branche"
    TEACHER = "TEACHER", "Formateur"
    STUDENT = "STUDENT", "Étudiant"


class Theme(models.TextChoices):
    LIGHT = "light", "Clair"
    DARK = "dark", "Sombre"
