from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>MAGNUM TUTORIALS</h1>
        <h2>Welcome to your JAMB Preparation Platform</h2>
        <p>Learn. Practise. Succeed.</p>
    """)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
]
