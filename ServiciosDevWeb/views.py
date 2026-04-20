from django.shortcuts import render
import datetime
# Create your views here.

from django.http import HttpResponse
from django.template import loader

def index(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render({}, request))

def test(request):
    now = datetime.datetime.now()
    context = {
        'now': now,
    }
    return render(request, 'test.html', context)