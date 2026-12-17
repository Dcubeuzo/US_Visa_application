import os 
from US_Visa_application_model.constants import *
from dataclasses import dataclass
from datetime import datetime

TIMESTAMP: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@dataclass
class TrainingPipelineConfig:
    pipeline_name: str = PIPELINE_NAME
    artifact_dir: str = os.path.join(ARTIFACT_DIR, TIMESTAMP)
    timestamp: str = TIMESTAMP

training_pipeline_config: TrainingPipelineConfig = TrainingPipelineConfig()

@dataclass
class DataIngestionConfig:
    data_ingestion_dir: str = os.path.join(training_pipeline_config.artifact_dir, DATA_INGESTION_DIR_NAME)
    feature_store_file_path: str = os.path.join(data_ingestion_dir, FEATURE_STORE_DIR_NAME, FILE_NAME)
    train_file_path: str = os.path.join(data_ingestion_dir, TRAIN_DIR_NAME, FILE_NAME)
    test_file_path: str = os.path.join(data_ingestion_dir, TEST_DIR_NAME, FILE_NAME)
    test_size: float = TEST_SIZE
    random_state: int = RANDOM_STATE