import sys
def wages(daily,day,bonus=0):
    return daily*day+bonus
    
    
if __name__ == '__main__':
    name = sys.argv[1]
    daily = float(sys.argv[2])
    day = int(sys.argv[3])
    print("Name:",name)
    print("Total wages:",wages(daily,day))
