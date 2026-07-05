# Azure Text Insights

A Flask web app that runs three Azure AI Language features on any text you paste in:

- **Language detection** – identifies the language and confidence score
- **PII redaction** – detects and masks personal info (names, emails, phone numbers, credit cards, etc.)
- **Abstractive summarization** – generates a short, original-worded summary

## Demo

Paste text → click **Analyze** → results appear in three cards (language, redacted text + detected entities, and summary).

## Tech stack

- Python / Flask
- Azure AI Language (Cognitive Services)
- HTML / CSS / vanilla JavaScript frontend
- Gunicorn (production server)

## Project structure
azure-text-service/
├── app.py                      # Flask routes
├── config.py                   # loads env vars
├── requirements.txt
├── .env.example                # template for secrets
├── .gitignore
├── services/
│   └── language_service.py     # Azure API calls
├── templates/
│   └── index.html
└── static/
└── style.css

## Setup

### 1. Clone and install

```bash
git clone https://github.com/<your-username>/azure-text-service.git
cd azure-text-service
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure secrets

Copy the example file and fill in your own Azure credentials:

```bash
cp .env.example .env
```

Then edit `.env`:
AZURE_LANGUAGE_ENDPOINT=https://your-resource-name.cognitiveservices.azure.com/
AZURE_LANGUAGE_KEY=your-key-here

Get these from the Azure Portal → your Language resource → **Keys and Endpoint**.

### 3. Run

```bash
python app.py
```

Open http://127.0.0.1:5000

## Deployment (Azure App Service)

```bash
az login
az webapp up --name <your-app-name> --resource-group <your-rg> --runtime "PYTHON:3.11" --sku B1
```

Set secrets as App Settings (never commit them):

```bash
az webapp config appsettings set \
  --name <your-app-name> --resource-group <your-rg> \
  --settings AZURE_LANGUAGE_ENDPOINT="<your-endpoint>" AZURE_LANGUAGE_KEY="<your-key>"

az webapp config set --name <your-app-name> --resource-group <your-rg> \
  --startup-file "gunicorn --bind=0.0.0.0 app:app"
```

## Notes

- Abstractive summarization requires a Standard (S) tier resource in a supported region.
- It works best with longer text; very short input may return a near-identical summary.
- Max input length is capped at 5000 characters in this app.

## License

MIT