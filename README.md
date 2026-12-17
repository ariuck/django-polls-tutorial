# Django Polls — Django 기본기 정리

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

> [포트폴리오 홈](https://github.com/ariuck) · 이 기본기를 확장한 프로젝트: [drf-fastapi-ai-review-platform](https://github.com/ariuck/drf-fastapi-ai-review-platform) · [vision_action_platform](https://github.com/ariuck/vision_action_platform)

[Django 공식 튜토리얼](https://docs.djangoproject.com/en/stable/intro/tutorial01/)의 투표(polls) 앱을 따라 만들며 **프로젝트 · 앱 구조, URL → View 연결, ORM 모델 · 마이그레이션**을 정리한 학습 저장소입니다.

## 구현 내용

| 단계 | 내용 |
|---|---|
| 프로젝트 · 앱 | `mysite` 프로젝트, `polls` 앱 생성 · 등록 |
| URL · View | `polls/urls.py`를 `include()`로 연결, 함수형 View |
| DB 설정 | SQLite, 시간대 `Asia/Seoul` |
| 모델 | `Question` 1 : N `Choice` (ForeignKey, `on_delete=CASCADE`), `was_published_recently()` |

```mermaid
erDiagram
    Question ||--o{ Choice : has
    Question {
        int id PK
        string question_text
        datetime pub_date
    }
    Choice {
        int id PK
        int question_id FK
        string choice_text
        int votes
    }
```

## 실행

```bash
git clone https://github.com/ariuck/django-polls-tutorial.git
cd django-polls-tutorial
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver      # http://127.0.0.1:8000/polls/
```

## 구조

```text
django-polls-tutorial/
├── manage.py
├── mysite/          # settings · urls
└── polls/           # models · views · urls · admin · migrations
```
