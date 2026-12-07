"""Server-side capability checks. Templates never grant access by themselves."""

from core.choices import Role


def _is_authenticated(user):
    return bool(user and getattr(user, "is_authenticated", False))


def is_super_admin(user):
    return _is_authenticated(user) and getattr(user, "role", None) == Role.SUPER_ADMIN


def is_branch_admin(user):
    return _is_authenticated(user) and getattr(user, "role", None) == Role.BRANCH_ADMIN


def can_view_branch(user, branch):
    if is_super_admin(user):
        return True
    branch_id = getattr(branch, "pk", branch)
    return (
        is_branch_admin(user)
        and getattr(user, "branch_id", None) is not None
        and getattr(user, "branch_id", None) == branch_id
    )


def can_create_branch(user):
    return is_super_admin(user)


def can_edit_branch(user):
    return is_super_admin(user)


def can_manage_users(user):
    return is_super_admin(user) or is_branch_admin(user)


def can_view_audit(user):
    return is_super_admin(user) or is_branch_admin(user)


def can_restore_backup(user):
    return is_super_admin(user)
