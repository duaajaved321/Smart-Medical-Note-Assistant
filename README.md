# Smart Medical Note Assistant

A Streamlit application that converts unstructured practitioner notes into structured **SOAP (Subjective, Objective, Assessment, Plan)** documentation using Groq-hosted language models.

It demonstrates an end-to-end LLM application workflow: input validation, role-aware prompt construction, API integration, strict JSON Schema output, Pydantic validation, retry handling, and downloadable results.

<p align="center">
  <a href="https://smart-medical-note-assistant.streamlit.app/">Live Demo</a>
  &nbsp;•&nbsp;
  <a href="https://github.com/duaajaved321/Smart-Medical-Note-Assistant">GitHub Repository</a>
</p>


## Application Screenshots

### 1. Smart Medical Note Assistant — Input Interface

The application allows practitioners to select their role and enter unstructured clinical notes.

![Smart Medical Note Assistant - Input](ScreenShots/smart%20medical%20notes%20assistant1.png)

### 2. Generated SOAP Note

The application converts the submitted notes into structured SOAP sections: Subjective, Objective, Assessment, and Plan.

![Generated SOAP Note](ScreenShots/smart%20medical%20notes%20assistant%202.png)

**Live Demo:** https://smart-medical-note-assistant.streamlit.app/

## Project Overview

Practitioners often write clinical information as free-form notes. This application helps organize the supplied information into four SOAP sections while instructing the model not to add unsupported clinical details.

**Important:** The application is a learning/demo project. It does not replace clinical judgment, and every generated note must be reviewed by a qualified clinician.

## Key Features

- **SOAP note generation:** Organizes free-text notes into Subjective, Objective, Assessment, and Plan.
- **Practitioner context:** Includes the selected practitioner role in the prompt.
- **Grounding instructions:** Tells the model to use only the information in the source notes, preserve uncertainty and negation, and avoid inventing clinical details.
- **Strict structured output:** Uses Groq Structured Outputs with a JSON Schema for the four required SOAP fields, followed by Pydantic validation.
- **Input validation:** Rejects empty notes and notes longer than 10,000 characters.
- **Retry handling:** Retries selected temporary API failures with exponential backoff, for up to three attempts.
- **Error handling:** Handles common authentication, request, rate-limit, timeout, connection, and server errors.
- **Download:** Displays the validated SOAP sections and provides a JSON download.

## Application Workflow

The diagram shows the request path, validation checkpoints, and the main error paths.

```mermaid
flowchart TD
    A([Practitioner]) --> B[Enter notes and select role]
    B --> C[Streamlit interface<br/>main.py]
    C --> D{Input valid?}
    D -- No --> E[Show validation message]
    D -- Yes --> F[Process notes and build<br/>role-aware prompt]
    F --> G[Groq API<br/>GPT-OSS 20B]
    G --> H{Temporary API failure?}
    H -- Yes --> I[Retry with exponential backoff<br/>up to 3 attempts]
    I --> G
    H -- No --> J[Receive schema-constrained JSON]
    J --> K[Pydantic validation]
    K --> L[Display the four SOAP sections]
    L --> M[Download SOAP note as JSON]

    classDef input fill:#e8f1ff,stroke:#4779bd,color:#17365d,stroke-width:1.5px
    classDef process fill:#e9f7ef,stroke:#3d9561,color:#174d2d,stroke-width:1.5px
    classDef decision fill:#fff4d6,stroke:#c28a22,color:#65480b,stroke-width:1.5px
    classDef error fill:#fdeaea,stroke:#c45b5b,color:#702b2b,stroke-width:1.5px
    classDef output fill:#eee9ff,stroke:#8064bd,color:#38266b,stroke-width:1.5px

    class A,B input
    class C,F,G,I,J process
    class D,H decision
    class E error
    class K,L,M output
```

## Architecture and Code Structure

The application separates the user interface, Groq interaction, configuration, and response validation.

| File | Responsibility |
|---|---|
| `main.py` | Streamlit interface, user input, result display, downloads, and UI error handling |
| `medical_service.py` | Input processing, prompt construction, Groq requests, strict response schema, and retry logic |
| `config.py` | Groq API configuration, model selection, and OpenAI-compatible client setup |
| `validation.py` | Pydantic SOAP schema and JSON response validation |
| `.env.example` | Example environment variable configuration |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local secrets and generated development files |

## Tech Stack

