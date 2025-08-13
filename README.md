# NLP Application

A desktop GUI application built with Python and Tkinter that provides Natural Language Processing (NLP) capabilities including sentiment analysis, with user authentication and database management.

## Features

- **User Authentication**: Secure login and registration system
- **Sentiment Analysis**: Analyze the sentiment of text using NLP Cloud API
- **Named Entity Recognition**: (Planned feature)
- **Emotion Prediction**: (Planned feature)
- **Modern GUI**: Clean and intuitive user interface built with Tkinter
- **Local Database**: JSON-based user data storage

## Screenshots

The application features a modern green-themed interface with:

- Login/Registration screens
- Home dashboard with NLP tools
- Sentiment analysis interface
- User-friendly navigation

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. **Clone or download the project**

   ```bash
   git clone <repository-url>
   cd nlp_app
   ```

2. **Install required dependencies**

   ```bash
   pip install nlpcloud
   ```

3. **API Key Setup**
   - Sign up for an NLP Cloud account at [nlpcloud.io](https://nlpcloud.io)
   - Get your API key
   - Update the API key in `my_api.py` file

## Usage

### Running the Application

```bash
python main.py
```

### Application Flow

1. **Start**: Launch the application
2. **Authentication**:
   - Register with name, email, and password
   - Or login with existing credentials
3. **Home Dashboard**: Access NLP tools
4. **Sentiment Analysis**:
   - Enter text to analyze
   - Get sentiment results
5. **Navigation**: Use "Go Back" and "Logout" buttons

## Project Structure

```
nlp_app/
├── main.py              # Main application file with GUI
├── my_api.py            # API integration for NLP Cloud
├── my_db.py             # Database operations
├── db.json              # User database (JSON format)
├── resources/
│   └── favicon.ico      # Application icon
├── image.png            # Application image
└── OOP_nlpcloud.ipynb   # Jupyter notebook for development
```

## Technical Details

### Architecture

- **Frontend**: Tkinter GUI framework
- **Backend**: Python classes for modular design
- **Database**: JSON file-based storage
- **API**: NLP Cloud for sentiment analysis
- **Authentication**: Email/password-based system

### Key Classes

- `NLPApp`: Main application class handling GUI and user interactions
- `API`: Handles external API calls to NLP Cloud
- `Database`: Manages user data storage and retrieval

### Dependencies

- `tkinter`: GUI framework (built-in with Python)
- `nlpcloud`: External NLP API client
- `json`: Data serialization (built-in)




