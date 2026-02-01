Python 3.6.7 (v3.6.7:6ec5cf24b7, Oct 20 2018, 13:35:33) [MSC v.1900 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #fstring
>>> a="john"
>>> b="henry"
>>> print(f"hello {a}{b})
	  
SyntaxError: EOL while scanning string literal
>>> print(f"hello {a}{b}")
	  
hello johnhenry
>>> print(f"hello {a} {b}")
	  
hello john henry
>>> print(f"hello {a} hello {b}")
	  
hello john hello henry
>>> a=4
	  
>>> 
