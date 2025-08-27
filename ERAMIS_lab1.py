
class Lab:

    def num1(string):
        #states
        a, b, c = "a", "b", "c"  
        state = a                   #start

        for char in string:
            if state == a: 
                if char == '0': 
                    state = a 
                elif char == '1':
                    state = b

            elif state == b:
                if char == '0':
                    state = c
                elif char == '1':
                    state = a

            elif state == c:
                if char == '0':
                    state = b
                elif char == '1':
                    state = c

        return state == c    #accpting state

    print("Number 1:")
    testStrings = ["0101", "10001", "1011", "0100", "1001", "100"]       #test
    for s in testStrings:
        if num1(s):
            print(f"{s} → ACCEPTED")
        else:
            print(f"{s} → REJECTED")


    def num2(string):
        #states
        q0, q1, q3, q2 = "q0", "q1", "q3", "q2"  
        state = q0                   #start

        for char in string:
            if state == q0: 
                if char == 'a': 
                    state = q1 
                elif char == 'b':
                    state = q2

            elif state == q1:
                if char == 'a':
                    state = q0
                elif char == 'b':
                    state = q3

            elif state == q3:
                if char == 'a':
                    state = q2
                elif char == 'b':
                    state = q1

            elif state == q2:
                if char == 'a':
                    state = q3
                elif char == 'b':
                    state = q0
            
        return state == q3    #accpting state

    print()
    print("Number 2:")
    testStrings = ["abaa", "babb", "ababab", "bab", "abab", "abababa"]       #test
    for s in testStrings:
        if num2(s):
            print(f"{s} → ACCEPTED")
        else:
            print(f"{s} → REJECTED")
