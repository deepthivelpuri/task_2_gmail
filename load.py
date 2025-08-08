
import boto3
import base64
import os
from botocore.exceptions import NoCredentialsError
import pyodbc
from configparser import ConfigParser

# Load config
config = ConfigParser()
config.read(os.path.join(os.path.dirname(__file__), '..', 'config', 'config.ini'))

BUCKET = config.get('S3', 'BUCKET_NAME')
PREFIX = config.get('S3', 'FOLDER_PREFIX')

SQL_CFG = config['SQLServer']
