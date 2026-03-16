"""Backend source package for AI Secretary."""

from __future__ import annotations

import os

from flask import Flask, jsonify, request

from .api import auth_bp, expense_bp, todo_bp


def create_app() -> Flask:
    app = Flask(__name__)

    allowed_origins = {
        origin.strip()
        for origin in os.getenv(
            "FRONTEND_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173",
        ).split(",")
        if origin.strip()
    }

    @app.after_request
    def add_cors_headers(response):
        origin = request.headers.get("Origin")
        if origin in allowed_origins:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Vary"] = "Origin"
            response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
            response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
        return response

    @app.before_request
    def handle_preflight_request():
        if request.method == "OPTIONS":
            return ("", 204)

    app.register_blueprint(auth_bp)
    app.register_blueprint(todo_bp)
    app.register_blueprint(expense_bp)

    @app.get('/api/health')
    def health_check():
        return jsonify({'status': 'ok'}), 200

    return app

