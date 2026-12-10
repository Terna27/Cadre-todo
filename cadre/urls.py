from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponse
from django.urls import path
from django.views.decorators.http import require_safe
from django.views.generic import RedirectView

from accounts.forms import EmailLoginForm
from accounts.views import lists, signup


@require_safe
def health(request):
    return HttpResponse("ok\n", content_type="text/plain")


urlpatterns = [
    path("healthz/", health, name="health"),
    path("", RedirectView.as_view(pattern_name="lists"), name="home"),
    path("login/", LoginView.as_view(
        template_name="login.html", authentication_form=EmailLoginForm,
        redirect_authenticated_user=True,
    ), name="login"),
    path("signup/", signup, name="signup"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("lists/", lists, name="lists"),
]
