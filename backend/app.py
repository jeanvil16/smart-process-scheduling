import os
import json
from flask import Flask, request, jsonify, send_from_directory, Response

from db import init_db, add_process, get_processes, clear_processes
from db import delete_process
from scheduler import schedule_fcfs, schedule_sjf, schedule_rr
from ml_model import predict_priority, load_model_if_exists

app = Flask(__name__, static_folder='../frontend', static_url_path='/')

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DB_PATH = os.path.join(BASE_DIR, 'data', 'processes.db')
init_db(DB_PATH)

# Serve frontend static file
@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/processes', methods=['GET'])
def api_get_processes():
    procs = get_processes(DB_PATH)
    return jsonify(procs)

@app.route('/api/processes', methods=['POST'])
def api_add_process():
    data = request.get_json()
    name = data.get('name')
    arrival = float(data.get('arrival', 0))
    burst = float(data.get('burst', 0))
    priority = data.get('priority', '')
    add_process(DB_PATH, name, arrival, burst, priority)
    return jsonify({'status': 'ok'})


@app.route('/api/processes/<int:pid>', methods=['DELETE'])
def api_delete_process(pid):
    delete_process(DB_PATH, pid)
    return jsonify({'status': 'deleted'})

@app.route('/api/clear', methods=['POST'])
def api_clear():
    clear_processes(DB_PATH)
    return jsonify({'status': 'cleared'})

@app.route('/api/schedule', methods=['POST'])
def api_schedule():
    data = request.get_json()
    alg = data.get('algorithm', 'fcfs')
    quantum = float(data.get('quantum', 2))

    procs = get_processes(DB_PATH)
    # normalize: list of dicts with name, arrival, burst
    proc_list = [{'name': p['name'], 'arrival': p['arrival'], 'burst': p['burst']} for p in procs]

    if alg == 'fcfs':
        sched = schedule_fcfs(proc_list)
    elif alg == 'sjf':
        sched = schedule_sjf(proc_list)
    elif alg == 'rr':
        sched = schedule_rr(proc_list, quantum=quantum)
    else:
        return jsonify({'error': 'unknown algorithm'}), 400

    return jsonify({'schedule': sched})

@app.route('/api/predict', methods=['POST'])
def api_predict():
    data = request.get_json()
    arrival = float(data.get('arrival', 0))
    burst = float(data.get('burst', 0))
    model = load_model_if_exists()
    pred = predict_priority(model, {'arrival': arrival, 'burst': burst})
    return jsonify({'priority': pred})


@app.route('/api/schedule/export', methods=['POST'])
def api_schedule_export():
    data = request.get_json()
    alg = data.get('algorithm', 'fcfs')
    quantum = float(data.get('quantum', 2))

    procs = get_processes(DB_PATH)
    proc_list = [{'name': p['name'], 'arrival': p['arrival'], 'burst': p['burst']} for p in procs]

    if alg == 'fcfs':
        sched = schedule_fcfs(proc_list)
    elif alg == 'sjf':
        sched = schedule_sjf(proc_list)
    elif alg == 'rr':
        sched = schedule_rr(proc_list, quantum=quantum)
    else:
        return jsonify({'error': 'unknown algorithm'}), 400

    # build CSV
    from io import StringIO
    si = StringIO()
    si.write('name,start,end,duration\n')
    for s in sched:
        si.write(f"{s['name']},{s['start']},{s['end']},{s['end']-s['start']}\n")
    csv = si.getvalue()
    return Response(csv, mimetype='text/csv', headers={'Content-Disposition': 'attachment; filename=schedule.csv'})

if __name__ == '__main__':
    # Run from backend folder: python app.py
    app.run(host='0.0.0.0', port=5000, debug=True)
