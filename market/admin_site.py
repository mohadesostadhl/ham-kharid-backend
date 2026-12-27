from django.contrib.admin import AdminSite
from django.contrib.admin.forms import AdminAuthenticationForm
from django.core.exceptions import ValidationError


class SellerAuthenticationForm(AdminAuthenticationForm):
    def confirm_login_allowed(self, user):
        if not user.is_active or not (user.is_staff or user.role == "seller"):
            raise ValidationError("این بخش ویژهٔ فروشندگان و مدیران فعال است.", code="invalid_login")


class MarketplaceAdminSite(AdminSite):
    login_form = SellerAuthenticationForm

    def has_permission(self, request):
        user = request.user
        return user.is_active and (user.is_staff or getattr(user, "role", None) == "seller")
