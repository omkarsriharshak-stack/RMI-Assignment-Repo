# ---------- Base image ----------
FROM apache/beam_python3.9_sdk:2.52.0

# ---------- Working directory ----------
WORKDIR /app

# ---------- Copy all files into the image ----------
COPY . /app

# ---------- Install additional packages ----------
RUN pip install --no-cache-dir google-cloud-bigquery google-cloud-pubsub

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY df_ingestion_pipeline.py .

# ---------- Command to run the pipeline ----------
ENTRYPOINT ["python", "df_ingestion_pipeline.py"]


