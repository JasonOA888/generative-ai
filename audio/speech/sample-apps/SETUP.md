# Self-paced environment setup for Audio/Speech sample apps

This guide will help you set up your environment to run the audio and speech sample applications in this repository.

## Prerequisites

1. **Google Cloud Account**: If you don't have one, [create a Google Account](https://accounts.google.com/SignUp).

2. **Google Cloud Project**: 
   - Sign in to the [Google Cloud Console](http://console.cloud.google.com/)
   - Create a new project or reuse an existing one
   - Note your **Project ID** (you'll need it later)

3. **Enable Billing**: 
   - [Enable billing](https://console.cloud.google.com/billing) in the Cloud Console
   - New Google Cloud users are eligible for the [$300 USD Free Trial](http://cloud.google.com/free)

## Start Cloud Shell

While Google Cloud can be operated remotely, in this codelab you will be using [Google Cloud Shell](https://cloud.google.com/cloud-shell/), a command line environment running in the Cloud.

From the [Google Cloud Console](https://console.cloud.google.com/), click the Cloud Shell icon on the top right toolbar.

It should only take a few moments to provision and connect to the environment. When it is finished, you should see a terminal window.

This virtual machine is loaded with all the development tools you'll need. It offers a persistent 5GB home directory, and runs on Google Cloud, greatly enhancing network performance and authentication.

## Authentication

Once connected to Cloud Shell, confirm that you are authenticated:

```bash
gcloud auth list
```

You should see your account listed. If the project is not set correctly:

```bash
gcloud config set project <YOUR_PROJECT_ID>
```

## Enable the Required APIs

For audio and speech applications, you'll need to enable the following APIs:

```bash
gcloud services enable speech.googleapis.com \
    texttospeech.googleapis.com \
    aiplatform.googleapis.com \
    cloudfunctions.googleapis.com \
    run.googleapis.com \
    cloudbuild.googleapis.com
```

After some time, you should see the operation finish successfully:

```
Operation "operations/acf.xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx" finished successfully.
```

## Environment Variables

Set the following environment variables for your application:

```bash
export GOOGLE_CLOUD_PROJECT='<Your Google Cloud Project ID>'
export GOOGLE_CLOUD_REGION='us-central1'  # Or your preferred region
```

## Clone the Repository

Clone the repository in Cloud Shell:

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git
cd generative-ai/audio/speech/sample-apps
```

## Next Steps

Now that your environment is set up, you can:

1. Navigate to the specific sample app directory (e.g., `live-translator/`)
2. Follow the instructions in that app's README.md to run the application

## Additional Resources

- For more detailed setup instructions, see the main [gemini/sample-apps/SETUP.md](../../../gemini/sample-apps/SETUP.md)
- [Speech-to-Text Documentation](https://cloud.google.com/speech-to-text/docs)
- [Text-to-Speech Documentation](https://cloud.google.com/text-to-speech/docs)
- [Vertex AI Documentation](https://cloud.google.com/vertex-ai/docs)
