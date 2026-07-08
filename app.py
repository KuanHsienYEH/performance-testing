from flask import Flask, jsonify

from load_test_tasks import (
    data_processing,
    database_query,
    api_request,
    file_io,
    computation_task,
    logging_task,
)

app = Flask(__name__)


@app.route("/data-processing")
def run_data_processing():
    return jsonify({"task": "data_processing", "result": data_processing()})


@app.route("/database-query")
def run_database_query():
    return jsonify({"task": "database_query", "result": database_query()})


@app.route("/api-request")
def run_api_request():
    status = api_request()
    if status is None:
        # The original function returns None on a request exception
        return jsonify({"task": "api_request", "error": "external request failed"}), 502
    return jsonify({"task": "api_request", "status": status})


@app.route("/file-io")
def run_file_io():
    return jsonify({"task": "file_io", "result": file_io()})


@app.route("/computation")
def run_computation():
    return jsonify({"task": "computation", "result": computation_task()})


@app.route("/logging")
def run_logging():
    return jsonify({"task": "logging", "result": logging_task()})


@app.route("/")
def index():
    return jsonify({"status": "ok", "endpoints": [
        "/data-processing", "/database-query", "/api-request",
        "/file-io", "/computation", "/logging",
    ]})


if __name__ == "__main__":
    # threaded=True allows concurrent request handling
    app.run(host="0.0.0.0", port=5001, threaded=True)