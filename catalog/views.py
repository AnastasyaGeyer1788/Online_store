from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib import messages

def home(request):
    return render(request, "catalog/home.html")

def contacts(request):
    """Контроллер для страницы контактов"""
    if request.method == 'POST':
        # Обработка данных формы
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        # Логика обработки
        print(f"Новое сообщение от {name}")
        print(f"Телефон: {phone}")
        print(f"Сообщение: {message}")

        # Сообщение об успехе
        messages.success(request, 'Ваше сообщение успешно отправлено! Мы свяжемся с вами в ближайшее время.')

        # Используем namespace из главного urls.py
        return HttpResponseRedirect(reverse('catalog:contacts'))

    # GET запрос - просто отображаем страницу
    return render(request, "catalog/contacts.html")
