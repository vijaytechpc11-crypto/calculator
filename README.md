# Web-Based Calculator - Flask Application

A modern, responsive web-based calculator built with Python Flask, featuring basic arithmetic operations, scientific functions, and calculation history.

## Features

### Basic Operations
- Addition, Subtraction, Multiplication, Division
- Decimal number support
- Parentheses for complex calculations

### Scientific Functions
- Trigonometric functions (sin, cos, tan)
- Logarithm (log)
- Square root (√)
- Mathematical constants (π, e)

### User Interface
- Modern, responsive design with glass-morphism effect
- Keyboard support for all operations
- Real-time calculation history
- Mobile-friendly interface

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Create Virtual Environment (Recommended)
```bash
python -m venv calculator_env

# On Windows:
calculator_env\Scripts\activate

# On macOS/Linux:
source calculator_env/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Calculator
Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage Instructions

### Mouse/Touch Controls
- Click number buttons to input digits
- Click operation buttons (+, -, ×, ÷) for arithmetic
- Click scientific function buttons (sin, cos, tan, log, √, π)
- Click "=" to calculate result
- Click "AC" to clear display
- Click "⌫" to delete last character

### Keyboard Controls
- **Numbers (0-9)**: Input digits
- **+, -, *, /**: Arithmetic operations
- **Enter or =**: Calculate result
- **Backspace**: Delete last character
- **Escape**: Clear display
- **(, )**: Parentheses for grouping

### Scientific Functions
- **sin(x)**: Sine function (x in radians)
- **cos(x)**: Cosine function (x in radians)
- **tan(x)**: Tangent function (x in radians)
- **log(x)**: Base-10 logarithm
- **sqrt(x)**: Square root
- **π**: Pi constant (3.14159...)

## File Structure
```
calculator-app/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
└── templates/
    └── calculator.html   # HTML template with CSS & JavaScript
```

## Technical Details

### Backend (Python Flask)
- Safe expression evaluation with restricted builtins
- Calculation history storage (last 10 calculations)
- Error handling for invalid expressions and division by zero
- RESTful API endpoints for calculations

### Frontend (HTML/CSS/JavaScript)
- Responsive grid layout for calculator buttons
- CSS Grid and Flexbox for layout
- JavaScript for real-time user interactions
- AJAX requests for server communication
- Keyboard event handling

### Security Features
- Input sanitization and validation
- Restricted eval() with safe builtins only
- Character whitelist for expressions
- Error handling for malicious input

## API Endpoints

- **GET /**: Serve calculator interface
- **POST /calculate**: Process calculation request
- **POST /clear_history**: Clear calculation history

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Kill process using port 5000
   lsof -ti:5000 | xargs kill -9
   ```

2. **Module not found errors**
   ```bash
   # Ensure virtual environment is activated
   pip install -r requirements.txt
   ```

3. **Permission denied**
   ```bash
   # On Linux/macOS, ensure execute permissions
   chmod +x app.py
   ```

### Configuration

To change the port or host, modify the last line in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## Browser Compatibility
- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## License
This project is open source and available under the MIT License.

## Support
For issues or questions, please check the troubleshooting section above.
