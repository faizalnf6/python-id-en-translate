# Indo - English Translator (Grok + Google + BERT + Dictionary)

Lightweight Indonesian to English translation with 4 backends:

| Method         | Quality     | Speed   | Offline | Need API Key |
|----------------|-------------|---------|---------|--------------|
| **google**     | Good        | Fast    | No      | No           |
| **grok**       | Excellent   | Medium  | No      | Yes (xAI)    |
| **bert**       | Good        | Medium  | Yes     | No           |
| **dictionary** | Basic       | Instant | Yes     | No           |

## Setup

```bash
pip install -r requirements.txt
pip install pytorch-pretrained-bert
cp .env.example .env
# Edit .env and put your XAI_API_KEY
