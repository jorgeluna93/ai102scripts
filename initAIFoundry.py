import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.mgmt.cognitiveservices import CognitiveServicesManagementClient
from azure.mgmt.resource import ResourceManagementClient

#Read Environment variables
load_dotenv()

#Set-up vars for create resources for AI Foundry
subscription_id = os.getenv('SUBSCRIPTION_ID') #subscription id
location = os.getenv('REGION') #region
resource_group_name = '-foundry-gp' #name of resource group
foundry_resource_name = '-foundry-rs' #name of ai foundry resource
foundry_project_name = '-foundry-pj' #name of ai foundry project resource


# Create Resource Group
resource_client = ResourceManagementClient(DefaultAzureCredential(), subscription_id)
rg_result = resource_client.resource_groups.create_or_update(
    resource_group_name,
    {
        "location": os.getenv('REGION')
    }
)

print(f"Provisioned resource group with ID: {rg_result.id}")

#Create Client
client = CognitiveServicesManagementClient(
    credential=DefaultAzureCredential(), 
    subscription_id=subscription_id,
    api_version="2025-04-01-preview"
)

# Create resource
resource = client.accounts.begin_create(
    resource_group_name=resource_group_name,
    account_name=foundry_resource_name,
    account={
        "location": location,
        "kind": "AIServices",
        "sku": {"name": "S0",},
        "identity": {"type": "SystemAssigned"},
        "properties": {
            "allowProjectManagement": True,
            "customSubDomainName": foundry_resource_name
        }
    }
)

# Wait for the resource creation to complete
resource_result = resource.result()

# Create default project
project = client.projects.begin_create(
    resource_group_name=resource_group_name,
    account_name=foundry_resource_name,
    project_name=foundry_project_name,
    project={
        "location": location,
        "identity": {
            "type": "SystemAssigned"
        },
        "properties": {}
    }
)

