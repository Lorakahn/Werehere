def add():
    try:
        result = 0
        user_input = list(map(int, input("Please enter numbers seperated by space: ").split()))
        for x in range(len(user_input)):
            result += user_input[x]
        return result
    except Exception as e:
        print(f"Error: {type(e).__name__}")

def avg():
    try:
        user_input = list(map(int, input("Please enter numbers seperated by space: ").split()))
        return sum(user_input)/len(user_input)
    except Exception as e:
        print(f"Error: {type(e).__name__}")
    return None

def mult():
    try:
        result = 1
        user_input = list(map(int, input("Please enter numbers seperated by space: ").split()))
        for x in range(len(user_input)):
            result *= user_input[x]
        return result
    except Exception as e:
        print(f"Error: {type(e).__name__}")
