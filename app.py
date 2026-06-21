import os
from flask import Flask, request, jsonify, render_template
from database import init_db, add_tasks_for_product, get_all_tasks, update_task_status
from seo_audit import audit_product_seo
from notifications import send_discord_notification

app = Flask(__name__)

# Initialize DB on startup
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def fetch_tasks():
    tasks = get_all_tasks()
    return jsonify({"tasks": tasks})

@app.route('/api/tasks/<int:task_id>/status', methods=['POST'])
def update_status(task_id):
    data = request.json
    new_status = data.get('status')
    if new_status in ['todo', 'in_progress', 'done']:
        update_task_status(task_id, new_status)
        return jsonify({"success": True})
    return jsonify({"error": "Invalid status"}), 400

@app.route('/webhook/product', methods=['POST'])
def shopify_webhook():
    # Verify Shopify webhook HMAC in a real production app here
    
    data = request.json
    if not data:
        return jsonify({"error": "No data"}), 400
        
    product_id = data.get('id')
    product_title = data.get('title')
    
    if not product_id or not product_title:
        return jsonify({"error": "Invalid payload"}), 400

    # 1. Audit SEO
    seo_data = audit_product_seo(data)
    
    # 2. Add tasks to Kanban
    add_tasks_for_product(str(product_id), product_title, seo_data)
    
    # 3. Send Notification
    send_discord_notification(product_title, seo_data)

    return jsonify({"success": True, "seo_score": seo_data['score']})

if __name__ == '__main__':
    app.run(port=8000, debug=True)
