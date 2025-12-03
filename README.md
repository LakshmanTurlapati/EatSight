<p align="center">
  <img src="frontend/public/assets/logo.png" alt="EatSight Logo" width="150">
</p>

<h1 align="center">
  EatSight
</h1>

<h4 align="center">AI-Powered Food Nutrition Analysis Platform</h4>

<p align="center">
  <a href="https://eatsight.fly.dev">
    <img src="https://img.shields.io/badge/demo-live-brightgreen?style=for-the-badge" alt="Live Demo">
  </a>
  <a href="#license">
    <img src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge" alt="License">
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-18.2.0-61DAFB?style=flat-square&logo=react&logoColor=white" alt="React">
  <img src="https://img.shields.io/badge/TypeScript-5.3-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/FastAPI-0.104-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Tailwind_CSS-3.3-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white" alt="Tailwind">
  <img src="https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Vite-5.0-646CFF?style=flat-square&logo=vite&logoColor=white" alt="Vite">
  <img src="https://img.shields.io/badge/Fly.io-deployed-8B5CF6?style=flat-square&logo=fly.io&logoColor=white" alt="Fly.io">
</p>

<p align="center">
  <a href="#overview">Overview</a> |
  <a href="#live-demo">Live Demo</a> |
  <a href="#features">Features</a> |
  <a href="#architecture">Architecture</a> |
  <a href="#installation">Installation</a> |
  <a href="#api-reference">API Reference</a> |
  <a href="#deployment">Deployment</a>
</p>

---

## Overview

**EatSight** is a modern web application that leverages AI-powered computer vision to analyze food images and provide comprehensive nutritional information. Simply upload a photo of your meal, and EatSight will identify the dish, detect ingredients, and calculate detailed nutrition facts including calories, macronutrients, cholesterol, and more.

The platform uses the **Grok Vision API** for intelligent food recognition and matches detected ingredients against a database of **342 verified food items** with USDA-sourced nutritional data.

## Live Demo

