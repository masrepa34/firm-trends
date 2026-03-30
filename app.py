from flask import Flask, jsonify, request
from pytrends.request import TrendReq
import time
import random

app = Flask(__name__)

@app.route('/trends', methods=['GET'])
def get_trends():
    keyword = request.args.get('kw', 'recession')
    geo = request.args.get('geo', 'US')

    try:
        pytrends = TrendReq(hl='en-US', tz=360)
        pytrends.build_payload([keyword], timeframe='today 3-m', geo=geo)

        time.sleep(random.uniform(1, 3))

        data = pytrends.interest_over_time()

        if data.empty:
            return jsonify({'keyword': keyword, 'score': 0, 'status': 'no_data'})

        latest_score = int(data[keyword].iloc[-1])
        avg_score = int(data[keyword].mean())

        return jsonify({
            'keyword': keyword,
            'geo': geo,
            'latest_score': latest_score,
            'avg_score': avg_score,
            'status': 'ok'
        })

    except Exception as e:
        return jsonify({'keyword': keyword, 'score': 0, 'status': 'error', 'message': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
