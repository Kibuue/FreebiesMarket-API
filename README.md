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
Extends `AbstractUser`.
- **Fields:** `bio`, `reputation_score`, `location`.

### 2. Listings (`Listing`)
The central entity for items.
- **Fields:** `owner`, `title`, `type` (GIVE/REQUEST), `category`, `status`, `image`.
- **Security:** Only the Owner can Update/Delete. Anyone can View.

### 3. Bids (`Bid`)
The transactional entity.
- **Fields:** `listing`, `bidder`, `pitch`, `status`.
- **Constraints:**
  1. **One Bid Per User:** `unique_together` constraint prevents spam.
  2. **No Self-Bidding:** Users cannot bid on their own items.
- **Privacy Logic:**
  - **Bidders** see only their own bids.
  - **Owners** see all bids on their items.
  - **Public** sees nothing.

## 🔌 API Endpoints
| Method | Endpoint | Access |
| :--- | :--- | :--- |
| **GET** | `/listings/` | Public (Feed) |
| **POST** | `/listings/` | Logged In Users |
| **GET** | `/bids/` | Context-Aware (See Privacy Logic) |
| **POST** | `/bids/` | Logged In Users (Validation Enforced) |

### 🧠 Business Logic Automation
- **The Handshake Protocol:**
  - When a Listing Owner sets a Bid status to `ACCEPTED`, the system automatically updates the parent Listing status to `PENDING`.
  - Security Check: Only the Listing Owner can change a bid's status.
  - Validation Fix: Serializer validation (self-bidding check) is skipped during updates to allow the Owner to interact with the data.