- **Language:** Python 3.10+
- **Interface:** Streamlit
- **LLM provider:** Groq
- **Default model:** `openai/gpt-oss-20b`
- **API client:** OpenAI Python SDK using Groq's OpenAI-compatible endpoint
- **Structured output:** Groq JSON Schema mode
- **Validation:** Pydantic
- **Configuration:** python-dotenv
- **Retries:** Tenacity

The selected GPT-OSS 20B model supports Groq's strict Structured Outputs mode. See the [Groq model list](https://console.groq.com/docs/models) and [Structured Outputs documentation](https://console.groq.com/docs/structured-outputs).

## Getting Started

The application is deployed on [Streamlit Community Cloud](https://smart-medical-note-assistant.streamlit.app/). You can try the live demo or run it locally by following the steps below.

### 1. Clone the repository

```bash
git clone https://github.com/duaajaved321/Smart-Medical-Note-Assistant.git
cd Smart-Medical-Note-Assistant
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The existing OpenAI Python SDK is used with Groq's OpenAI-compatible API, so a separate Groq SDK is not required.

### 4. Configure the Groq API

Create a local `.env` file in the project root, using `.env.example` as a guide:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
```

Create an API key in the [Groq Console](https://console.groq.com/keys). The model can be changed through `GROQ_MODEL` without modifying source code, provided the selected model supports the request's structured-output configuration.

**Keep API credentials private.** Never commit your `.env` file or expose your API key in screenshots or logs. Use fictional notes when testing.

### 5. Start the application

```bash
streamlit run main.py
```

Open the local address printed in the terminal, usually [http://localhost:8501](http://localhost:8501).

## Streamlit Community Cloud Secrets

For deployment, add these entries in the app's **Settings → Secrets**:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
GROQ_MODEL = "openai/gpt-oss-20b"
```

Save the secrets and reboot the app if it does not restart automatically. Do not put API keys in GitHub.

## Example

**Input — practitioner notes**

```text
- Patient reports fever for 2 days
- Headache
- Temperature: 101°F
- No vomiting
- Assessment: Suspected viral illness
- Plan: Rest and fluids
```

**Illustrative output — SOAP JSON**

```json
{
  "subjective": "Patient reports fever for 2 days and headache. No vomiting.",
  "objective": "Temperature: 101°F.",
  "assessment": "Suspected viral illness.",
  "plan": "Rest and fluids."
}
```

This is an illustrative example, not a recorded model response. Actual wording depends on the configured model and must be checked against the original notes.

## Validation and Error Handling

The implementation includes several safeguards:

- Trims and validates the practitioner input.
- Rejects empty input and input exceeding the 10,000-character limit.
- Requests a strict JSON Schema response with exactly four string fields.
- Requires all four SOAP fields to be non-empty strings through Pydantic validation.
- Rejects unexpected fields through the Pydantic schema.
- Retries selected rate-limit, timeout, connection, and server failures up to three attempts, using exponential backoff.
- Handles common API and validation errors in the Streamlit interface.

Structured output enforces the response format; it does **not** guarantee that generated clinical content is complete or medically correct.

## Evaluation Status

No formal benchmark results or automated test suite are currently included in this repository. Therefore, no accuracy, clinical-quality, or reliability score is claimed.

A useful next evaluation step would be to build a small, de-identified or fictional test set and assess:

- **Source fidelity:** Does the output stay within the information provided?
- **Unsupported additions:** Does it introduce symptoms, findings, diagnoses, or plans absent from the input?
- **Section completeness:** Is relevant information placed in the appropriate SOAP section?
- **Schema validity:** Does every response satisfy the required JSON structure?
- **Human review:** How often do qualified reviewers need to correct the generated note?
- **Latency and failures:** How long do requests take, and how often do API or validation errors occur?

These are proposed evaluation measures, not completed experiments.

## Limitations and Responsible Use

- Only the SOAP format is supported.
- No database or persistent note storage is implemented.
- This is an educational/demo application, not a certified clinical documentation system or medical device.
- Generated content may omit, rearrange, or misrepresent information. A qualified clinician must verify every section against the source notes.
- The application must not be used as a source of diagnoses or treatment decisions.
- Do not submit identifiable patient information unless appropriate authorization, consent, and a compliant environment are in place.
- Notes are sent to Groq's API. Review the provider's current privacy and data-handling terms before using sensitive information.
- Groq API usage is subject to account and model rate limits; changing providers does not guarantee unlimited requests.

## Future Improvements

- Add automated unit and integration tests.
- Evaluate outputs using a reviewed test set and report transparent results.
- Add support for additional clinical note formats, with appropriate validation.

---

**Author:** [Dua Javed](https://github.com/duaajaved321)
