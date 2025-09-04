# Overview

Python Script Runner is a Flask-based web application that provides a secure interface for executing Python scripts with command-line arguments. The application features a web UI for script execution and includes robust input validation and security measures to prevent command injection attacks. It's designed as a utility tool for safely running Python scripts in a controlled environment with user-friendly output display.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Web Framework
- **Flask**: Chosen as the primary web framework for its simplicity and lightweight nature
- **Template Engine**: Uses Jinja2 (Flask's default) for HTML templating with Bootstrap dark theme integration
- **Proxy Support**: Implements ProxyFix middleware for proper handling of proxy headers in deployment environments

## Security Architecture
- **Input Validation**: Multi-layered validation system that sanitizes user inputs by removing dangerous characters and limiting input length
- **Command Injection Prevention**: Uses proper argument escaping and validation to prevent shell injection attacks
- **Script Execution Safety**: Validates script names and existence before execution, uses subprocess for controlled script execution

## Frontend Design
- **Bootstrap Framework**: Uses Bootstrap with a dark theme for consistent UI components
- **Feather Icons**: Integrates Feather icon set for modern iconography
- **Responsive Design**: Mobile-first responsive layout using Bootstrap's grid system
- **Real-time Feedback**: Includes loading states and flash message system for user feedback

## Application Structure
- **Modular Design**: Separates main application logic (`app.py`) from entry point (`main.py`)
- **Template Organization**: HTML templates stored in dedicated `templates/` directory
- **Sample Implementation**: Includes `sample_script.py` as a demonstration of the script execution capabilities

## Error Handling
- **Validation Errors**: Comprehensive input validation with user-friendly error messages
- **Execution Errors**: Safe handling of script execution failures with proper error reporting
- **Logging**: Configured logging system for debugging and monitoring

# External Dependencies

## Python Packages
- **Flask**: Web framework for handling HTTP requests and responses
- **Werkzeug**: WSGI utilities including ProxyFix middleware for deployment

## Frontend Libraries
- **Bootstrap**: CSS framework loaded from CDN (bootstrap-agent-dark-theme.min.css)
- **Feather Icons**: Icon library loaded from CDN for UI iconography

## System Dependencies
- **Python 3**: Required runtime for script execution
- **Subprocess Module**: Built-in Python module for safe command execution

## Environment Variables
- **SESSION_SECRET**: Optional environment variable for Flask session security (falls back to development key)

The application is designed to be deployment-ready with minimal external dependencies, focusing on security and ease of use for Python script execution tasks.