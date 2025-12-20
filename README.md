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