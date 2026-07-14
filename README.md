# ARVision

ARVision is a modern SaaS platform for image-triggered AR video playback using MindAR-based image tracking. This platform allows users to upload a trigger image and a corresponding video, instantly generating a WebAR experience that requires no app downloads.

---

## 🗂️ Project Structure

The project is divided into three main components:
1. **Frontend**: Next.js App Router (React, Tailwind CSS)
2. **Backend**: FastAPI (Python)
3. **Node Worker**: A local microservice for compiling `.mind` files.

---

## 🚀 Step-by-Step Setup Guide

To get the entire application running locally, you must start the backend, ensure the Node worker dependencies are installed, and then start the frontend. Follow these steps in order.

### Step 1: Clone and Prepare
If you haven't already, open your terminal and navigate to the project root directory (`AR_Project`).

### Step 2: Setup the Python Backend (FastAPI)
The backend handles the API, database connection, and storage generation.

1. **Open a terminal** and navigate to the backend folder:
   ```bash
   cd backend
   ```
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```
3. **Activate the virtual environment**:
   - On **Windows**: `venv\Scripts\activate`
   - On **Mac/Linux**: `source venv/bin/activate`
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
5. **Configure environment variables**:
   - Copy the example config:
     - On **Windows**: `copy .env.example .env`
     - On **Mac/Linux**: `cp .env.example .env`
   - The `.env` file uses SQLite by default so no extra database setup is required. You can optionally fill in Supabase credentials or change the database URL to PostgreSQL.
6. **Initialize the Database**:
   ```bash
   python create_db.py
   ```
7. **Start the API Server**:
   ```bash
   uvicorn app.main:app --reload
   ```
8. **Verify Backend**:
   - Open your browser and navigate to: [http://localhost:8000/docs](http://localhost:8000/docs)
   - Leave this terminal window running.

### Step 3: Setup the Node Compiler Worker
The backend uses a Node.js worker behind the scenes to compile AR target files.

1. **Open a new terminal window** (leave the backend API running).
2. **Navigate to the worker directory**:
   ```bash
   cd backend/worker
   ```
3. **Install the required packages**:
   ```bash
   npm install
   ```
   *(Note: You do not need to "start" the worker manually; the FastAPI backend will call it when an image is uploaded).*

### Step 4: Setup the Frontend (Next.js)
The frontend serves the user-facing website, dashboard, and the AR camera viewer.

1. **Open a third terminal window**.
2. **Navigate to the frontend directory**:
   ```bash
   cd frontend
   ```
3. **Install frontend dependencies**:
   ```bash
   npm install
   ```
4. **Start the Next.js development server**:
   ```bash
   npm run dev
   ```
5. **Verify Frontend**:
   - Open your browser and navigate to: [http://localhost:3000](http://localhost:3000)
   - You should see the ARVision Landing Page!

---

## 🔑 Key Features
- **Dashboard**: Upload trigger images and videos.
- **WebAR**: Generate AR targets (`.mind` files) and view AR experiences directly via a mobile web browser.
- **Authentication**: Secure user accounts and project management.
