AKWAFLOW Admin Dashboard

Run locally:

1. Create venv (optional)

   python3 -m venv .venv && source .venv/bin/activate

2. Install dependencies

   pip install -r requirements.txt

3. Start server

   python server.py

4. Open in browser

   http://localhost:8000/admin

API endpoint used by the page:
- GET /admin/inquiries -> returns sample inquiries in JSON