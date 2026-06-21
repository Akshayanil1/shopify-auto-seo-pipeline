# Shopify Auto-SEO & Content Pipeline

An automated background worker and Kanban board that seamlessly syncs with your Shopify store. It listens for product creation/updates via webhooks, analyzes products for SEO health, generates Kanban tasks for your team, and sends notifications.

## Features
* **Phase 1: API Setup** - Flask backend that listens to Shopify Webhooks.
* **Phase 2: SEO Audit** - Automatically checks title length, description length, and image alt texts.
* **Phase 3: Task Pipeline (Kanban)** - SQLite-backed Kanban board to track generated tasks ("Design Poster", "Edit Promo Video", "Fix SEO").
* **Phase 4: Notifications** - Discord/Slack webhook notifications with SEO results.
* **Phase 5: Ready for Testing** - Connect to a Shopify dev store and see it in action!

## Quick Start
1. **Install Dependencies**: `pip install -r requirements.txt`
2. **Configure Environment Variables**: Set up `.env` with `DISCORD_WEBHOOK_URL` (optional).
3. **Start the App**:
   ```bash
   python app.py
   ```
4. **Trigger an Audit (Mock Shopify Webhook)**:
   ```bash
   curl -X POST http://localhost:8000/webhook/product \
     -H "Content-Type: application/json" \
     -d '{"id": 101, "title": "Cool T-Shirt", "body_html": "<p>Awesome</p>", "images": [{"src": "a.jpg"}]}'
   ```
5. **View Kanban Board**: Open `http://localhost:8000` in your browser.
