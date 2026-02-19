from django.shortcuts import render
from apps.base.models import MyBaseInfo

def dark_view(request):
    my_base_info = MyBaseInfo.objects.first()
    return render(request, 'dark.html', {'my_base_info': my_base_info})
