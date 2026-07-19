#if condition by using logical operator
'''a=2
b=4
if a<b and b>a:
    print("true")
a=2
b=4
if a<b and b<a:
    print("true")
a=5
b=4
if a<=b and b>=a:
    print("true")
a=5
b=4
if a!=b and b==a:
    print("true")
a=1
b=2
if a<=b or a>=b:
    print("true")
a=1
b=2
if a!=b or a==b:
    print("true")
a=5
b=7
if not a<b and b>a:
    print("true")

a=5
b=7
if not a>=b and b<=a:
    print("true")

a=5
b=7
if not a>=b or b<=a:
    print("true")
a=5
b=7
if not a!=b or b<=a:
    print("true")
a=5
b=7
if a>b:
    print("false")
else:
    print("true")
