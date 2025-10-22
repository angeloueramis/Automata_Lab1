class MealyMachine:
    def __init__(self, states, start_state, transition_table):
        self.states = states
        self.start_state = start_state
        self.transition_table = transition_table

    def process_string(self, input_string):
        state = self.start_state
        output = ""

        for char in input_string:
            transition = self.transition_table.get((state, char))
            if transition is None:
                print(f"Invalid transition from state {state} on input '{char}'")
                return None

            next_state, out = transition
            output += out
            state = next_state

        return output

class OutMealy:
    def __init__(self):
        self.mealy = MealyMachine(
            states={"A", "B", "C"},
            start_state= "A",
            transition_table={
                ("A", "0"): ("B", "b"),
                ("A", "1"): ("C", "b"),
                ("B", "0"): ("B", "b"),
                ("B", "1"): ("C", "a"),
                ("C", "0"): ("B", "b"),
                ("C", "1"): ("C", "b"),
            }
        )

    def test_mealy(self, test_strings):
        print("Mealy Machine:\n")
        for s in test_strings:
            output = self.mealy.process_string(s)
            if output is not None:
                print(f"Input: {s} → Output: {output}")
            else:
                print(f"Input: {s} → Invalid sequence")


class MooreMachine:
    def __init__(self, states, start_state, output_map, transition_table):
        self.states = states
        self.start_state = start_state
        self.output_map = output_map  
        self.transition_table = transition_table  

    def process_string(self, input_string):
        state = self.start_state
        output = self.output_map[state]  

        for char in input_string:
            next_state = self.transition_table.get((state, char))
            if next_state is None:
                print(f"Invalid transition from state {state} on input '{char}'")
                return None

            state = next_state
            output += self.output_map[state]

        return output

class OutMoore:
    def __init__(self):
        self.moore = MooreMachine(
            states={"A_b", "B_b", "B_a", "C_b"},
            start_state="A_b",
            output_map={
                "A_b": "b",
                "B_b": "b",
                "B_a": "a",
                "C_b": "b"
            },
            transition_table={
                ("A_b", "0"): "B_b",  
                ("A_b", "1"): "C_b",  

                ("B_b", "0"): "B_b",  
                ("B_b", "1"): "C_b", 
                ("B_a", "0"): "B_b", 
                ("B_a", "1"): "C_b",  

                ("C_b", "0"): "B_b",
                ("C_b", "1"): "C_b",
                
                ("B_b", "1"): "B_a",
                ("B_a", "1"): "C_b",  
                ("B_a", "0"): "C_b",  
            }
        )

    def test(self, test_strings):
        print("Moore Machine:\n")
        for s in test_strings:
            output = self.moore.process_string(s)
            if output is not None:
                print(f"Input: {s} → Output: {output}")
            else:
                print(f"Input: {s} → Invalid sequence")
        
        print("\n")

lab_moore = OutMoore()
lab_moore.test(["10", "11", "101", "110", "110011", "011001"])

lab = OutMealy()
lab.test_mealy(["10", "11", "101", "110", "110011", "011001"])
