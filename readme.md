# 🤖 Gemini Gmail Triage Agent (CLI)

An autonomous command-line agent powered by **Gemini 2.5 Flash-Lite** that securely connects to your Gmail inbox to summarize unread messages and intelligently identify urgent tasks.

---

## 🎯 Overview
This is a **CLI (Command Line Interface)** agent designed for high-speed email management. It acts as a digital gatekeeper, using LLM reasoning to distinguish between routine newsletters and critical security or client alerts—all without you having to open a browser.

## 🚀 Key Features
- **Intelligent Triage:** Understands the *intent* of an email, not just keywords.
- **Urgency Detection:** Automatically flags messages requiring immediate human attention.
- **Privacy-First:** Uses `readonly` Gmail scopes—the agent can read, but never delete or modify mail.
- **Persistent Auth:** Local OAuth2 token storage means you only log in once.

## 🛠️ Technical Stack
- **AI Brain:** Gemini 2.5 Flash-Lite (via `google-genai` SDK)
- **Data Source:** Google Gmail API v1
- **Language:** Python 3.11+
- **Environment:** CLI / Terminal

## 📥 Installation

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/your-username/gemini-gmail-agent.git](https://github.com/your-username/gemini-gmail-agent.git)
   cd gemini-gmail-agent
   ## 🔑 Authentication Setup

This agent requires two types of credentials to function:
1. **Gemini API Key:** For the "AI Brain" to process text.
2. **Google OAuth `credentials.json`:** To allow the agent to securely "talk" to the Gmail API.

### How to get `credentials.json`:
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project named `Gmail-Agent`.
3. In the search bar, type **"Gmail API"** and click **Enable**.
4. Go to **"OAuth consent screen"**, choose **External**, and fill in the basic app name/email info.
5. Go to the **"Credentials"** tab:
   - Click **Create Credentials** -> **OAuth client ID**.
   - Select **Desktop app** as the application type.
   - Click **Create**.
6. Download the JSON file, rename it to `credentials.json`, and place it in the project folder.

