"""Module for parsing configuration files using lark."""
from lark import Lark, Transformer

GRAMMAR = r"""
start: declaration*
declaration: "var" NAME ":" value ";"
?value: number | string | array | evaluation
number: NUMBER
string: STRING
array: "[" (value ";")* "]"
evaluation: "|" NAME "|"

NUMBER: /0[xX][0-9a-fA-F]+/
STRING: /q\([^)]*\)/
NAME: /[_A-Z][a-zA-Z0-9]*/
COMMENT: /#[^\n]*/

%ignore COMMENT
%ignore /[ \t\n\r]+/
"""

class ConfigTransformer(Transformer):
    """Transformer to convert parsed tree to dictionary."""

    def __init__(self):
        """Initialize transformer with empty constants mapping."""
        super().__init__()
        self.constants = {}

    def start(self, items):
        """Return the final dictionary of constants."""
        return self.constants

    def declaration(self, items):
        """Process a variable declaration."""
        name = str(items[0])
        val = items[1]
        self.constants[name] = val
        return None

    def number(self, items):
        """Convert hex string to integer."""
        val_str = str(items[0])
        base = 16
        return int(val_str, base)

    def string(self, items):
        """Extract string content."""
        val = str(items[0])
        start_idx = 2
        end_idx = -1
        return val[start_idx:end_idx]

    def array(self, items):
        """Convert array elements to list."""
        return list(items)

    def evaluation(self, items):
        """Evaluate a constant."""
        name = str(items[0])
        if name not in self.constants:
            raise ValueError("Unknown constant: " + name)
        return self.constants[name]

def parse_config(text):
    """Parse configuration text and return dictionary."""
    parser = Lark(GRAMMAR, start='start', parser='lalr')
    tree = parser.parse(text)
    transformer = ConfigTransformer()
    return transformer.transform(tree)
