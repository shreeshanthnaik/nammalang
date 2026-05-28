# run.py (Final Working Code)

import sys
import os

# Adjust Python path to include the current directory where the 'nammalang' package is located
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from nammalang.lexer import Lexer
    from nammalang.parser import Parser
    from nammalang.environment import Environment
    from nammalang.interpreter import interpret
    from nammalang.ast import ASTNode
except ImportError as e:
    print(f"Error importing Nammalang components: {e}")
    sys.exit(1)


def visualize_ast(node, level=0):
    """Recursively prints the AST structure safely and minimally."""
    if node is None:
        return
    
    indent = "  " * level
    node_type = node.__class__.__name__
    details = ""

    # Get primary details (Name, Value, Operator)
    if node.__class__.__name__ == 'Literal':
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


def run_parser_and_visualize(test_code):
    """Parses code, visualizes the AST, and executes the Interpreter."""
    
    # 1. Lexing
    lexer = Lexer(test_code)
    tokens = lexer.get_tokens()

    # 2. Parsing
    parser = Parser(tokens)
    ast = parser.parse()
    
    print(f"--- Nammalang AST Output ---")
    visualize_ast(ast)
    
    # 3. Interpretation (Execution)
    global_env = Environment()
    print("\n--- Nammalang Program Output ---")
    interpret(ast, global_env)


if __name__ == '__main__':
    # Test code: Simple, stable test to confirm execution
    full_test_code = """
namaskara

idu score = 95
idu name = "Arjun"
helu name

madu calculate_grade(marks){
    idu test_result = 10 * marks // Simple arithmetic inside function
    koddu test_result
}

idu grade = calculate_grade(score)
helu "Grade: " + grade

vandanegalu
"""
    try:
        # 🛑 FINAL EXECUTION CALL:
        run_parser_and_visualize(full_test_code)
    except Exception as e:
        print(f"\nRUNTIME ERROR: {e}")