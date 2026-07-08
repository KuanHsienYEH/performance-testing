# Locust Load Testing

Load testing a Python app with [Locust](https://locust.io) and finding its bottleneck.

The system under test (`load_test_tasks.py`) is sample code from ASU CSE 565. It is not modified — `app.py` is a small Flask wrapper that imports the original functions and exposes each one as an HTTP endpoint for Locust to test.

## Run

```bash
pip install -r requirements.txt

# Terminal 1
python3 app.py        # http://localhost:5001

# Terminal 2
locust -f locustfile.py --host http://localhost:5001
```

Open http://localhost:8089 and enter the number of users.

## Results

- The system caps at about **80 successful requests/second**, reached already at 200 users. Large failures (timeouts) start between 400 and 600 users.
- Response time degrades before failures appear: from 200 to 400 users, failures stayed near 0% but median response time grew from 430 ms to 2,300 ms.
- An isolation test (`locustfile_iso.py`, 500 users, one task at a time) proved the bottleneck: the CPU-heavy sorting task alone caused 37% failures, while the light logging task at the same load ran with 0% failures. Because of the Python GIL, the sorting task blocks the whole single-process server.