from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

# Загружаем статистику из файла
with open('stats_likes.json', 'r', encoding='utf-8') as f:
    stats = json.load(f)

@app.route('/')
def index():
    """Главная страница с графиками"""
    return render_template('index.html', stats=stats)

@app.route('/api/stats')
def api_stats():
    """API для получения статистики в JSON (если понадобится)"""
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True)