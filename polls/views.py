from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from .models import Question, Choice
from django.views import generic
from django.db.models import F
from django.http import HttpResponseRedirect
from django.urls import reverse


# 메인 페이지 (질문 목록)
class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        return Question.objects.order_by("-pub_date")[:5]


# 질문 상세 페이지
class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"
    context_object_name = "question"


# 결과 페이지
class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"
    context_object_name = "question"


# 투표 처리 로직
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # 선택 안 했거나 잘못된 선택 → 에러 메시지와 함께 상세 페이지 다시 보여주기
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        # F 표현식: DB가 직접 votes + 1 계산 (동시 투표에도 안전)
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # 새로고침 중복 투표 방지를 위해 결과 페이지로 리다이렉트
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
