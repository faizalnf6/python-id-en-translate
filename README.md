# Indonesia - English Translator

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
cp .env.example .env
# Edit .env and put your XAI_API_KEY
```

## License

This project is licensed under the **CeCILL-B** (or **CeCILL**) Free Software License Agreement. See the [LICENSE](LICENSE) file or [cecill.info](https://cecill.info/) for details.
