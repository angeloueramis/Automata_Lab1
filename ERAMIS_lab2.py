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

class Out:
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

    def test(self, test_strings):
        print("Testing Mealy Machine:\n")
        for s in test_strings:
            output = self.mealy.process_string(s)
            if output is not None:
                print(f"Input: {s} → Output: {output}")
            else:
                print(f"Input: {s} → Invalid sequence")

lab = Out()
lab.test(["10", "11", "101", "110", "110011", "011001"])