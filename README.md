# 🚀 Quick Setup & Run Instructions

### 1. Install Dependencies
Open your terminal and run:
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Create a `.env` file in the root directory and add:
```env
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
MY_WHATSAPP_NUMBER=whatsapp:+923XXXXXXXXX

AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name
```

---

### 3. Running the Chatbot (Step-by-Step)

#### **Terminal 1: Start FastAPI Server**
```bash
cd main-project
uvicorn app:app --reload --port 5000
```

#### **Terminal 2: Start Ngrok Webhook Tunnel**
```bash
ngrok http 5000
```
Copy the generated forwarding **HTTPS URL** (e.g., `https://xxxx.ngrok-free.app`).

#### **Step 3: Update Twilio Settings**
1. Open your **Twilio Console** -> **Sandbox settings**.
2. Paste the HTTPS URL in the **"When a message comes in"** field and append `/whatsapp` at the end:
   `https://xxxx.ngrok-free.app/whatsapp`
3. Set the method to **POST** and click **Save**.
4. Send a WhatsApp message to your Twilio Sandbox number to test!
