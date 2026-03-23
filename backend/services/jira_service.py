from config_local import JIRA_URL, EMAIL, API_TOKEN
import requests
import base64


def obtener_solicitudes():

    token = f"{EMAIL}:{API_TOKEN}"
    encoded = base64.b64encode(token.encode()).decode()

    headers = {
        "Authorization": f"Basic {encoded}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    url = f"{JIRA_URL}/rest/api/3/search/jql"

    jql = "created >= -30d"

    body = {
        "jql": jql,
        "maxResults": 50,
        "fields": ["summary", "status", "created", "resolutiondate"]
    }

    response = requests.post(url, headers=headers, json=body)

    if response.status_code == 200:
        data = response.json()
        issues = data.get("issues", [])

        if issues:
            print(f" Jira OK: {len(issues)} issues")
            return issues

    # FALLBACK (si Jira falla)
    print(" Jira vacío → usando datos simulados")

    return [
    {
        "key": "CT-1",
        "fields": {
            "status": {"name": "Compra Completada"},
            "created": "2026-03-01T08:00:00+00:00",
            "resolutiondate": "2026-03-01T11:30:00+00:00",  # 3.5h
            "customfield_10137": 1200,
            "customfield_10138": {"value": "Hardware"}
        }
    },
    {
        "key": "CT-2",
        "fields": {
            "status": {"name": "Compra Completada"},
            "created": "2026-03-02T09:00:00+00:00",
            "resolutiondate": "2026-03-02T12:45:00+00:00",  # 3.75h
            "customfield_10137": 800,
            "customfield_10138": {"value": "Software"}
        }
    },
    {
        "key": "CT-3",
        "fields": {
            "status": {"name": "Compra Completada"},
            "created": "2026-03-03T10:00:00+00:00",
            "resolutiondate": "2026-03-03T13:30:00+00:00",  # 3.5h
            "customfield_10137": 600,
            "customfield_10138": {"value": "Servicio"}
        }
    },
    {
        "key": "CT-4",
        "fields": {
            "status": {"name": "Compra Completada"},
            "created": "2026-03-04T07:30:00+00:00",
            "resolutiondate": "2026-03-04T11:15:00+00:00",  # 3.75h
            "customfield_10137": 1500,
            "customfield_10138": {"value": "Otro"}
        }
    },
    {
        "key": "CT-5",
        "fields": {
            "status": {"name": "Rechazada"},
            "created": "2026-03-05T08:00:00+00:00",
            "resolutiondate": "2026-03-05T12:00:00+00:00",  # 4h
            "customfield_10137": 400,
            "customfield_10138": {"value": "Hardware"}
        }
    },
    {
        "key": "CT-6",
        "fields": {
            "status": {"name": "Compra Completada"},
            "created": "2026-03-06T09:15:00+00:00",
            "resolutiondate": "2026-03-06T13:00:00+00:00",  # 3.75h
            "customfield_10137": 950,
            "customfield_10138": {"value": "Software"}
        }
    },
    {
        "key": "CT-7",
        "fields": {
            "status": {"name": "En Proceso de Adquisición"},
            "created": "2026-03-07T10:00:00+00:00",
            "resolutiondate": None,
            "customfield_10137": 700,
            "customfield_10138": {"value": "Servicio"}
        }
    }
    ]   