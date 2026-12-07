from django.contrib.auth.models import AnonymousUser
from django.test import TestCase

from accounts.models import User
from branches.models import Branch


class BranchScopingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.branch_a = Branch.objects.create(code="TNG", name="Branche A")
        cls.branch_b = Branch.objects.create(code="KEN", name="Branche B")
        cls.super_admin = User.objects.create_superuser(
            "root", "root@example.invalid", "TestPass-12345"
        )
        cls.branch_admin = User.objects.create_user(
            "admin-a",
            email="admin-a@example.invalid",
            password="TestPass-12345",
            role="BRANCH_ADMIN",
            branch=cls.branch_a,
        )
        cls.teacher = User.objects.create_user(
            "teacher-a",
            email="teacher-a@example.invalid",
            password="TestPass-12345",
            role="TEACHER",
            branch=cls.branch_a,
        )
        cls.student = User.objects.create_user(
            "student-a",
            email="student-a@example.invalid",
            password="TestPass-12345",
            role="STUDENT",
            branch=cls.branch_a,
        )

    def test_super_admin_sees_every_branch(self):
        self.assertEqual(Branch.objects.for_user(self.super_admin).count(), 2)

    def test_branch_users_see_only_their_branch(self):
        for user in (self.branch_admin, self.teacher, self.student):
            with self.subTest(role=user.role):
                self.assertQuerySetEqual(
                    Branch.objects.for_user(user), [self.branch_a]
                )

    def test_anonymous_sees_no_branch(self):
        self.assertFalse(Branch.objects.for_user(AnonymousUser()).exists())

    def test_active_filter_excludes_disabled_branch(self):
        self.branch_b.is_active = False
        self.branch_b.save(update_fields=["is_active"])
        self.assertQuerySetEqual(Branch.objects.active(), [self.branch_a])
