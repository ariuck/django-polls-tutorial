# Django Polls — Django 기본기 정리

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)

> [포트폴리오 홈](https://github.com/ariuck) · 이 기본기를 확장한 프로젝트: [drf-fastapi-ai-review-platform](https://github.com/ariuck/drf-fastapi-ai-review-platform) · [vision_action_platform](https://github.com/ariuck/vision_action_platform)

[Django 공식 튜토리얼](https://docs.djangoproject.com/en/stable/intro/tutorial01/)의 투표(polls) 앱을 끝까지 만들고, **회원가입 · 로그인**을 직접 추가한 학습 저장소입니다.
프로젝트 · 앱 구조, URL → View → Template 흐름, ORM 모델 · 마이그레이션, Generic View, Django 인증을 정리했습니다.

## 구현 내용

| 단계 | 내용 |
|---|---|
| 프로젝트 · 앱 | `mysite` 프로젝트, `polls` · `accounts` 앱 |
| 모델 | `Question` 1 : N `Choice` (ForeignKey, `on_delete=CASCADE`), `was_published_recently()` |
| View | 목록 · 상세 · 결과는 Generic View(`ListView`, `DetailView`), 투표는 함수형 View |
| URL | `app_name = "polls"` 네임스페이스, `reverse("polls:results")`로 URL 하드코딩 제거 |
| Template · Static | `base.html` 상속 + header · footer 분리, 페이지별 CSS, 공통 `templates/` · `static/` 폴더 |
| 회원 기능 | `UserCreationForm` 회원가입, `django.contrib.auth.urls` 로그인 · 로그아웃, 로그인/로그아웃 후 목록으로 이동 |

## 투표 처리

```mermaid
sequenceDiagram
    actor U as 사용자
    participant V as vote()
    participant DB as SQLite

    U->>V: POST /polls/{id}/vote/ (choice)
    alt 선택 안 함 · 없는 선택지
        V-->>U: 상세 화면 + 오류 메시지
    else 정상
        V->>DB: votes = F("votes") + 1
        V-->>U: 302 → /polls/{id}/results/
    end
```

- **`F("votes") + 1`** — 값을 파이썬으로 읽어 더하지 않고 DB가 직접 계산해, 두 사람이 동시에 투표해도 한 표가 사라지지 않습니다.
- **POST 후 리다이렉트** — 결과 화면에서 새로고침해도 같은 투표가 다시 전송되지 않습니다.

## 화면 · URL

| URL | 화면 |
|---|---|
| `/polls/` | 최근 질문 5개 |
| `/polls/<id>/` | 질문 상세 · 투표 |
| `/polls/<id>/results/` | 투표 결과 |
| `/accounts/signup/` | 회원가입 |
| `/accounts/login/` · `/accounts/logout/` | 로그인 · 로그아웃 (로그아웃은 header의 POST 폼) |
| `/admin/` | 질문 · 선택지 관리 |

## 데이터 모델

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
python manage.py createsuperuser   # /admin/ 에서 질문 · 선택지 등록
python manage.py runserver         # http://127.0.0.1:8000/polls/
```

## 구조

```text
django-polls-tutorial/
├── manage.py
├── mysite/                   # settings · urls (accounts · auth URL 연결)
├── polls/
│   ├── models.py             # Question · Choice
│   ├── views.py              # IndexView · DetailView · ResultsView · vote
│   ├── urls.py               # polls 네임스페이스
│   ├── migrations/
│   ├── templates/polls/      # base · header · footer · index · detail · results
│   └── static/polls/         # index.css · detail.css
├── accounts/                 # 회원가입 View · URL
├── templates/                # accounts/signup · registration/login · logged_out
└── static/accounts/          # 회원 화면 CSS
```
