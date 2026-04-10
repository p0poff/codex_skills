
import argparse
import json
import requests
from requests.auth import HTTPBasicAuth

def get_task_description(issue_key, email, api_token, jira_url):
    """Fetches the description of a Jira issue."""
    url = f"{jira_url}/rest/api/3/issue/{issue_key}"
    auth = HTTPBasicAuth(email, api_token)
    headers = {"Accept": "application/json"}

    response = requests.get(url, headers=headers, auth=auth)
    response.raise_for_status()  # Raise an exception for bad status codes
    data = response.json()
    return data.get('fields', {}).get('description', 'Description not found')

def add_comment_to_task(issue_key, comment_text, email, api_token, jira_url):
    """Adds a comment to a Jira issue."""
    url = f"{jira_url}/rest/api/3/issue/{issue_key}/comment"
    auth = HTTPBasicAuth(email, api_token)
    payload = {
        "body": {
            "type": "doc",
            "version": 1,
            "content": [
                {
                    "type": "paragraph",
                    "content": [
                        {"type": "text", "text": comment_text}
                    ]
                }
            ]
        }
    }
    headers = {"Accept": "application/json", "Content-Type": "application/json"}

    response = requests.post(url, json=payload, headers=headers, auth=auth)
    response.raise_for_status()
    return response.json()

def main():
    parser = argparse.ArgumentParser(description="Add comment to Jira task or get task description.")
    parser.add_argument("issue_key", help="Jira issue key (e.g., CRM-3012)")
    parser.add_argument("-c", "--comment", help="Text of the comment to add. If not provided, task description will be printed.")
    parser.add_argument("-e", "--email", default="vpopov@alliancedigital.tech", help="Jira email address.")
    parser.add_argument("-t", "--token", default="ATATT3xFfGF0uEDkYCzMh_UwQWYvWmqeP2qrdy8quQ5elEePXWi1dfxjBKDiaiUecKfbPWHhdA1NxhgAzx1rPtccKAFCcuc0hI1_OYlRDo0vwarS8_wzqfXOskrxPcsIgeprSV-uAAEUrGlv6hOs9rfarLpKt-7QXb3eaJJWS5ouEkhFWdfa5XQ=01331715", help="Jira API token.")
    parser.add_argument("-u", "--url", default="https://alliancedigital.atlassian.net", help="Jira API base URL.")

    args = parser.parse_args()

    if args.comment:
        try:
            response = add_comment_to_task(args.issue_key, args.comment, args.email, args.token, args.url)
            print(f"Comment added successfully. Response: {json.dumps(response, indent=2)}")
        except requests.exceptions.RequestException as e:
            print(f"Error adding comment: {e}")
    else:
        try:
            description = get_task_description(args.issue_key, args.email, args.token, args.url)
            print(f"Task Description ({args.issue_key}):\n{description}")
        except requests.exceptions.RequestException as e:
            print(f"Error fetching task description: {e}")

if __name__ == "__main__":
    main()
