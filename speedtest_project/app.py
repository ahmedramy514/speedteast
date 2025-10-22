from flask import Flask, render_template, jsonify
from speedtest import Speedtest

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/speedtest')
def run_speedtest():
    wifi = Speedtest()
    download = wifi.download() / 1024 / 1024
    upload = wifi.upload() / 1024 / 1024
    return jsonify({
        'download': f"{download:.2f} Mbps",
        'upload': f"{upload:.2f} Mbps"
    })

if __name__ == '__main__':
    app.run(debug=True)