from datetime import datetime, timedelta, timezone
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder='static', static_url_path='/static')


# --- Sample data generator ---

def generate_sample_inquiries() -> list[dict]:
    base_time = datetime.now(timezone.utc)
    services = [
        'Flow Meter Calibration',
        'Environmental Monitoring',
        'Industrial Automation',
        'Water Quality Sensors',
        'Process Control Systems',
        'IoT Integration'
    ]
    urgencies = ['immediate', 'short-term', 'medium-term', 'long-term', 'planning']

    def iso_days_ago(days: int) -> str:
        return (base_time - timedelta(days=days, hours=days % 6, minutes=days * 7 % 60)).isoformat()

    inquiries = []
    for idx in range(1, 36):
        inquiries.append({
            'id': idx,
            'name': f'Contact {idx}',
            'email': f'contact{idx}@example.com',
            'phone': f'+1-555-01{idx:02d}' if idx % 3 != 0 else '',
            'company': f'Company {idx}' if idx % 4 != 0 else '',
            'service': services[idx % len(services)],
            'urgency': urgencies[idx % len(urgencies)],
            'message': f"Hello, I am interested in {services[idx % len(services)]}. Please provide details. Ref #{idx}.",
            'newsletter': bool(idx % 2),
            'created_at': iso_days_ago(idx % 14)
        })
    return inquiries


# --- Routes ---

@app.route('/admin')
def serve_admin_page():
    return send_from_directory(app.static_folder, 'admin.html')


@app.route('/admin/inquiries')
def list_inquiries():
    return jsonify(generate_sample_inquiries())


@app.route('/')
def root():
    return send_from_directory(app.static_folder, 'admin.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)