# FreebiesMarket API

A robust backend system designed to power a "circular economy" marketplace. [cite_start]Unlike traditional classifieds, this system enforces a "Persuasive Bidding" logic where items are awarded based on the most convincing use case, rather than the fastest responder[cite: 3, 4].

## 🚀 Project Status
**Current Phase:** Capstone Part 3 - Step 1 Complete (Project Setup & Core Auth).

## 🛠 Tech Stack
- [cite_start]**Language:** Python 3.14.1 [cite: 19]
- [cite_start]**Framework:** Django & Django REST Framework (DRF) [cite: 20]
- [cite_start]**Database:** SQLite (Development) / PostgreSQL (Production) [cite: 21]
- **Image Handling:** Pillow

## 📂 Models & Schema
### 1. Users (`CustomUser`)
[cite_start]Extends Django's `AbstractUser` to include marketplace-specific fields[cite: 26].
- **Fields:**
  - `bio` (Text): User biography.
  - [cite_start]`reputation_score` (Int): Default 0. Tracks user reliability[cite: 27].
  - `location` (Char): User's general location.

## ⚙️ Installation & Setup (Windows Git Bash)

1. **Clone the repository** (if applicable) or navigate to the project folder.

2. **Create and Activate Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate

   ## Listings
   - Initialized the listings app.
   - Defined the core Listing model with choices for type (Give/Request), category, and status. 
   - Applied migrations to update the database schema.

   ## 🚀 Project Status
**Current Phase:** Capstone Part 3 - Step 2 Complete (Listings API Live).

## 🛠 Tech Stack
- **Language:** Python 3.14.1
- **Framework:** Django & Django REST Framework (DRF)
- **Database:** SQLite (Development) / PostgreSQL (Production)
- **Image Handling:** Pillow

## 📂 Models & Schema

### 1. Users (`CustomUser`)
Extends Django's `AbstractUser` to include marketplace-specific fields.
- **Fields:** `bio`, `reputation_score`, `location`.

### 2. Listings (`Listing`)
The central entity for items being given away or requested.
- **Fields:**
- `owner` (FK -> CustomUser): The user who posted the item.
- `title` (Char): Name of the item.
- `listing_type` (Choice): 'GIVE' or 'REQUEST'.
- `category` (Choice): 'TECH', 'HOME', 'CLOTHING'.
- `status` (Choice): 'OPEN', 'PENDING', 'CLOSED'.
- `image` (ImageField): Optional photo of the item.

## 🔌 API Endpoints
Base URL: `/api/`

| Method | Endpoint | Description | Access |
| :--- | :--- | :--- | :--- |
| **GET** | `/listings/` | List all items (Feed) | Public |
| **POST** | `/listings/` | Create a new listing | Logged In Users |
| **GET** | `/listings/{id}/` | Get details of one item | Public |
| **PUT/PATCH** | `/listings/{id}/` | Update item details | Owner Only (To Be Enforced) |
| **DELETE** | `/listings/{id}/` | Delete an item | Owner Only (To Be Enforced) |

## ⚙️ Installation & Setup (Windows Git Bash)

1. **Create and Activate Virtual Environment:**
```bash
python -m venv venv
source venv/Scripts/activate