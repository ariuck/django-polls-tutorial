from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponseRedirect
from django.urls import reverse


# 회원가입: Django 기본 UserCreationForm 사용
def signup(request):
    if request.method == "POST":
        # 사용자가 폼을 제출한 경우 → 입력값으로 폼 생성
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # 새 사용자 계정 DB에 저장
            return HttpResponseRedirect(reverse("login"))  # 로그인 페이지로 이동
    else:
        # 처음 페이지를 열었을 때 (GET) → 빈 폼
        form = UserCreationForm()
    return render(request, "accounts/signup.html", {"form": form})
