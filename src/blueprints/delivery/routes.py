
from flask import Blueprint, request, jsonify, session, redirect, url_for


delivery_app = Blueprint(
    "delivery_app",
    __name__,
    url_prefix="/delivery/",
    template_folder="templates",
    static_folder="static",
)
