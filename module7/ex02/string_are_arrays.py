import sys
if len(sys.argv) != 2:
    print("none")
else:
    result=""
    for chart in sys.argv[1]:
        if chart=="z" :
            result+="z"
    if result=="":
            print("none")
    else:
            print(result)