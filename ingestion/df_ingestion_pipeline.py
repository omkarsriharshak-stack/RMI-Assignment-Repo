import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions, StandardOptions
import json
import datetime

class ParseJobPostings(beam.DoFn):
    def process(self, element):
        record = json.loads(element)
        record['ingestion_time'] = datetime.datetime.utcnow().isoformat()
        return [record]

def run():
    options = PipelineOptions(
        streaming=True,
        project='your-gcp-project-id',         
        region='us-central1',
        temp_location='gs://your-bucket/temp', 
        runner='DataflowRunner'
    )

    with beam.Pipeline(options=options) as p:
        (
            p
            | "Read from Pub/Sub" >> beam.io.ReadFromPubSub(
                topic="projects/your-gcp-project-id/topics/job_postings")
            | "Window into 60s" >> beam.WindowInto(beam.window.FixedWindows(60))
            | "Parse JSON" >> beam.ParDo(ParseJobPostings())
            | "Write to BigQuery" >> beam.io.WriteToBigQuery(
                table='your_dataset.raw_job_posting',
                schema=('job_title:STRING,posted_date:DATE,salary_min:FLOAT,'
                        'salary_max:FLOAT,company_name:STRING,location:STRING,'
                        'description:STRING,ingestion_time:TIMESTAMP'),
                write_disposition=beam.io.BigQueryDisposition.WRITE_APPEND
            )
        )

if __name__ == "__main__":
    run()
