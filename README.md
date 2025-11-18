# MSME Video Pitch Generator

Transform text-based business proposals into compelling 30-60 second video pitches automatically. This platform democratizes access to professional video content for underserved MSMEs (Micro, Small, and Medium Enterprises) in Sindh, Pakistan.

## Features

### Core Features
- **Text-to-Video Generation**: Convert business plans and feasibility reports into professional video pitches
- **Industry Templates**: Pre-built templates for manufacturing, agriculture, services, and retail
- **AI Script Generation**: Automatic script creation from uploaded PDFs using Claude AI
- **Bilingual Support**: English and Urdu (Roman script) language options
- **Brand Customization**: Logo overlay and custom color schemes
- **Multiple Video Lengths**: 30s, 60s, and 2-minute options

### Technical Features
- PDF document parsing and information extraction
- Claude API integration for intelligent script generation
- Google Veo 3.1 API for video generation
- JWT-based authentication
- Async video processing with background tasks

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens with refresh mechanism
- **Task Queue**: Celery with Redis
- **AI APIs**: Anthropic Claude, Google Veo 3.1

### Frontend
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Forms**: React Hook Form

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose (optional)

### Environment Setup

1. Clone the repository:
```bash
git clone https://github.com/your-repo/msme-video-pitch-generator.git
cd msme-video-pitch-generator
```

2. Set up backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
```

3. Set up frontend:
```bash
cd frontend
npm install
```

4. Set up database:
```bash
# Create PostgreSQL database
createdb msme_video_pitch

# Run migrations (from backend directory)
alembic upgrade head

# Seed templates
python -m app.db.seed_templates
```

### Running the Application

#### Option 1: Docker Compose (Recommended)
```bash
docker-compose up -d
```

#### Option 2: Manual Setup

Terminal 1 - Backend:
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

Access the application:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## API Configuration

### Required API Keys

Add these to your `backend/.env` file:

```env
# Claude API (for script generation)
ANTHROPIC_API_KEY=your-anthropic-api-key

# Google Veo API (for video generation)
GOOGLE_API_KEY=your-google-api-key

# Database
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/msme_video_pitch

# JWT Secret
SECRET_KEY=your-secret-key-change-in-production
```

### Payment Gateways (Optional)

```env
# JazzCash
JAZZCASH_MERCHANT_ID=your-merchant-id
JAZZCASH_PASSWORD=your-password

# Easypaisa
EASYPAISA_MERCHANT_ID=your-merchant-id

# Stripe
STRIPE_SECRET_KEY=your-stripe-key
```

## Project Structure

```
msme-video-pitch-generator/
├── backend/
│   ├── app/
│   │   ├── api/routes/      # API endpoints
│   │   ├── core/            # Config, security
│   │   ├── db/              # Database setup
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── services/        # Business logic
│   │   └── main.py          # FastAPI app
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API services
│   │   ├── hooks/           # Custom hooks
│   │   ├── types/           # TypeScript types
│   │   └── App.tsx
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh access token

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PATCH /api/v1/users/me` - Update user profile

### Videos
- `POST /api/v1/videos` - Create new video project
- `GET /api/v1/videos` - List user's videos
- `GET /api/v1/videos/{id}` - Get video details
- `PATCH /api/v1/videos/{id}` - Update video
- `DELETE /api/v1/videos/{id}` - Delete video
- `POST /api/v1/videos/{id}/upload-pdf` - Upload PDF document
- `POST /api/v1/videos/{id}/generate-script` - Generate script with AI
- `POST /api/v1/videos/{id}/generate` - Start video generation

### Templates
- `GET /api/v1/templates` - List available templates
- `GET /api/v1/templates/{id}` - Get template details

## User Journey

1. **Registration**: User registers with business details
2. **Create Project**: User creates new video project with title and settings
3. **Upload Document**: User uploads PDF feasibility report (optional)
4. **Generate Script**: AI extracts information and generates script
5. **Review & Edit**: User reviews and can edit the generated script
6. **Generate Video**: System generates video using Veo API
7. **Download**: User downloads completed video

## Pricing

- **30-second video**: PKR 2,000
- **60-second video**: PKR 3,500
- **2-minute video**: PKR 5,000
- **Monthly subscription**: PKR 8,000/month for 10 videos

## Video Templates

### Manufacturing
- Manufacturing Showcase (Corporate)
- Factory Innovation (Dynamic)

### Agriculture
- Farm to Market (Storytelling)
- Agri-Tech Innovation (Dynamic)

### Services
- Professional Services (Corporate)
- Tech Startup Pitch (Dynamic)

### Retail
- Retail Store Showcase (Storytelling)
- E-commerce Launch (Dynamic)

### General
- Investor Pitch Deck
- Loan Application

## Development

### Running Tests
```bash
cd backend
pytest tests/
```

### Code Formatting
```bash
# Backend
black app/
isort app/

# Frontend
npm run lint
```

### Database Migrations
```bash
cd backend
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Deployment

### Production Considerations
1. Use environment variables for all secrets
2. Set up SSL/TLS certificates
3. Configure production database with connection pooling
4. Set up CDN for video delivery
5. Implement rate limiting
6. Enable CORS for your domain only

### Cloud Storage
Configure Google Cloud Storage or AWS S3 for storing:
- Uploaded PDFs
- Generated videos
- User logos and images

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and feature requests, please use the GitHub Issues page.

## Acknowledgments

- SEDF (Sindh Enterprise Development Fund) for the use case inspiration
- Anthropic for Claude API
- Google for Veo video generation API
