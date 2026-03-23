from requests.auth import HTTPBasicAuth

# Configuración de Jira
JIRA_URL = "https://eduardoarcegaxiola982.atlassian.net"
EMAIL = "eduardoarcegaxiola982@gmail.com"
API_TOKEN = "TU_TOKEN"
PROJECT_KEY = "CT"

# Custom fields
FIELD_MONTO = "customfield_10137"
FIELD_CATEGORIA = "customfield_10138"

# Auth
auth = HTTPBasicAuth(EMAIL, API_TOKEN)