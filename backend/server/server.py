# backend

from flask import Flask, jsonify, request
from flask_cors import CORS
from fastapi import FastAPI
import uvicorn

app = Flask(__name__)
CORS(app)

fastapi_app = FastAPI()
@app.route('/api', methods=['GET'])
def api():
    return jsonify({"message": "Hello from Flask!"})

@fastapi_app.get("/api")
def fastapi_api():
    return {"message": "Hello from FastAPI!"}

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    uvicorn.run(fastapi_app, host="0.0.0.0", port=8000)