def simple_calculator():
    a=int(input("enter the first number:"))
    b=int(input("enter the second number:"))
    op=(input("enter the operator ('+,-,*,/):"))
    if op=="+":
       result=a + b
       print("addition of a,b is:",result)
    elif op=="-":
      result=a - b
      print("subtraction of a,b is:",result)
    elif op=="*":
      result=a * b
      print("multiply of a,b is:",result)
    elif op=="/":
      result=a/b
      print("devision of a,b is:",result)
    else :
     print("invalid input")
simple_calculator()
