import sys
from turtledemo.penrose import start

if len (sys.argv) !=2+1:
    print("none")
else:
    start=int(sys.argv[1])
    end=int(sys.argv[2])
    if start < end :
        print(list(range(start,end+1)))
    else:
        print("none")