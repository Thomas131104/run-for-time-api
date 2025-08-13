from flask import Blueprint, jsonify, request


main_app = Blueprint("main_app", __name__)



@main_app.route("/", methods=["GET"])
@main_app.route("/root", methods=["GET"])
@main_app.route("/server", methods=["GET"])
def root():
    return jsonify({
        "message": "That's Flask Server"}
    )



@main_app.route("/greet", methods=["GET"])
def greet():
    name = request.args.get("name")
    return jsonify({
        "message": f"Hello, {name}" if name else "Hello world"}
    )



@main_app.route("/sorry", methods=["GET"])
def sorry():
    name = request.args.get("name")
    return jsonify({
        "message": f"Sorry, {name}" if name else "Sorry"
    })
