from flask import Flask, jsonify
from datetime import datetime
from dotenv import load_dotenv
import os
from flask_cors import CORS
from dotenv import load_dotenv
import logging
from datetime import timedelta
from firebase_admin import credentials, initialize_app
 
load_dotenv()
app = Flask(__name__)

# Configure logging, environment variables, etc.
SECRET_KEY = os.getenv('SECRET_KEY')
if not SECRET_KEY:
    raise ValueError("No SECRET_KEY set for Flask application")
app.config['SESSION_PERMANENT'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=14)
app.config['SESSION_USE_SIGNER'] = True
app.config['SESSION_KEY_PREFIX'] = 'enkel_laering_prefix'
app.config['SESSION_COOKIE_NAME'] = 'enkel_laering_coockie'
app.config['SESSION_COOKIE_HTTPONLY'] = True

app.config['SESSION_COOKIE_SECURE'] = True
#app.config['SESSION_COOCKIE_SECURE'] = False

app.config['SESSION_COOKIE_SAMESITE'] = 'None'

#app.config['SESSION_COOKIE_DOMAIN'] = 'enkellaering-service-895641904484.europe-west2.run.app'
app.config['SESSION_COOKIE_DOMAIN'] = 'enkellaering-service-prototype-895641904484.europe-west2.run.app'
#app.config['SESSION_COOKIE_DOMAIN'] = 'localhost'


CORS(app, 
    resources={
        r"/*": {
            "origins": [
                "https://new-enkellaering-v2.vercel.app",
                "http://localhost:3000",
                "https://enkellaering.no",
                "https://www.enkellaering.no",
            ],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # ← ADD THIS
            "allow_headers": ["Content-Type", "Authorization", "X-Requested-With"],  # ← ADD THIS
            "supports_credentials": True,
            "max_age": 3600
        }
    }
)


logging.basicConfig(level=logging.INFO)

from db import session as db_session
db_session.init_app(app)

#URL blueprints for the different files
from server_routes.authentication import auth_bp
from server_routes.teacher import teacher_bp
from server_routes.admin import admin_bp
from server_routes.student import student_bp
from server_routes.classes import classes_bp
from server_routes.review import review_bp
from server_routes.order import order_bp
from server_routes.teacher_images_and_about_me import teacher_images_bp
from server_routes.quiz import quiz_bp
from server_routes.email import mail_bp
from server_routes.job import job_bp
from server_routes.task import task_bp
from server_routes.help import help_bp
from server_routes.waitlist import waitlist_bp
from server_routes.pensum import pensum_bp
from server_routes.kurs import kurs_bp
from server_routes.kurs_practice import kurs_practice_bp


app.register_blueprint(auth_bp, url_prefix="")
app.register_blueprint(teacher_bp, url_prefix="")
app.register_blueprint(admin_bp, url_prefix="")
app.register_blueprint(student_bp, url_prefix="")
app.register_blueprint(classes_bp, url_prefix="")
app.register_blueprint(review_bp, url_prefix="")
app.register_blueprint(order_bp, url_prefix="")
app.register_blueprint(teacher_images_bp, url_prefix="")
app.register_blueprint(quiz_bp, url_prefix="")
app.register_blueprint(mail_bp, url_prefix="")
app.register_blueprint(job_bp, url_prefix="")
app.register_blueprint(task_bp, url_prefix="/task")
app.register_blueprint(help_bp, url_prefix="")
app.register_blueprint(waitlist_bp, url_prefix="")
app.register_blueprint(pensum_bp)  # url_prefix="/pensum" is set on the blueprint
app.register_blueprint(kurs_bp)  # url_prefix="/kurs" is set on the blueprint
app.register_blueprint(kurs_practice_bp)  # also /kurs: catalog, lessons, answers, progress




from datetime import timedelta
import logging
from server_routes.config import token_required


# Initialize Firebase Admin SDK
cred = credentials.Certificate("firebase_service_account.json")
# Local dev only: with FIREBASE_AUTH_EMULATOR_HOST set, firebase_admin sends every auth call to the
# Auth emulator, and tokens must carry the emulator's demo project id (see docs/local-dev.md).
if os.environ.get("FIREBASE_AUTH_EMULATOR_HOST"):
    initialize_app(cred, {"projectId": os.environ.get("FIREBASE_EMULATOR_PROJECT", "demo-enkellaering")})
else:
    initialize_app(cred)


@app.route('/hello', methods=["GET"])
def hello_route():
    return jsonify({"message": f"Hello World!"})



@app.route('/get-user-id', methods=['GET'])
@token_required
def get_user_id(user_id):
    if user_id:
        return jsonify({'user_id': user_id}), 200
    else:
        return jsonify({'error': 'User not logged in'}), 401
    




if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))  # Use PORT from the environment or default to 8080
    app.run(debug=False, host="0.0.0.0", port=port)