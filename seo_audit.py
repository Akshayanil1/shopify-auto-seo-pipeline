import re

def audit_product_seo(product_data):
    title = product_data.get('title', '')
    body_html = product_data.get('body_html', '')
    
    score = 100
    issues = []
    
    # 1. Title length
    if len(title) < 30:
        score -= 20
        issues.append("Title is too short (< 30 chars).")
    elif len(title) > 60:
        score -= 10
        issues.append("Title is too long (> 60 chars).")
        
    # 2. Description length
    # Strip HTML tags
    clean_desc = re.sub('<[^<]+>', '', body_html)
    if len(clean_desc) < 100:
        score -= 30
        issues.append("Description is too short.")
        
    # 3. Alt-text presence on images
    images = product_data.get('images', [])
    images_missing_alt = 0
    for img in images:
        if not img.get('alt'):
            images_missing_alt += 1
            
    if images_missing_alt > 0:
        score -= 20
        issues.append(f"{images_missing_alt} image(s) missing alt text.")
        
    # Score bounding
    score = max(0, min(score, 100))
    
    notes = " | ".join(issues) if issues else "All good!"
    
    return {
        "score": score,
        "notes": notes
    }
