import os
import requests

def send_discord_notification(product_title, seo_data):
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
    if not webhook_url:
        print("No DISCORD_WEBHOOK_URL set. Skipping notification.")
        return

    content = f"**New Product Added:** {product_title}\n"
    content += f"**SEO Score:** {seo_data['score']}/100\n"
    content += f"**Issues:** {seo_data['notes']}\n"
    content += "Kanban board updated with new tasks: Design Poster, Edit Promo Video, Fix SEO Description."

    payload = {"content": content}
    
    try:
        response = requests.post(webhook_url, json=payload)
        response.raise_for_status()
        print("Notification sent successfully.")
    except Exception as e:
        print(f"Failed to send notification: {e}")
