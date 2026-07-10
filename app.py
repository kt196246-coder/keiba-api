from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)
CORS(app)

@app.route('/parse', methods=['POST'])
def parse_url():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'URLが指定されていません'}), 400
    
    url = data['url']
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = response.apparent_encoding
        
        if response.status_code != 200:
            return jsonify({'error': 'ページを取得できませんでした'}), response.status_code
            
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # ここでタイトルのみ抽出（テスト用）
        title = soup.title.string if soup.title else "タイトルなし"
        
        return jsonify({
            'success': True,
            'title': title.strip()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
