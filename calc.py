def calculator():
   
    while True:
        try:
            
            expression = input("Enter expression: ").strip()
            
           
            if expression.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            # Evaluate the expression
            result = eval(expression)
            print(f"Result: {result}")
            print()
            
        except ZeroDivisionError:
            print("Error: Division by zero!")
            print()
        except SyntaxError:
            print("Error: Invalid expression. Please check your syntax.")
            print()
        except Exception as e:
            print(f"Error: {e}")
            print()


def test_expression():
    """Test the specific expression 2+3*4/5"""
    expression = "2+3*4/5"
    result = eval(expression)
    print(f"Testing: {expression}")
    print(f"Result: {result}")
    return result

if __name__ == "__main__":
    
    print("Testing your expression:")
    test_result = test_expression()
    print()
    
    
    calculator()
