# Fashion Designing Chatbot 

## Project Overview

The Fashion Designing Chatbot is an AI-powered chatbot developed using Python, Streamlit, and Google's Gemini API. The chatbot acts as a fashion guide, stylist, and customer care assistant that provides fashion recommendations based on a predefined knowledge base.

The chatbot answers questions related to:

* Fashion styles
* Clothing recommendations
* Occasion-based outfits
* Fabrics and materials
* Fashion trends
* Color combinations
* Body type suggestions
* Accessories
* Seasonal fashion

The chatbot only uses the provided knowledge base and does not generate unrelated information.

---

## Features

* Interactive chatbot interface using Streamlit
* Uses Gemini API for natural language responses
* Reads fashion knowledge from a text file
* Provides fashion guidance and recommendations
* Maintains conversation history
* Restricts responses to the knowledge base only
* Simple and customizable UI
* Supports customer-care style interaction

---

## Technologies Used

Frontend:

* Streamlit

Backend:

* Python

AI Model:

* Gemini 2.5 Flash API

Libraries:

* google-genai
* streamlit

---

## Project Structure

```text
Fashion-designing-chatbot/
│
├── fashion_design_chatbot.py
├── Fashion_designing.txt
├── README.md
└── requirements.txt
```

---

## File Description

### fashion_design_chatbot.py

Contains:

* Streamlit application
* Gemini API integration
* Chat interface
* Conversation handling
* Knowledge base processing

### Fashion_designing.txt

Contains the complete fashion knowledge base used by the chatbot including:

* Fashion basics
* Clothing categories
* Fabrics
* Occasion-based dress suggestions
* Accessories
* Fashion trends
* Body types
* Color combinations
* Seasonal recommendations

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Santhosh-6/Fashion-designing-chatbot.git
```

Move to project folder:

```bash
cd Fashion-designing-chatbot
```

Install required packages:

```bash
pip install streamlit google-genai
```

---

## API Setup

Open:

```python
fashion_design_chatbot.py
```

Replace:

```python
client = genai.Client(api_key="your-api-key")
```

With:

```python
client = genai.Client(api_key="YOUR_GEMINI_API_KEY")
```

---

## Running the Project

Run:

```bash
streamlit run fashion_design_chatbot.py
```

Streamlit automatically opens the application in your browser.

Default URL:

```text
http://localhost:8501
```

---

## Sample Questions

User:

```text
What type of pant should I wear with a black shirt?
```

Bot:

```text
Black shirts pair well with jeans, chinos, or formal trousers depending on the occasion.
```

User:

```text
Suggest dress for birthday party
```

Bot:

```text
For a birthday party, women can wear a one-piece dress or jumpsuit, and men can wear a casual shirt with jeans or chinos.
```

User:

```text
Suggest wedding outfits
```

Bot:

```text
Women can wear sarees, lehengas, or gowns. Men can wear sherwani, suits, or kurtas.
```

---

## Future Improvements

* Voice input support
* Image-based dress recommendations
* Fashion image generation
* User login system
* Database integration using MongoDB
* Personalized recommendations
* Trend prediction

---

## Author

Santhosh S

B.Tech Artificial Intelligence and Data Science

---

## License

This project is developed for educational and learning purposes.


