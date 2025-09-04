import os
import subprocess
import logging
import shlex
from urllib.parse import unquote
from flask import Flask, render_template, request, flash, redirect, url_for
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

def validate_input(value):
    """Basic input validation and sanitization"""
    if not value:
        return None
    
    # Remove potentially dangerous characters
    dangerous_chars = [';', '&', '|', '`', '$', '(', ')', '<', '>', '"', "'"]
    for char in dangerous_chars:
        if char in value:
            return None
    
    # Limit length
    if len(value) > 100:
        return None
        
    return value.strip()

def execute_script(script_name, args):
    """Execute a Python script with given arguments safely"""
    try:
        # Validate script name
        if not script_name or not script_name.endswith('.py'):
            return None, "Invalid script name"
        
        # Check if script exists
        if not os.path.isfile(script_name):
            return None, f"Script '{script_name}' not found"
        
        # Build command
        cmd = ['python3', script_name]
        
        # Add validated arguments
        for arg in args:
            validated_arg = validate_input(arg)
            if validated_arg is not None:
                cmd.append(validated_arg)
        
        # Execute with timeout and capture output
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30,  # 30 second timeout
            cwd=os.getcwd()
        )
        
        if result.returncode == 0:
            return result.stdout, None
        else:
            return None, result.stderr or "Script execution failed"
            
    except subprocess.TimeoutExpired:
        return None, "Script execution timed out (30 seconds)"
    except Exception as e:
        logging.error(f"Script execution error: {str(e)}")
        return None, f"Execution error: {str(e)}"

@app.route('/')
def index():
    """Main route that handles script execution"""
    # Get parameters from URL
    script_name = request.args.get('script', '')
    raw_args = request.args.getlist('arg')
    
    output = None
    error = None
    executed = False
    
    # If script parameter is provided, execute it
    if script_name:
        executed = True
        app.logger.debug(f"Executing script: {script_name} with args: {raw_args}")
        
        # Decode URL-encoded arguments
        decoded_args = []
        for arg in raw_args:
            try:
                decoded_args.append(unquote(arg))
            except Exception:
                decoded_args.append(arg)
        
        output, error = execute_script(script_name, decoded_args)
        
        if error:
            flash(f"Error: {error}", 'danger')
        else:
            flash("Script executed successfully!", 'success')
    
    return render_template('index.html', 
                         output=output, 
                         error=error, 
                         script_name=script_name,
                         args=raw_args,
                         executed=executed)

@app.route('/health')
def health():
    """Health check endpoint"""
    return {'status': 'ok'}

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
