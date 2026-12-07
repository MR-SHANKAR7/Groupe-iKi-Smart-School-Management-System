from types import SimpleNamespace

from django.test import SimpleTestCase

from core.choices import Role
from core.permissions import (
    can_create_branch,
    can_manage_users,
    can_restore_backup,
    can_view_audit,
    can_view_branch,
    is_branch_admin,
    is_super_admin,
)


def user(role, branch_id=None):
    return SimpleNamespace(
        is_authenticated=True, role=role, branch_id=branch_id
    )


class PermissionTests(SimpleTestCase):
    def setUp(self):
        self.super_admin = user(Role.SUPER_ADMIN)
        self.branch_admin = user(Role.BRANCH_ADMIN, branch_id=1)
        self.teacher = user(Role.TEACHER, branch_id=1)
        self.student = user(Role.STUDENT, branch_id=1)

    def test_super_admin_is_the_only_branch_creator(self):
        self.assertTrue(can_create_branch(self.super_admin))
        for other in (self.branch_admin, self.teacher, self.student):
            self.assertFalse(can_create_branch(other))

    def test_branch_visibility_is_scoped(self):
        self.assertTrue(can_view_branch(self.super_admin, 2))
        self.assertTrue(can_view_branch(self.branch_admin, 1))
        self.assertFalse(can_view_branch(self.branch_admin, 2))
        self.assertFalse(can_view_branch(self.teacher, 1))

    def test_admin_capabilities(self):
        self.assertTrue(can_manage_users(self.super_admin))
        self.assertTrue(can_manage_users(self.branch_admin))
        self.assertFalse(can_manage_users(self.teacher))
        self.assertTrue(can_view_audit(self.branch_admin))
        self.assertFalse(can_view_audit(self.student))
        self.assertTrue(can_restore_backup(self.super_admin))
        self.assertFalse(can_restore_backup(self.branch_admin))

    def test_role_predicates(self):
        self.assertTrue(is_super_admin(self.super_admin))
        self.assertFalse(is_super_admin(self.branch_admin))
        self.assertTrue(is_branch_admin(self.branch_admin))
        self.assertFalse(is_branch_admin(self.teacher))
