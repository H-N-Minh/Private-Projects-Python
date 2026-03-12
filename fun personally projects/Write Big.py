# This function converts whatever you write into big letters.


def draw_big(text):
    '''Each letter has 5 rows, this function draws 1.st row of the whole sentence then move on to next.'''
    for line_index in range(5): # line_index keeps track current row being worked on.
        # Collects pattern of every letters in the same row
        pattern_whole_row = []
        for each_letter in text:
            pattern_whole_row.append(alphabet[each_letter.upper()][line_index])
            pattern_whole_row.append(10)             # add space between letters
        # Convert pattern code into actual printing value
        print_value = ""
        for pattern_code in pattern_whole_row:
            print_value += patterns[pattern_code]
        # Draw that row of the whole sentence
        print(print_value)
    print("") # adds a row of space between each line of sentences


patterns = {1:'  *  ',2:' * * ',3:'*   *',4:'*****',5:'**** ',6:'    *',7:'* *  ',8:'*  **',9:'*    ', 10:"  ",
            11: "     ", 12: "** **", 13: "* * *", 14: "**  *", 15: " *   ", 16:"   * "}

alphabet = {" ": [11,11,11,11,11], 'A': [1, 2, 4, 3, 3], 'B': [5, 3, 5, 3, 5], 'C': [4, 9, 9, 9, 4], 'D': [5, 3, 3, 3, 5],
            'E': [4, 9, 4, 9, 4], "F": [4,9,4,9,9], "G":[4,9,8,3,4], "H":[3,3,4,3,3], "I":[4,1,1,1,4], "J":[4,6,6,3,2],
            "X":[3,2,1,2,3], "K":[3,7,9,7,3], "L":[9,9,9,9,4], "M":[3,12,13,3,3], "N":[3,14,13,8,3], "O":[4,3,3,3,4],
            "P":[4,3,4,9,9], "Q":[4,3,4,6,6], "R":[4,3,4,7,3], "S":[4,9,4,6,4], "T":[4,1,1,1,1], "U":[3,3,3,3,4],
            "V":[3,3,3,2,1], "W":[3,13,13,13,2], "Y":[3,3,2,1,1], "Z":[4,16,1,15,4]}

# Write your sentence here (Each function is a row of sentence)
draw_big("Hello Guys")
draw_big("Welcome to my tutorial")
draw_big("Today i will teach you how to draw big letters like this with ease")
draw_big("HELLO there")