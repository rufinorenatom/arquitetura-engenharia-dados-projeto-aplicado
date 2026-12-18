import os
import csv
import json
import glob
import time
from kafka import KafkaConsumer, KafkaProducer

# Configurações do Kafka
KAFKA_BOOTSTRAP = "localhost:9092"
TOPIC = "logs-raw"

def create_producer():
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )

def read_and_produce_logs(producer, log_dir):
    os.chdir(log_dir)
    
    fieldnames = ("timestamp","method","url","authorization","user_agent","content_type","payload","status_code","response_time_ms")
    # Assumindo arquivos .log ou .json em log_dir
    for filepath in glob.glob("*.csv"):
        with open(filepath, "r", encoding='utf-8', newline='') as f:
            count = 0
            csv_reader = csv.DictReader(f, fieldnames)
            for line in csv_reader:
                try:
                    if count != 0:
                        json_str = json.dumps(line)
                        record = json.loads(json_str)
                except json.JSONDecodeError:
                    continue
                if count != 0:
                    producer.send(TOPIC, value=record)
                    producer.flush()
                count+=1
                # time.sleep(0.01)  # pequeno throttle opcional

if __name__ == "__main__":
    producer = create_producer()
    read_and_produce_logs(producer, 'C:/projects/xpe/projeto-aplicado/pipeline/src/data/files')
    producer.close()
