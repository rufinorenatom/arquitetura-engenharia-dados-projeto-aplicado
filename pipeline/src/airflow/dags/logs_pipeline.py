from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.sensors.filesystem import FileSensor
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
from datetime import datetime, timedelta
import subprocess

default_args = {
    "owner": "renato",
    "depends_on_past": False,
    "start_date": datetime(2025, 8, 16),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": True,
    "email": ["ops@minhaempresa.com"]
}

with DAG(
    dag_id="api_logs_pipeline",
    default_args=default_args,
    schedule_interval="@hourly",
    catchup=False
) as dag:

    # 1. Espera por novos arquivos de log
    wait_for_file = FileSensor(
        task_id="wait_for_log_file",
        fs_conn_id="fs_default",
        filepath="data/logs/",
        poke_interval=300,
        mode="reschedule"
    )

    # 2. Executa o producer Python
    def run_producer():
        subprocess.run(["python3", "/opt/pipeline/producer.py"], check=True)

    produce_task = PythonOperator(
        task_id="produce_to_kafka",
        python_callable=run_producer
    )

    # 3. Dispara o job Spark
    spark_task = SparkSubmitOperator(
        task_id="run_spark_job",
        application="/opt/pipeline/spark_process.py",
        conn_id="spark_default",
        verbose=True
    )

    # 4. Validação de arquivos em HDFS
    validate_hdfs = BashOperator(
        task_id="validate_hdfs_output",
        bash_command=(
            "hdfs dfs -test -e /api_logs/enriched && "
            "echo 'HDFS files OK' || exit 1"
        )
    )

    # Orquestração
    wait_for_file >> produce_task >> spark_task >> validate_hdfs
