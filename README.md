# JARK Cafe - AI-Powered Cafe Assistant

An intelligent cafe management system that combines face recognition, voice interaction, and automated order processing to create a seamless customer experience.

## Features

- **Face Recognition**: Identifies returning customers and new visitors
- **Gender Detection**: Uses AI models to detect customer gender for personalized greetings
- **Voice Assistant**: Text-to-speech announcements and speech recognition for orders
- **Smart Order Processing**: Natural language processing for order taking with fuzzy matching
- **Menu Management**: JSON-based menu system with categories and pricing
- **Order Logging**: Automatic logging of all orders with timestamps and customer details

## Project Structure

```
JARK_CAFE_PROJECT/
├── jark_cafe.py              # Main application entry point
├── order_manager.py          # Order processing and voice interaction
├── menu.json                 # Cafe menu with items and prices
├── orders_log.json           # Order history log
├── requirements.txt          # Python dependencies
├── recognizer/               # Face recognition module
│   ├── face_recognizer.py    # Face detection and recognition logic
│   ├── camera.py             # Camera interface
│   ├── data/                 # Data storage
│   │   ├── known_faces.pkl   # Encoded face data
│   │   ├── visit_log.json    # Customer visit history
│   │   ├── gender_log.json   # Gender detection log
│   │   └── customer_images/  # Customer photo storage
│   └── gender_model/         # AI gender detection model
│       ├── deploy_gender.prototxt
│       └── gender_net.caffemodel
└── voice_assistant/          # Voice interaction module
    ├── greeter.py            # Greeting logic
    └── text_to_speech.py     # TTS configuration
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Camera (built-in or external)
- Microphone for voice interaction

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Mohitvaishnva/jark.git
cd jark
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Additional Setup for macOS

For audio functionality on macOS, you might need to install additional system dependencies:
```bash
brew install portaudio
```

## Usage

1. **Start the application**:
```bash
python jark_cafe.py
```

2. **First-time setup**:
   - The system will access your camera for face recognition
   - New customers will be prompted to provide their name
   - The system will capture and store face encodings for future recognition

3. **Order Process**:
   - The system recognizes the customer (or registers new ones)
   - Provides personalized greetings based on gender and visit history
   - Takes voice orders using natural language processing
   - Confirms orders and calculates totals
   - Logs all transactions

## Menu Categories

- **Burgers (Veg & Non-Veg)**: Classic and specialty burgers
- **Wraps**: Various wrap options including paneer and chicken
- **Quick Bites**: Fries, garlic bread, and snacks
- **Beverages**: Coffee, tea, shakes, and juices
- **Desserts**: Brownies, ice cream, and cheesecake

## Voice Commands

The system understands natural language orders like:
- "I want two chicken burgers and one cold coffee"
- "Can I have a paneer tikka wrap?"
- "One brownie and two chais please"

## Technology Stack

- **Computer Vision**: OpenCV, face_recognition
- **AI/ML**: Gender detection using Caffe models
- **Speech**: pyttsx3 (TTS), SpeechRecognition (STT)
- **NLP**: rapidfuzz for fuzzy string matching
- **Data**: JSON for configuration and logging
- **Audio**: PyAudio for microphone input

## Configuration

### Text-to-Speech Settings
Modify `voice_assistant/text_to_speech.py` to adjust:
- Speaking rate
- Voice selection
- Volume levels

### Menu Management
Edit `menu.json` to:
- Add new items
- Update prices
- Create new categories

## Troubleshooting

### Common Issues

1. **Camera not working**: Ensure camera permissions are granted
2. **Audio issues**: Check microphone permissions and PyAudio installation
3. **Face recognition errors**: Ensure proper lighting and camera positioning
4. **Missing gender model**: Download the Caffe gender detection models

### Dependencies Issues
If you encounter issues with face_recognition_models:
```bash
pip install git+https://github.com/ageitgey/face_recognition_models
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Future Enhancements

- [ ] Mobile app integration
- [ ] Payment gateway integration
- [ ] Advanced analytics dashboard
- [ ] Multi-language support
- [ ] Inventory management
- [ ] Loyalty program integration

## Contact

For questions or support, please open an issue on GitHub.
