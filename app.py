from flask import Flask, request, jsonify, render_template_string
import requests
import os

app = Flask(__name__)

API_KEY = os.getenv("GROQ_API_KEY")

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Dark Night AI Generator</title>
<style>
:root {
    --bg:#0d1117;
    --text:#c9d1d9;
    --accent:#58a6ff;
    --box:#161b22;
}
body{
    background:var(--bg);
    color:var(--text);
    font-family:monospace;
    text-align:center;
    padding:40px;
}
.box{
    background:var(--box);
    padding:25px;
    border-radius:15px;
    max-width:700px;
    margin:auto;
}
textarea{
    width:100%;
    height:120px;
    background:black;
    color:#58a6ff;
    border:1px solid #30363d;
    padding:10px;
}
button{
    margin-top:15px;
    padding:10px 20px;
    background:var(--accent);
    border:none;
    border-radius:8px;
    cursor:pointer;
}
pre{
    text-align:left;
    background:black;
    padding:15
