from flask import Flask, request, jsonify
from functools import wraps
import auth_service

app = Flask(__name__)

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth_header = request.headers.get('Authorization')
        
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(" ")[1]
            
        if not token:
            return jsonify({"error": "Truy cập bị từ chối. Thiếu token xác thực!"}), 401
            
        success, result = auth_service.verify_token_and_get_profile(token)
        
        if not success:
            return jsonify({"error": result}), 401
            
        return f(current_user=result, *args, **kwargs)
        
    return decorated

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Vui lòng nhập đủ username và password"}), 400

    success, result = auth_service.register_user(username, password)

    if not success:
        return jsonify({"error": result}), 400

    return jsonify({
        "message": "Đăng ký thành công!", 
        "user_id": result
    }), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Vui lòng nhập đủ username và password"}), 400

    success, result = auth_service.login_user(username, password)

    if not success:
        return jsonify({"error": result}), 401

    return jsonify({
        "message": "Đăng nhập thành công!",
        "token": result
    }), 200

@app.route('/api/auth/me', methods=['GET'])
@token_required
def get_profile(current_user):
    return jsonify({
        "message": "Xác thực thành công",
        "profile": current_user
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)