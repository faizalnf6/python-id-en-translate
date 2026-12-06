# Indo → English Translator (Grok + Google + Dictionary)

Lightweight Indonesian to English translation with 3 backends:

| Method       | Quality     | Speed   | Offline | Need API Key |
|--------------|-------------|---------|---------|--------------|
| **google**   | Good        | Fast    | No      | No           |
| **grok**     | Excellent   | Medium  | No      | Yes (xAI)    |
| **dictionary** | Basic     | Instant | Yes     | No           |

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env and put your XAI_API_KEY
