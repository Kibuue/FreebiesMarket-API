# FreebiesMarket API

A robust backend system designed to power a "circular economy" marketplace. Unlike traditional classifieds, this system enforces a "Persuasive Bidding" logic where items are awarded based on the most convincing use case, rather than the fastest responder.

## 🚀 Project Status
**COMPLETED:** Capstone Phases 1-5.
**Live Documentation:** `/api/docs/` (Swagger UI)

## 🛠 Tech Stack
- **Framework:** Django 5 & Django REST Framework (DRF)
- **Database:** SQLite (Dev) / PostgreSQL (Prod)
- **Docs:** OpenAPI 3.0 via `drf-spectacular`
- **Utilities:** `django-filter` (Search), `Pillow` (Images)

## 🧠 Key Features & Logic

### 1. Smart Privacy (Context-Aware Filtering)
- **Bids are Private:** A regular user cannot see bids on an item.
- **Owner Visibility:** The Listing Owner can see all bids on their item.
- **Bidder Visibility:** Bidders can only see their own bids.
- *Implementation:* Overrode `get_queryset` in `BidViewSet`.

### 2. The "Handshake Protocol"
- **Automated Status:** When an Owner accepts a bid (`status='ACCEPTED'`), the system automatically marks the parent Listing as `PENDING`.
- **Validation:** Serializer logic ensures users cannot bid on their own items but allows Owners to update status without validation errors.

### 3. Advanced Filtering
- Users can filter listings by:
  - **Type:** `?listing_type=GIVE` or `REQUEST`
  - **Category:** `?category=TECH`
  - **Search:** `?search=iphone`

## 🔌 API Endpoints
| Feature | Method | Endpoint | Access |
| :--- | :--- | :--- | :--- |
| **Docs** | GET | `/api/docs/` | Public (Swagger UI) |
| **Auth** | POST | `/api-auth/login/` | Public |
| **Listings** | GET | `/api/listings/` | Public (Supports Filters) |
| **Listings** | POST | `/api/listings/` | Auth Required |
| **Bids** | GET | `/api/bids/` | Private (See Logic Above) |
| **Bids** | POST | `/api/bids/` | Auth Required (One per User) |
| **Handshake** | PUT | `/api/bids/{id}/` | Owner Only (Accept/Reject) |

## ⚙️ Installation & Setup

1. **Clone & Install:**
  
   python -m venv venv
   source venv/Scripts/activate  # (Windows: venv\Scripts\activate)
   pip install django djangorestframework pillow django-filter drf-spectacular

2. **Database Setup:**

python manage.py migrate
python manage.py createsuperuser

3. **Run Server:**

python manage.py runserver
Access Docs: http://127.0.0.1:8000/api/docs/