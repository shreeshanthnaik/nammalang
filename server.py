import io
import sys
import os
from contextlib import redirect_stdout
from flask import Flask, request, jsonify, render_template

# Adjust Python path to include the current directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from nammalang.lexer import Lexer
from nammalang.parser import Parser
from nammalang.environment import Environment
from nammalang.interpreter import interpret

app = Flask(__name__)

def visualize_ast(node, level=0):
    """Recursively prints the AST structure safely and minimally."""
    if node is None:
        return
    
    indent = "  " * level
    node_type = node.__class__.__name__
    details = ""

    # Get primary details (Name, Value, Operator)
    if node_type == 'Literal':
        details = f"Value: {repr(node.value)}"
    elif hasattr(node, 'name'):
        details = f"Name: {node.name}"
        if hasattr(node, 'parameters') and node.parameters:
            params = [p.value for p in node.parameters]
            details += f", Params: {params}"
    elif hasattr(node, 'operator'):
        details = f"Operator: {node.operator}"

    print(f"{indent}- {node_type} ({details})")

    # Safely traverse child nodes
    children = []
    for attr in ['body', 'statements', 'expression', 'value', 'left', 'right', 'condition', 'then_branch', 'else_branch', 'arguments']:
        if hasattr(node, attr) and getattr(node, attr) is not None:
            children.append(getattr(node, attr))

    # Handle else_if_branches specially
    if hasattr(node, 'else_if_branches') and node.else_if_branches:
        for cond, branch in node.else_if_branches:
            children.append(cond)
            children.append(branch)

    for child in children:
        if isinstance(child, list):
            for item in child:
                visualize_ast(item, level + 1)
        else:
            visualize_ast(child, level + 1)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/google7dc0e1c824515883.html')
def google_verification():
    return "google-site-verification: google7dc0e1c824515883.html"

@app.route('/api/execute', methods=['POST'])
def execute():
    data = request.get_json()
    if not data or 'code' not in data:
        return jsonify({"success": False, "error": "Missing code field in request"}), 400

    code = data['code']
    
    ast_output = io.StringIO()
    program_output = io.StringIO()
    
    try:
        # 1. Lexing
        lexer = Lexer(code)
        tokens = lexer.get_tokens()

        # 2. Parsing
        parser = Parser(tokens)
        ast = parser.parse()
        
        # Capture AST visualization
        with redirect_stdout(ast_output):
            visualize_ast(ast)
        
        # 3. Interpretation (Execution)
        global_env = Environment()
        with redirect_stdout(program_output):
            interpret(ast, global_env)
            
        return jsonify({
            "success": True,
            "ast": ast_output.getvalue(),
            "output": program_output.getvalue()
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

if __name__ == '__main__':
    print("Starting Nammalang Web Playground Server on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)
