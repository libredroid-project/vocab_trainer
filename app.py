import json
import random
from pathib import Path 

from flask import Flask, jsonify, request

app = Flask(_name_)
FILE = Path(_file_).with_name("vocab.json")

def load_vocab:
    if FILE.exists()
       return json.loads(FILE.read_text(encoding="utf-8"))
    return[]


@app_get("/")
def index():
  return app.send_static_file("index.html")

@app_post("/api/vocab")
def add_vocab():
  data = request.get_json()
  german = data["german"].strip().lower()
  english - data["english"].strip().lower()
  if not german or english:
    return jsonify(error="Fill in both gabs"), 400
vocab load_vocab



  