# Real-Time AI Autocorrect Tool ✨

A web-based text editor that provides real-time grammar, spelling, and punctuation corrections as you type. It uses the Google Gemini API for fast and accurate suggestions.

## ✨ Features

-   **Live Corrections:** Get AI-powered suggestions as you write.
-   **Efficient API Calls:** Uses a "debounce" mechanism to send requests only when you pause typing.
-   **Accept Suggestions:** A simple one-click button to apply the corrected text.
-   **Minimalist UI:** A clean and focused writing environment.

## 🛠️ Tech Stack

-   **Backend:** FastAPI (Python)
-   **AI Model:** Google Gemini 1.5 Flash
-   **Frontend:** HTML, CSS, JavaScript

## 🚀 How to Run Locally

1.  **Clone/Download:** Get the project files onto your local machine.
2.  **Setup Environment:**
    -   Create a `.env` file in the project root and add your `GOOGLE_API_KEY=YOUR_KEY_HERE`.
    -   Create a Python virtual environment: `python -m venv venv`
    -   Activate it: `.\venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux).
3.  **Install Dependencies:** From the root folder, run:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Start the Server:** From the root folder, run:
    ```bash
    uvicorn backend.main:app --reload
    ```
5.  **View the App:** Open your browser and navigate to `http://127.0.0.1:8000`.