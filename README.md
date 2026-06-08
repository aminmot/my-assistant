# AI Document Analysis Platform

A production-style Django backend that demonstrates Django, DRF, JWT authentication,
file upload, NLP processing, TF-IDF, Named Entity Recognition, Sentiment Analysis,
API Design, Webhooks, and LLM Integration.

## Architecture

### Apps

- **accounts/** - User authentication and management
- **documents/** - Document upload and management
- **analysis/** - Analysis results storage
- **webhooks/** - Webhook notification system

### Service Layer

- **services/pdf_service.py** - PDF text extraction
- **services/nlp_service.py** - NLP processing (text cleaning, TF-IDF, sentiment, NER)
- **services/webhook_service.py** - Webhook notification delivery
- **services/llm_service.py** - LLM integration (placeholder)

## API Endpoints

### Authentication

| Method | Endpoint              | Description          |
|--------|-----------------------|----------------------|
| POST   | /api/auth/register/   | Register a new user  |
| POST   | /api/auth/login/      | Login and get JWT    |
| POST   | /api/auth/refresh/    | Refresh access token |

### Documents

| Method | Endpoint                    | Description          |
|--------|-----------------------------|----------------------|
| POST   | /api/documents/             | Upload a document    |
| GET    | /api/documents/             | List user documents  |
| GET    | /api/documents/{id}/        | Get document details |
| DELETE | /api/documents/{id}/        | Delete a document    |

### Analysis

| Method | Endpoint              | Description          |
|--------|-----------------------|----------------------|
| GET    | /api/analysis/{id}/   | Get analysis result  |

### Webhooks

| Method | Endpoint            | Description              |
|--------|---------------------|--------------------------|
| POST   | /api/webhooks/      | Register a webhook       |
| GET    | /api/webhooks/      | List user webhooks       |

## Setup Instructions

### 1. Install Dependencies

```bash
cd my-assistant
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

## Development Phases

### Phase 1: Project Setup

- [x] Create Django Project
- [x] Create Apps
- [x] Configure DRF
- [x] Configure JWT
- [x] Configure Media Storage

### Phase 2: Authentication

- [ ] Register Endpoint (partial - view created)
- [ ] Login Endpoint (partial - view created)
- [ ] JWT Refresh (partial - view created)
- [ ] Test endpoints

### Phase 3: Documents

- [x] Document Model
- [x] Serializer
- [x] Upload API
- [x] List API
- [x] Detail API
- [x] Delete API

### Phase 4: PDF Processing

- [ ] Install PyMuPDF
- [ ] Extract Text
- [ ] Save Extracted Text

### Phase 5: NLP

- [ ] Text Cleaning
- [ ] Lowercase
- [ ] Regex Cleaning
- [ ] Stopwords Removal
- [ ] Lemmatization

### Phase 6: Analysis

- [ ] TF-IDF Keywords
- [ ] Sentiment Analysis
- [ ] Named Entity Recognition
- [ ] Save Results

### Phase 7: Documentation

- [ ] Swagger/OpenAPI
- [ ] API Examples

### Phase 8: Webhooks

- [x] Webhook Model
- [x] Webhook Registration API
- [ ] Webhook Trigger

### Phase 9: LLM Integration

- [ ] OpenAI Integration
- [ ] Ollama Integration
- [ ] Ask Document Endpoint

## Project Structure

```
my-assistant/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── ai_document_platform/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── accounts/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── documents/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── analysis/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── webhooks/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
└── services/
    ├── __init__.py
    ├── pdf_service.py
    ├── nlp_service.py
    ├── webhook_service.py
    └── llm_service.py