import sys
if len(sys.argv)<2:
    print("none")
else:
    for param in sys.argv[1:]:
        if len (param) >=3 and param.rfind("ism")==len(param)- 3:
            continue
            print(f"{param}ism")