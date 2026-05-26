# AWS Costliest Resources Finder

This script helps identify the top 20 costliest resources in your AWS account over the last 30 days using the AWS Cost Explorer API.

## Prerequisites

1.  **Python 3.x**
2.  **AWS Credentials**: Ensure your environment is configured with AWS credentials (e.g., via `aws configure` or environment variables).
3.  **Permissions**: The IAM identity running the script must have `ce:GetCostAndUsage` permissions.
4.  **Cost Explorer Setting**: To group by Resource ID, you must enable **"Resource Level Data"** in your AWS Cost Explorer preferences. Note that enabling this may incur additional costs from AWS.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script:

```bash
python find_costliest_resources.py
```

The script will output a table of the top 20 resources by cost.
