import argparse  # Импортируем argparse
import os

import requests

GITLAB_TOKEN = 'TOKEN'


def get_gitlab_mr_diff(gitlab_url, project_path, mr_iid, private_token):
    """
    Fetches the diff of a GitLab Merge Request.

    Args:
        gitlab_url (str): The base URL of your GitLab instance (e.g., 'https://gitlab.example.com').
        project_path (str): The path of the project (e.g., 'group/subgroup/project').
        mr_iid (str): The internal ID of the Merge Request.
        private_token (str): Your GitLab personal access token.

    Returns:
        str: The diff content, or an error message.
    """
    # URL-encode the project path
    encoded_project_path = requests.utils.quote(project_path, safe="")
    api_url = f"{gitlab_url}/api/v4/projects/{encoded_project_path}/merge_requests/{mr_iid}/changes"
    headers = {"Authorization": f"Bearer {private_token}", "Accept": "application/json"}

    try:
        response = requests.get(api_url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        diff_data = response.json()

        if "error" in diff_data:
            return f"Error fetching diff: {diff_data['error']}"

        diff_output = ""
        for file_diff in diff_data.get("changes", []):
            diff_output += f"--- a/{file_diff['old_path']}\n"
            diff_output += f"+++ b/{file_diff['new_path']}\n"
            diff_output += file_diff.get("diff", "") + "\n\n"
        return diff_output

    except requests.exceptions.RequestException as e:
        return f"Request error: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"


def get_gitlab_mr_info(gitlab_url, project_path, mr_iid, private_token):
    """
    Fetches general information of a GitLab Merge Request, including the target branch.

    Args:
        gitlab_url (str): The base URL of your GitLab instance (e.g., 'https://gitlab.example.com').
        project_path (str): The path of the project (e.g., 'group/subgroup/project').
        mr_iid (str): The internal ID of the Merge Request.
        private_token (str): Your GitLab personal access token.

    Returns:
        dict: A dictionary containing MR information, or None if an error occurs.
    """
    encoded_project_path = requests.utils.quote(project_path, safe="")
    # API endpoint for a single merge request
    api_url = (
        f"{gitlab_url}/api/v4/projects/{encoded_project_path}/merge_requests/{mr_iid}"
    )
    headers = {"Authorization": f"Bearer {private_token}", "Accept": "application/json"}

    try:
        response = requests.get(api_url, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        mr_data = response.json()
        return mr_data

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None


def parse_gitlab_mr_url(url):
    # Определяем базовый URL GitLab динамически из переданного URL
    # Предполагаем, что URL начинается с https:// и заканчивается на /
    if not url.startswith("https://"):
        raise ValueError("URL must start with https://")

    base_url = url.split("/", 3)[0] + "//" + url.split("/", 3)[2]
    _DF = "/-/merge_requests/"

    # Ищем позицию _DF в URL
    try:
        mr_index = url.index(_DF)
    except ValueError:
        raise ValueError(
            f"Invalid GitLab merge request URL format. Could not find '{_DF}'."
        )

    # Извлекаем путь проекта до _DF
    project_path = url[len(base_url) + 1 : mr_index]
    # Извлекаем IID MR после _DF
    mr_iid = url[mr_index + len(_DF) :]

    # Проверяем, что project_path и mr_iid не пустые
    if not project_path or not mr_iid:
        raise ValueError(
            "Invalid GitLab merge request URL format. Project path or MR ID is missing."
        )

    return base_url, project_path, mr_iid


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Fetch diff for a GitLab Merge Request."
    )
    parser.add_argument("mr_url", help="The full URL of the GitLab Merge Request.")
    parser.add_argument(
        "-t",
        "--token",
        help="Your GitLab personal access token. If not provided, you'll be prompted.",
        default=None,
    )

    args = parser.parse_args()

    URL = args.mr_url

    try:
        gitlab_url, project_path, mr_iid = parse_gitlab_mr_url(URL)
    except ValueError as e:
        print(f"Error parsing URL: {e}")
        exit(1)  # Выходим с кодом ошибки

    # Используем токен из аргументов, если он предоставлен, иначе запрашиваем
    gitlab_private_token = args.token
    if not gitlab_private_token:
        gitlab_private_token = GITLAB_TOKEN

    if not gitlab_private_token:
        print("Error: GitLab private token is required.")
        exit(1)  # Выходим с кодом ошибки
    else:
        mr_diff = get_gitlab_mr_diff(
            gitlab_url, project_path, mr_iid, gitlab_private_token
        )
        print(mr_diff)
        mr_info = get_gitlab_mr_info(
            gitlab_url, project_path, mr_iid, gitlab_private_token
        )
        if mr_info == None:
            print("Target branch: is none")
        else:
            print(f"Target branch: {mr_info.get('target_branch')}")
