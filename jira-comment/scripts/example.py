import requests
from requests.auth import HTTPBasicAuth

url = "https://alliancedigital.atlassian.net/rest/api/3/issue/CRM-3012/comment"
# https://alliancedigital.atlassian.net/browse/CRM-3012
token = "ATATT3xFfGF0uEDkYCzMh_UwQWYvWmqeP2qrdy8quQ5elEePXWi1dfxjBKDiaiUecKfbPWHhdA1NxhgAzx1rPtccKAFCcuc0hI1_OYlRDo0vwarS8_wzqfXOskrxPcsIgeprSV-uAAEUrGlv6hOs9rfarLpKt-7QXb3eaJJWS5ouEkhFWdfa5XQ=01331715"
# token = "ATATT3xFfGF00RuDLiDrhv22YyKqGXhl7DLbR0mFQbqUu864xIeTOmG2pkYEpxH-jrDgxEhyh-pXIwiMH4VP9PoGIRo1u6b_rqCylWd-EgzYe27YAOtlrIGsjTMioljI66yZpA4DLKb_KYoPK7ZmlTNVwWUzKzz-_pCsHLkZNWWXPr2G1x71tyM=0E2AFD38"

payload = {
    "body": {
        "type": "doc",
        "version": 1,
        "content": [
            {
                "type": "paragraph",
                "content": [
                    {"type": "text", "text": "Комментарий через API"}
                ]
            }
        ]
    }
}

response = requests.post(
    url,
    json=payload,
    auth=HTTPBasicAuth("vpopov@alliancedigital.tech", token),
    headers={"Accept": "application/json", "Content-Type": "application/json"}
)

print(response.status_code, response.text)
