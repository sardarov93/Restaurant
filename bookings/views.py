from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test, login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from .forms import BookingForm
from .models import Booking


# 📌 Форма бронирования
def booking_view(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            messages.success(request, "🎉 Ваша бронь успешно создана!")
            return redirect("booking_success", booking_id=booking.id)
    else:
        form = BookingForm()
    return render(request, "booking.html", {"form": form})


# 📌 Успешное бронирование
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, "booking_success.html", {"booking": booking})


# 📌 Список бронирований (только для администратора)
@user_passes_test(lambda u: u.is_superuser)
def booking_list(request):
    bookings = Booking.objects.all().order_by("-created_at")
    return render(request, "booking_list.html", {"bookings": bookings})


# 📌 Подтверждение брони админом
@user_passes_test(lambda u: u.is_superuser)
def confirm_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = "confirmed"
    booking.handled_by = request.user
    booking.save()
    messages.success(request, f"✅ Бронь {booking.name} подтверждена!")
    return redirect("booking_list")


# 📌 Регистрация пользователя
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "✅ Аккаунт создан! Добро пожаловать!")
            return redirect("booking")
    else:
        form = UserCreationForm()
    return render(request, "register.html", {"form": form})