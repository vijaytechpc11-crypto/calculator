from flask import Flask, render_template, request, jsonify
import math
import re

app = Flask(__name__)

class Calculator:
    def __init__(self):
        self.history = []

    def evaluate_expression(self, expression):
        """Safely evaluate mathematical expressions"""
        try:
            # Clean the expression - remove spaces and validate characters
            expression = expression.replace(' ', '')

            # Allow only safe characters
            allowed_chars = '0123456789+-*/().sincostanlogqrt'
            if not all(c in allowed_chars for c in expression.lower()):
                return "Error: Invalid characters"

            # Replace common function names with math module equivalents
            expression = expression.replace('sin', 'math.sin')
            expression = expression.replace('cos', 'math.cos')  
            expression = expression.replace('tan', 'math.tan')
            expression = expression.replace('log', 'math.log10')
            expression = expression.replace('sqrt', 'math.sqrt')

            # Handle special cases
            expression = expression.replace('π', str(math.pi))
            expression = expression.replace('e', str(math.e))

            # Evaluate the expression
            result = eval(expression, {"__builtins__": {}, "math": math})

            # Store in history
            self.history.append(f"{request.form.get('display', '')} = {result}")
            if len(self.history) > 10:  # Keep only last 10 calculations
                self.history.pop(0)

            return result

        except ZeroDivisionError:
            return "Error: Division by zero"
        except Exception as e:
            return f"Error: Invalid expression"

    def clear_history(self):
        self.history = []

# Create calculator instance
calc = Calculator()

@app.route('/')
def index():
    return render_template('calculator.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    expression = request.form.get('expression', '')
    result = calc.evaluate_expression(expression)
    return jsonify({'result': result, 'history': calc.history})

@app.route('/clear_history', methods=['POST'])
def clear_history():
    calc.clear_history()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
