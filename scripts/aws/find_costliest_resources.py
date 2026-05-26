import boto3
from datetime import datetime, timedelta
import sys
from collections import defaultdict

def get_costliest_resources(days=30):
    client = boto3.client('ce')

    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days)

    # Dictionary to aggregate costs: {(service, resource_id): {cost: float, unit: str}}
    aggregated_costs = defaultdict(lambda: {'cost': 0.0, 'unit': ''})

    try:
        token = None
        while True:
            params = {
                'TimePeriod': {
                    'Start': start_date.strftime('%Y-%m-%d'),
                    'End': end_date.strftime('%Y-%m-%d')
                },
                'Granularity': 'DAILY',  # Use DAILY to avoid MONTHLY alignment issues
                'Metrics': ['UnblendedCost'],
                'GroupBy': [
                    {'Type': 'DIMENSION', 'Key': 'SERVICE'},
                    {'Type': 'DIMENSION', 'Key': 'RESOURCE_ID'}
                ]
            }

            if token:
                params['NextPageToken'] = token

            response = client.get_cost_and_usage(**params)

            for period in response['ResultsByTime']:
                for group in period['Groups']:
                    service = group['Keys'][0]
                    resource_id = group['Keys'][1]
                    cost = float(group['Metrics']['UnblendedCost']['Amount'])
                    unit = group['Metrics']['UnblendedCost']['Unit']

                    if cost > 0:
                        key = (service, resource_id)
                        aggregated_costs[key]['cost'] += cost
                        aggregated_costs[key]['unit'] = unit

            token = response.get('NextPageToken')
            if not token:
                break

        # Convert to list and sort by cost descending
        resource_costs = []
        for (service, resource_id), data in aggregated_costs.items():
            resource_costs.append({
                'Service': service,
                'ResourceID': resource_id,
                'Cost': data['cost'],
                'Currency': data['unit']
            })

        resource_costs.sort(key=lambda x: x['Cost'], reverse=True)
        return resource_costs

    except Exception as e:
        print(f"Error fetching cost data: {e}")
        print("\nNote: Grouping by RESOURCE_ID requires 'Resource Level Data' to be enabled in AWS Cost Explorer settings.")
        sys.exit(1)

def main():
    print("Fetching costliest resources from the last 30 days...")
    resources = get_costliest_resources()

    if not resources:
        print("No cost data found or all costs are 0.")
        return

    print(f"\n{'Service':<30} {'Resource ID':<50} {'Cost':<10}")
    print("-" * 95)
    for res in resources[:20]: # Show top 20
        print(f"{res['Service']:<30} {res['ResourceID']:<50} {res['Cost']:>8.2f} {res['Currency']}")

if __name__ == "__main__":
    main()
