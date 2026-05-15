import uuid
import bcrypt
import jwt
import datetime
import data_manager

SECRET_KEY = "secret_key_cua_khoa"

def register_user(username, password):
    existing_user = data_manager.get_user_by_username(username)
    if existing_user:
        return False, "Username đã tồn tại!"

    # 2. Sinh ID và Hash password
    user_id = str(uuid.uuid4())
    salt = bcrypt.gensalt()
    
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

    data_manager.create_user(user_id, username, hashed_password)

    return True, user_id

def login_user(username, password):
    user = data_manager.get_user_by_username(username)
    
    if not user:
        return False, "Sai tên đăng nhập hoặc mật khẩu"

    user_id = user[0]
    hashed_password_in_db = user[2]

    is_password_valid = bcrypt.checkpw(
        password.encode('utf-8'), 
        hashed_password_in_db.encode('utf-8')
    )

    if not is_password_valid:
        return False, "Sai tên đăng nhập hoặc mật khẩu"

    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return True, token

def verify_token_and_get_profile(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        
        user_id = payload.get("user_id")
        
        user = data_manager.get_user_by_id(user_id)
        if not user:
            return False, "Người dùng không tồn tại"
            
        user_profile = {
            "id": user[0],
            "username": user[1]
        }
        return True, user_profile
        
    except jwt.ExpiredSignatureError:
        return False, "Phiên đăng nhập đã hết hạn. Vui lòng đăng nhập lại!"
    except jwt.InvalidTokenError:
        return False, "Token không hợp lệ hoặc đã bị giả mạo!"