Try EatSight now: **[https://eatsight.fly.dev](https://eatsight.fly.dev)**

---

## Features

| Feature | Description |
|---------|-------------|
| **AI Food Recognition** | Upload any food image and get instant dish identification |
| **Ingredient Detection** | Automatically detects individual ingredients with estimated quantities |
| **Comprehensive Nutrition** | Calculates calories, protein, carbs, fat, fiber, sugar, sodium, and cholesterol |
| **FDA Nutrition Label** | FDA-style nutrition facts display with % Daily Values |
| **Macronutrient Charts** | Visual breakdown of protein, carbs, and fat distribution |
| **Health Summary** | AI-generated health insights and dietary recommendations |
| **Dark/Light Theme** | Full theme support with system preference detection |
| **Mobile-First Design** | Responsive UI optimized for all screen sizes |
| **Analysis History** | View past food analyses stored locally |
| **User Authentication** | Secure JWT-based authentication system |

---

## Architecture

### System Overview

```mermaid
flowchart TB
    subgraph Client["Frontend (React + TypeScript)"]
        UI[React Components]
        Store[Zustand Store]
        API_Client[Axios API Client]
    end

    subgraph Server["Backend (FastAPI + Python)"]
        Routes[API Routes]
        Services[Business Logic]
        AI[AI Service]
        Nutrition[Nutrition Service]
        Auth[Auth Service]
    end

    subgraph External["External Services"]
        Grok[Grok Vision API]
    end

    subgraph Database["Data Layer"]
        SQLite[(SQLite DB)]
        Uploads[File Storage]
    end

    UI --> Store
    Store --> API_Client
    API_Client -->|HTTPS| Routes
    Routes --> Services
    Services --> AI
    Services --> Nutrition
    Services --> Auth
    AI -->|API Call| Grok
    Nutrition --> SQLite
    Auth --> SQLite
    Routes --> Uploads

    style Client fill:#61DAFB,color:#000
    style Server fill:#009688,color:#fff
    style External fill:#8B5CF6,color:#fff
    style Database fill:#003B57,color:#fff
```

### Image Analysis Flow

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant B as Backend API
    participant AI as Grok Vision AI
    participant DB as Database

    U->>F: Upload Food Image
    F->>F: Convert to Base64
    F->>B: POST /api/analysis/analyze
    B->>B: Save Image to Storage
    B->>AI: Send Image for Analysis
    AI-->>B: Return Dish Name, Cuisine, Ingredients
    B->>DB: Match Ingredients with Nutrition Data
    DB-->>B: Return Nutrition Values
    B->>B: Calculate Total Nutrition
    B->>AI: Generate Health Summary
    AI-->>B: Return Health Insights
    B-->>F: Return Complete Analysis
    F->>F: Store in Zustand + LocalStorage
    F-->>U: Display Results Page
```

### Database Schema

```mermaid
erDiagram
    USERS ||--o{ ANALYSES : creates
    ANALYSES ||--o{ ANALYSIS_INGREDIENTS : contains
    INGREDIENTS ||--o{ ANALYSIS_INGREDIENTS : used_in

    USERS {
        int id PK
        string email UK
        string hashed_password
        boolean is_active
        datetime created_at
    }

    INGREDIENTS {
        int id PK
        string name UK
        float calories_per_100g
        float protein_g
        float carbs_g
        float fat_g
        float fiber_g
        float sugar_g
        float saturated_fat_g
        float sodium_mg
        float cholesterol_mg
    }

    ANALYSES {
        int id PK
        int user_id FK
        string image_path
        string dish_name
        string cuisine
        float total_calories
        float total_protein
        float total_carbs
        float total_fat
        float total_fiber
        float total_sugar
        float total_saturated_fat
        float total_sodium
        float total_cholesterol
        float cooking_loss
        float added_oil_tsp
        float added_sodium_mg
        text health_summary
        datetime created_at
    }

    ANALYSIS_INGREDIENTS {
        int id PK
        int analysis_id FK
        int ingredient_id FK
        float grams
    }
```

### Frontend Component Structure

```mermaid
flowchart TD
    App[App.tsx]
    App --> Router[React Router]

    Router --> Home[HomePage]
    Router --> Results[ResultsPage]
    Router --> History[HistoryPage]
    Router --> Settings[SettingsPage]
    Router --> Login[LoginPage]
    Router --> Register[RegisterPage]

    Home --> Layout[Layout Component]
    Home --> ImageUpload[ImageUpload]
    Home --> AnalysisSplash[AnalysisSplash]

    Results --> Layout
    Results --> NutritionSummary[NutritionSummary]
    Results --> NutritionLabel[NutritionLabel]
    Results --> NutritionChart[NutritionChart]
    Results --> HealthSummary[HealthSummary]
    Results --> IngredientsList[IngredientsList]

    Layout --> Navigation[Navigation]
    Layout --> ThemeToggle[ThemeToggle]

    style App fill:#61DAFB,color:#000
    style Router fill:#F44336,color:#fff
```

---

## Tech Stack

### Frontend
| Technology | Purpose |
|------------|---------|
| React 18 | UI Framework |
| TypeScript | Type Safety |
| Vite | Build Tool & Dev Server |
| Zustand | State Management |
| Tailwind CSS | Styling |
| Recharts | Data Visualization |
| React Router | Client-side Routing |
| Axios | HTTP Client |
| React Dropzone | File Upload |
| Lucide React | Icons |

### Backend
| Technology | Purpose |
|------------|---------|
| FastAPI | REST API Framework |
| Python 3.11 | Runtime |
| SQLAlchemy | ORM |
| SQLite | Database |
| Pydantic | Data Validation |
| python-jose | JWT Tokens |
| Passlib + bcrypt | Password Hashing |
| Pillow | Image Processing |
| RapidFuzz | Fuzzy String Matching |

### Infrastructure
| Technology | Purpose |
|------------|---------|
| Fly.io | Cloud Hosting |
| Docker | Containerization |
| Grok Vision API | AI Image Analysis |

---

## Installation

### Prerequisites

- Python 3.11+
- Node.js 18+
- npm or yarn

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/eatsight-web.git
cd eatsight-web

# Run the quick start script
chmod +x QUICK_START.sh
./QUICK_START.sh
```

### Manual Setup

#### Backend

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Edit .env and add your API keys:
# XAI_API_KEY=your-grok-api-key
# SECRET_KEY=your-secure-secret-key

# Seed the nutrition database
python -m scripts.seed_nutrition

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create environment file (optional)
cp .env.example .env

# Run development server
npm run dev
```

The app will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## API Reference

### Health Check

```
GET /health
```

Response: `{"status": "ok"}`

### Authentication

#### Register
```
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

#### Login
```
POST /api/auth/login
Content-Type: application/x-www-form-urlencoded

username=user@example.com&password=securepassword
```

Response:
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer"
}
```

### Food Analysis

#### Analyze Image
```
POST /api/analysis/analyze
Content-Type: multipart/form-data

file: <image file>
```

Response:
```json
{
  "id": 0,
  "dish_name": "Grilled Chicken Salad",
  "cuisine": "American",
  "total_calories": 350.5,
  "total_protein": 35.2,
  "total_carbs": 12.4,
  "total_fat": 18.6,
  "total_fiber": 4.2,
  "total_sugar": 3.1,
  "total_saturated_fat": 3.8,
  "total_sodium": 520,
  "total_cholesterol": 95,
  "health_summary": "This is a protein-rich, balanced meal...",
  "ingredients": [
    {
      "id": 0,
      "grams": 150,
      "ingredient": {
        "name": "chicken breast",
        "calories_per_100g": 165,
        "protein_g": 31,
        ...
      }
    }
  ]
}
```

### Ingredients

#### Search Ingredients
```
GET /api/ingredients/search?q=chicken
```

#### List All Ingredients
```
GET /api/ingredients
```

---

## Deployment

### Deploy to Fly.io

```bash
# Install Fly CLI
brew install flyctl  # macOS
# or: curl -L https://fly.io/install.sh | sh

# Login to Fly.io
fly auth login

# Launch the app (from eatsight-web directory)
fly launch

# Create persistent volume for database
fly volumes create eatsight_data --size 1 --region sjc

# Set secrets
fly secrets set XAI_API_KEY=your-api-key SECRET_KEY=your-secret-key

# Deploy
fly deploy
```

### Docker Build

```bash
# Build the image
docker build -t eatsight .

# Run locally
docker run -p 8000:8000 \
  -e XAI_API_KEY=your-api-key \
  -e SECRET_KEY=your-secret-key \
  -v eatsight_data:/data \
  eatsight
```

---

## Project Structure

```
eatsight-web/
├── frontend/                 # React Frontend
│   ├── src/
│   │   ├── components/       # Reusable UI components
│   │   │   ├── common/       # Buttons, Cards, Loading
│   │   │   ├── home/         # ImageUpload
│   │   │   ├── layout/       # Layout, Navigation
│   │   │   ├── results/      # Nutrition display components
│   │   │   └── settings/     # Theme toggle
│   │   ├── pages/            # Route pages
│   │   ├── services/         # API service layer
│   │   ├── store/            # Zustand state stores
│   │   ├── types/            # TypeScript interfaces
│   │   └── utils/            # Helper functions
│   ├── public/               # Static assets
│   └── package.json
├── backend/                  # FastAPI Backend
│   ├── app/
│   │   ├── api/              # Route handlers
│   │   ├── models/           # SQLAlchemy models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   └── utils/            # Helpers & dependencies
│   ├── scripts/              # Database seeding
│   └── requirements.txt
├── data/                     # Nutrition CSV data
├── Dockerfile                # Multi-stage Docker build
├── fly.toml                  # Fly.io configuration
└── README.md
```

---

## Nutrition Data

EatSight includes a comprehensive database of **342 food ingredients** with nutritional data sourced from the **USDA FoodData Central**. Each ingredient includes:

- Calories (per 100g)
- Protein (g)
- Carbohydrates (g)
- Fat (g)
- Dietary Fiber (g)
- Sugar (g)
- Saturated Fat (g)
- Sodium (mg)
- Cholesterol (mg)

The database covers:
- Proteins (meats, poultry, seafood, eggs)
- Dairy products
- Grains and cereals
- Fruits and vegetables
- Legumes and nuts
- Oils and fats
- Spices and seasonings
- Beverages
- Indian cuisine ingredients

---

## Environment Variables

### Backend (.env)

| Variable | Description | Required |
|----------|-------------|----------|
| `XAI_API_KEY` | Grok Vision API key | Yes |
| `SECRET_KEY` | JWT signing key | Yes |
| `DATABASE_URL` | SQLite connection string | No (default provided) |
| `ALGORITHM` | JWT algorithm | No (default: HS256) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry | No (default: 30) |

### Frontend (.env)

| Variable | Description | Required |
|----------|-------------|----------|
| `VITE_API_URL` | Backend API URL | No (auto-detected) |

---

## Future Enhancements

- [ ] Barcode/QR code scanning for packaged foods
- [ ] Meal planning and daily tracking
- [ ] Personalized nutrition goals
- [ ] Export nutrition reports (PDF)
- [ ] Integration with fitness APIs (Apple Health, Google Fit)
- [ ] Recipe suggestions based on nutrition goals
- [ ] Multi-language support
- [ ] Offline mode with service workers
- [ ] Native mobile apps (React Native)

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

## Acknowledgments

**Author:** Lakshman Turlapati

**Under Supervision of:** Prof. Srikanth Kannan

**Property of:** The University of Texas at Dallas (UTD)

---

<sub>Built with React, FastAPI, and AI</sub>

</div>
