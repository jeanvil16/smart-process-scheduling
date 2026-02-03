import requests
import time

BASE = 'http://127.0.0.1:5000/api'

def main():
    print('GET /processes ->', end=' ')
    r = requests.get(BASE + '/processes')
    print(r.status_code)
    procs = r.json()
    print('Current count:', len(procs))

    print('POST /processes ->', end=' ')
    r2 = requests.post(BASE + '/processes', json={'name':'test-run','arrival':9,'burst':2})
    print(r2.status_code, r2.text)
    time.sleep(0.5)

    r3 = requests.get(BASE + '/processes')
    procs = r3.json()
    print('Count after add:', len(procs))
    pid = None
    for p in procs:
        if p.get('name') == 'test-run':
            pid = p.get('id')
            break
    if not pid:
        print('test-run not found; abort')
        return
    print('Found test-run id ->', pid)

    print('DELETE /processes/{pid} ->', end=' ')
    rd = requests.delete(f"{BASE}/processes/{pid}")
    print(rd.status_code, rd.text)
    time.sleep(0.5)

    rf = requests.get(BASE + '/processes')
    print('Count after delete:', len(rf.json()))

if __name__ == '__main__':
    main()
