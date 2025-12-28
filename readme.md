
# TXA Programming Language Documentation

Welcome to the TXA Programming Language! This is a statically-typed, imperative programming language with support for functions, control flow, and basic arithmetic operations.

---

## Table of Contents
1. [Getting Started](#getting-started)
2. [Data Types](#data-types)
3. [Variables](#variables)
4. [Operators](#operators)
5. [Control Flow](#control-flow)
6. [Functions](#functions)
7. [Built-in Functions](#built-in-functions)
8. [Comments](#comments)
9. [Complete Examples](#complete-examples)

---

## Getting Started

### Basic Program Structure
```
// Your first TXA program
int x = 10;
print(x);
```

### Running a Program
```python
from lexer import Lexer
from parser import AST
from vm import run_program

code = """
int x = 5;
print(x);
"""

lexer = Lexer(code)
parser = AST(lexer)
program = parser.parse()
run_program(program)
```

---

## Data Types

TXA supports four primitive data types:

### `int` - Integer
Whole numbers (positive or negative)
```
int age = 25;
int temperature = -5;
int zero = 0;
```

### `float` - Floating Point
Decimal numbers
```
float pi = 3.14159;
float temperature = 98.6;
float negative = -12.5;
```

### `str` - String
Text enclosed in double quotes
```
str name = "Alice";
str greeting = "Hello, World!";
str empty = "";
```

### `bool` - Boolean
True or false values
```
bool isActive = true;
bool isComplete = false;
```

---

## Variables

### Declaration
Variables must be declared with a type and initial value:
```
int x = 5;
float y = 3.14;
str name = "Bob";
bool flag = true;
```

### Assignment
After declaration, you can reassign variables:
```
int x = 5;
x = 10;        // reassignment
x = x + 5;     // now x is 15
```

### Variable Names
- Must start with a letter (a-z, A-Z)
- Can contain letters, digits, and underscores
- Case-sensitive

**Valid names:**
```
int myVar = 1;
int my_var = 2;
int myVar123 = 3;
```

**Invalid names:**
```
int 123var = 1;    // Cannot start with digit
int my-var = 2;    // Cannot contain hyphens
```

---

## Operators

### Arithmetic Operators
```
int a = 10;
int b = 3;

int sum = a + b;           // 13 (addition)
int diff = a - b;          // 7  (subtraction)
int product = a * b;       // 30 (multiplication)
float quotient = a / b;    // 3.333... (division)
```

### Comparison Operators
Use keywords instead of symbols:
```
int x = 5;
int y = 10;

bool result1 = x eq y;     // == (equals)
bool result2 = x neq y;    // != (not equals)
bool result3 = x lt y;     // <  (less than)
bool result4 = x gt y;     // >  (greater than)
bool result5 = x lteq y;   // <= (less than or equal)
bool result6 = x gteq y;   // >= (greater than or equal)
```

### Logical Operators
```
bool a = true;
bool b = false;

bool result1 = a and b;    // logical AND
bool result2 = a or b;     // logical OR
bool result3 = not a;      // logical NOT
bool result4 = a xor b;    // logical XOR
bool result5 = a xnor b;   // logical XNOR
```

### Unary Operators
```
int x = 5;
int negX = -x;       // -5 (negation)

bool flag = true;
bool notFlag = not flag;  // false
```

### Operator Precedence
From highest to lowest:
1. Unary operators (`-`, `not`)
2. Multiplication and Division (`*`, `/`)
3. Addition and Subtraction (`+`, `-`)
4. Comparison operators (`eq`, `neq`, `lt`, `gt`, `lteq`, `gteq`)
5. Logical operators (`and`, `or`, `xor`, `xnor`)

Use parentheses to override precedence:
```
int result1 = 2 + 3 * 4;      // 14
int result2 = (2 + 3) * 4;    // 20
```

---

## Control Flow

### If Statement
```
if(condition){
    // code if condition is true
}
```

Example:
```
int x = 10;
if(x gt 5){
    print("x is greater than 5");
}
```

### If-Elif-Else Statement
```
if(condition1){
    // code if condition1 is true
}elif(condition2){
    // code if condition2 is true
}else{
    // code if all conditions are false
}
```

Example:
```
int score = 85;

if(score gteq 90){
    print("Grade: A");
}elif(score gteq 80){
    print("Grade: B");
}elif(score gteq 70){
    print("Grade: C");
}else{
    print("Grade: F");
}
```

### While Loop
```
while(condition){
    // code to repeat
}
```

Example:
```
int i = 0;
while(i lt 5){
    print(i);
    i = i + 1;
}
// Prints: 0, 1, 2, 3, 4
```

**Warning:** Be careful with infinite loops!
```
// This will run forever (press Ctrl+C to stop)
while(true){
    print("Forever!");
}
```

---

## Functions

### Function Definition
Functions must declare:
- Parameter types
- Return type
- At least one return statement

```
func functionName(type param1, type param2) returnType {
    // function body
    ret value;
}
```

### Basic Function Example
```
func add(int a, int b) int {
    ret a + b;
}

int result = add(5, 3);  // 8
print(result);
```

### Function with Multiple Parameters
```
func calculate(int x, int y, int z) int {
    int sum = x + y + z;
    int result = sum * 2;
    ret result;
}

int answer = calculate(1, 2, 3);  // 12
```

### Function with Boolean Return
```
func isEven(int n) bool {
    int half = n / 2;
    int doubled = half * 2;
    
    if(doubled eq n){
        ret true;
    }else{
        ret false;
    }
}

bool result = isEven(4);  // true
```

### Function with Conditional Logic
```
func max(int a, int b) int {
    if(a gt b){
        ret a;
    }else{
        ret b;
    }
}

int biggest = max(10, 20);  // 20
```

### Nested Function Calls
```
func add(int a, int b) int {
    ret a + b;
}

func multiply(int a, int b) int {
    ret a * b;
}

// Call functions within expressions
int result = add(multiply(2, 3), 4);  // (2*3) + 4 = 10
```

---

## Built-in Functions

### `print()`
Outputs a value to the console. Each call prints on a new line.

```
print("Hello, World!");
print(42);
print(3.14);
print(true);

int x = 10;
print(x);
```

Output:
```
Hello, World!
42
3.14
true
10
```

---

## Comments

Use `//` for single-line comments:
```
// This is a comment
int x = 5;  // This is also a comment

// Comments can span multiple lines
// by using multiple // symbols
// like this
```

**Note:** Multi-line comments (`/* */`) are not currently supported.

---

## Complete Examples

### Example 1: Factorial Calculator
```
func factorial(int n) int {
    if(n lteq 1){
        ret 1;
    }
    
    int result = 1;
    int i = 2;
    
    while(i lteq n){
        result = result * i;
        i = i + 1;
    }
    
    ret result;
}

print("Factorial of 5:");
print(factorial(5));  // 120
```

### Example 2: Prime Number Checker
```
func isPrime(int n) bool {
    if(n lt 2){
        ret false;
    }
    
    int i = 2;
    while(i * i lteq n){
        int remainder = n - (n / i) * i;
        if(remainder eq 0){
            ret false;
        }
        i = i + 1;
    }
    
    ret true;
}

int num = 17;
bool prime = isPrime(num);

if(prime){
    print("Prime number!");
}else{
    print("Not prime");
}
```

### Example 3: Fibonacci Sequence
```
func fibonacci(int n) int {
    if(n eq 0){
        ret 0;
    }
    if(n eq 1){
        ret 1;
    }
    
    int prev = 0;
    int curr = 1;
    int counter = 2;
    
    while(counter lteq n){
        int next = prev + curr;
        prev = curr;
        curr = next;
        counter = counter + 1;
    }
    
    ret curr;
}

int i = 0;
while(i lt 10){
    print(fibonacci(i));
    i = i + 1;
}
// Prints: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34
```

### Example 4: Temperature Converter
```
func celsiusToFahrenheit(float c) float {
    float f = c * 9 / 5 + 32;
    ret f;
}

func fahrenheitToCelsius(float f) float {
    float c = (f - 32) * 5 / 9;
    ret c;
}

float temp1 = 100;
float converted1 = celsiusToFahrenheit(temp1);
print("100°C in Fahrenheit:");
print(converted1);  // 212.0

float temp2 = 32;
float converted2 = fahrenheitToCelsius(temp2);
print("32°F in Celsius:");
print(converted2);  // 0.0
```

### Example 5: Logic Gate Simulator
```
func andGate(bool a, bool b) bool {
    ret a and b;
}

func orGate(bool a, bool b) bool {
    ret a or b;
}

func xorGate(bool a, bool b) bool {
    ret a xor b;
}

func notGate(bool a) bool {
    ret not a;
}

bool input1 = true;
bool input2 = false;

print("AND gate:");
print(andGate(input1, input2));  // false

print("OR gate:");
print(orGate(input1, input2));   // true

print("XOR gate:");
print(xorGate(input1, input2));  // true

print("NOT gate:");
print(notGate(input1));          // false
```

---

## Common Patterns

### Counting Loop
```
int count = 0;
while(count lt 10){
    print(count);
    count = count + 1;
}
```

### Accumulator Pattern
```
int sum = 0;
int i = 1;
while(i lteq 100){
    sum = sum + i;
    i = i + 1;
}
print(sum);  // 5050
```

### Finding Maximum
```
func max(int a, int b) int {
    if(a gt b){
        ret a;
    }
    ret b;
}

int largest = max(10, 20);
```

### Conditional Counter
```
int count = 0;
int i = 1;
while(i lteq 100){
    int half = i / 2;
    int doubled = half * 2;
    
    if(doubled eq i){  // if even
        count = count + 1;
    }
    i = i + 1;
}
print(count);  // 50 even numbers
```

---

## Limitations & Notes

### Current Limitations
- No arrays or lists
- No string concatenation
- No for loops (use while instead)
- No modulo operator (calculate manually)
- No recursion support
- No multi-line comments
- Functions cannot be nested

### Type Coercion
Limited automatic type conversion:
```
int x = 5;
float y = x;  // int can be assigned to float

float z = 3.14;
int w = z;    // float will be truncated to int
```

### Best Practices
1. Always initialize variables when declaring
2. Use descriptive variable names
3. Add comments to explain complex logic
4. Test edge cases in functions (e.g., negative numbers)
5. Avoid infinite loops
6. Keep functions focused on a single task

---

## Error Messages

### Common Errors

**Syntax Error: Unterminated string**
```
str name = "Alice;  // Missing closing quote
```

**Runtime Error: Variable not defined**
```
print(x);  // x was never declared
```

**Runtime Error: Division by zero**
```
int x = 10 / 0;  // Cannot divide by zero
```

**Parser Error: Expected semicolon**
```
int x = 5  // Missing semicolon
```

**Runtime Error: Type mismatch**
```
int x = "hello";  // Cannot assign string to int
```

---

## Language Grammar (EBNF)

```ebnf
program         = { statement } ;

statement       = varDecl | assignment | print | ifStmt | whileStmt | funcDef | return ;

varDecl         = type IDENTIFIER "=" expression ";" ;
assignment      = IDENTIFIER "=" expression ";" ;
print           = "print" "(" expression ")" ";" ;
ifStmt          = "if" "(" expression ")" block { elifStmt } [ elseStmt ] ;
elifStmt        = "elif" "(" expression ")" block ;
elseStmt        = "else" block ;
whileStmt       = "while" "(" expression ")" block ;
funcDef         = "func" IDENTIFIER "(" [ params ] ")" type block ;
return          = "ret" expression ";" ;

block           = "{" { statement } "}" ;
params          = type IDENTIFIER { "," type IDENTIFIER } ;

expression      = logical ;
logical         = comparison { ( "and" | "or" | "xor" | "xnor" ) comparison } ;
comparison      = term { ( "eq" | "neq" | "lt" | "gt" | "lteq" | "gteq" ) term } ;
term            = factor { ( "+" | "-" ) factor } ;
factor          = unary { ( "*" | "/" ) unary } ;
unary           = [ "-" | "not" ] primary ;
primary         = NUMBER | FLOAT | STRING | BOOLEAN | IDENTIFIER | functionCall | "(" expression ")" ;

functionCall    = IDENTIFIER "(" [ expression { "," expression } ] ")" ;

type            = "int" | "float" | "str" | "bool" ;
```

---

## Quick Reference Card

### Keywords
```
int, float, str, bool, true, false
if, elif, else, while
func, ret
print
eq, neq, lt, gt, lteq, gteq
and, or, not, xor, xnor
```

### Operators
```
Arithmetic: +  -  *  /
Comparison: eq neq lt gt lteq gteq
Logical:    and or not xor xnor
Unary:      -  not
```

### Syntax
```
Variable:   type name = value;
Assignment: name = value;
Function:   func name(type param) type { ret value; }
If:         if(cond){ } elif(cond){ } else{ }
While:      while(cond){ }
Print:      print(expr);
Call:       functionName(args);
```

---

## Version History

**v1.0** - Initial Release
- Basic data types (int, float, str, bool)
- Arithmetic and logical operators
- Control flow (if/elif/else, while)
- Function definitions and calls
- Print statement
- Single-line comments

---

## License & Credits

TXA Programming Language
Created as a learning project

For support or questions, refer to the source code documentation.

---

**Happy coding in TXA! 🚀**