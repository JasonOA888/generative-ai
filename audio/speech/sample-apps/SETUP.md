# Setup Instructions for Audio/Speech Sample Applications

This guide covers the prerequisites and setup steps for running the audio/speech sample applications.

## Prerequisites

### 1. Google Cloud Project

- A Google Cloud Project with billing enabled
- The project ID (will be referred to as `YOUR_PROJECT_ID`)

### 2. Cloud Shell (Recommended)

These samples are designed to run in [Google Cloud Shell](https://cloud.google.com/shell), which comes pre-installed with all necessary tools.

[![Open in Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.svg)](https://shell.cloud.google.com)

## Enable Required APIs

Before running the sample applications, enable the following APIs in your Google Cloud project:

### Option A: Using Cloud Console

1. Go to the [API Library](https://console.cloud.google.com/apis/library)
2. Enable the following APIs:
   - **Cloud Speech-to-Text API**
   - **Cloud Text-to-Speech API**
   - **Vertex AI API** (if using AI Platform features)

### Option B: Using gcloud CLI

```bash
# Enable Speech-to-Text API
gcloud services enable speech.googleapis.com

# Enable Text-to-Speech API
gcloud services enable texttospeech.googleapis.com

# Enable Vertex AI API (if needed)
gcloud services enable aiplatform.googleapis.com
```

## Authentication

### Set Application Default Credentials

```bash
# Authenticate with Google Cloud
gcloud auth application-default login

# Set your project ID
gcloud config set project YOUR_PROJECT_ID
```

## Environment Variables

Most sample applications require the following environment variables:

```bash
export GOOGLE_CLOUD_PROJECT='YOUR_PROJECT_ID'
export GOOGLE_CLOUD_REGION='us-central1'  # Change if needed
```

Sample-specific requirements are documented in each application's README.

## Next Steps

After completing this setup:

1. Navigate to the specific sample application directory (e.g., `live-translator/`)
2. Follow the instructions in that application's README.md

## Troubleshooting

### API Not Enabled Error

If you see an error like "API has not been used in project", ensure you've enabled the required APIs above.

### Authentication Error

If you see authentication errors, run:

```bash
gcloud auth application-default login
```

### Region Not Supported

Not all regions support all APIs. Common regions for speech APIs:
- `us-central1`
- `us-east1`
- `europe-west1`
- `asia-east1`

Check the [API regions documentation](https://cloud.google.com/speech-to-text/docs/locations) for the latest information.

## Additional Resources

- [Speech-to-Text Documentation](https://cloud.google.com/speech-to-text/docs)
- [Text-to-Speech Documentation](https://cloud.google.com/text-to-speech/docs)
- [Vertex AI Documentation](https://cloud.google.com/vertex-ai/docs)
- [Cloud Shell Documentation](https://cloud.google.com/shell/docs)
