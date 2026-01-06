from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешаем редактировать только владельцу, остальным — только чтение
    """

    def has_object_permission(self, request, view, obj):
        # GET, HEAD, OPTIONS — всегда разрешено
        if request.method in permissions.SAFE_METHODS:
            return True
        # PUT, DELETE — только владелец
        return obj.owner == request.user
