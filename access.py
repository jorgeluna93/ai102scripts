from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

project = AIProjectClient(
  endpoint="",  # Replace with your endpoint
  credential=DefaultAzureCredential())