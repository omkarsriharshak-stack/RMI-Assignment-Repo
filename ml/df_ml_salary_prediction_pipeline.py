import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions
import pandas as pd


def predict_salary_of_job(data_df: pd.DataFrame):
    """Dummy local version just for assignment demo."""
    data_df["predicted_salary"] = data_df["salary_min"] * 1.1
    return data_df["predicted_salary"].iloc[0]


class PredictSalary(beam.DoFn):
    def process(self, element):
        df = pd.DataFrame([element])
        element["predicted_salary"] = float(predict_salary_of_job(df))
        return [element]


def run():
    options = PipelineOptions(
        project='your-gcp-project-id',        
        region='us-central1',
        temp_location='gs://your-bucket/temp',
        runner='DataflowRunner'
    )

    with beam.Pipeline(options=options) as p:
        (
            p
            | "Read from BigQuery" >> beam.io.ReadFromBigQuery(
                table='your_dataset.preprocessed_job_posting')
            | "Predict Salary" >> beam.ParDo(PredictSalary())
            | "Write to BigQuery" >> beam.io.WriteToBigQuery(
                table='your_dataset.predicted_salary_per_month',
                schema=('job_title:STRING,month:INTEGER,'
                        'salary_min:FLOAT,company_name:STRING,'
                        'predicted_salary:FLOAT'),
                write_disposition=beam.io.BigQueryDisposition.WRITE_TRUNCATE
            )
        )

if __name__ == "__main__":
    run()
