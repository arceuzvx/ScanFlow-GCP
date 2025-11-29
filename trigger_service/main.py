import os
import json
import base64
from flask import Flask, request
from google.cloud import run_v2

app = Flask(__name__)

@app.route("/", methods=["POST"])
def index():
    envelope = request.get_json()

    if not envelope:
        return ("Bad Request: No Pub/Sub message received", 400)

    if "message" not in envelope:
        return ("Bad Request: Invalid Pub/Sub message format", 400)

    message = envelope["message"]

    data = base64.b64decode(message.get("data", "")).decode("utf-8")

    # Pass event to Cloud Run Job
    # Pass event to Cloud Run Job
    client = run_v2.JobsClient()
    request_obj = run_v2.RunJobRequest(
        name=f"projects/{os.getenv('PROJECT_ID')}/locations/{os.getenv('REGION')}/jobs/scanflow-scanner",
        overrides=run_v2.RunJobRequest.Overrides(
            container_overrides=[
                run_v2.RunJobRequest.Overrides.ContainerOverride(
                    args=[f"--event={data}"]
                )
            ]
        )
    )
    operation = client.run_job(request=request_obj)

    return ("OK", 200)
