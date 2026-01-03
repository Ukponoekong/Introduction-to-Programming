# Added more choices, added a level and included a trick question that if a player answers correctly they will unlock $100. 
# Show the program to my sister and my friend, they enjoyed player it which they suggested the reward and fall back responses. I explained to them how the if statement and elif execute conditions differently and why else is use to handle exceptional cases.

"""
Week03 Activity: Adventure Game

Author: Ukpono Ekong

This is a text-based adventage where user is presented a scenario
with different options. Depending on the option they choose, they have 
different consequences, which in turn present different choices for the next action.

"""

# First prompt story to the user 

# Used "\n" to print blank line and " " to break the line of string for proper fotmatting
# Level one
game = input("\nWelcome, coder! You have a bug in your code. To solve it, will you: STEP into "
         "functions, SET breakpoints, or WATCH variables? Each choice unveils coding secrets and fun! ")

game = (game.lower()) # Converts players input to lowercase.
#print()  Print blank line space

# Level 2 adventure story either STEP, SET OR WATCH
step = ("\nYou Have chose to step into functions. The function's logic is messy! Do you REFACTOR it, "
        "add COMMENTS, or just REWRITE it entirely? Your decision shapes the code's future. ")

set = ("\nYou've set a breakpoint! The code pauses abruptly, giving you a chance to investigate. "
        "Now, will you: SUPERVISE the call stack for clues, EXAMINE variable values in detail, or MOVE "
        "to the next instruction? Each decision leads to new discoveries and coding fun! ")

watch = ("\nYou choose to watch variables. As you monitor their values, you notice something odd. Do you: "
        "INSPECT the memory, TRACK changes over time, or COMPARE with expected values? Each action reveals "
        "insights into the bug's behavior ")

# Level 3 adventure story when the player chooses STEP
refactor = ("\nYou start refactoring the messy function. Breaking it into smaller parts, you see improvements. But now, "
        "do you: TEST  each part, DOCUMENT the changes, or OPTIMIZE for performance? Your clean code efforts pay off! ")

comments = ("\nYou decide to add comments to clarify the logic. As you write, you realize the code is still confusing. Do you: "
        "SIMPLIFY the code first, ADD examples in comments, or ASK a colleague for review? Good documentation helps everyone! ")

rewrite = ("\nYou opt to rewrite the function from scratch. With a fresh start, the logic becomes clearer. But now, do you: "
        "USE a new algorithm, COPY snippets from online, or ITERATE with feedback? Rewriting can be rewarding but risky! ")

# Level 3 adventure story when the players chooses WATCH
inspect = ("\nInspecting the memory, you find a variable pointing to the wrong address. This could " 
        "be the issue! Do you: CORRECT the pointer, CHECK for null values, or ANALYZE the heap? Your " 
        "deep dive into memory management pays off. ")

track = ("\nTracking changes over time, you see the variable fluctuating unexpectedly. It's time" 
        "to dig deeper! Do you: LOG the values, SET a watchpoint, or GRAPH the data? Understanding" 
        "patterns helps pinpoint the bug. ")


compare = ("\nComparing with expected values, you spot a discrepancy in the output. Why is this happening? " 
        "Do you: VALIDATE the input, REVIEW the logic, or TEST with different data? Your analytical skills " 
        "lead to the root cause. ")


# Level 3 adventure story when the players chooses SET
supervise = ("\nSupervising the call stack, you see a tangled web of function calls. One looks suspicious! "
        "Do you: TRACE back to the origin, ANALYZE the parameters passed, or SEARCH for documentation? Your " 
        "detective work pays off in bug hunting! ")


examine = ("\nExamining variables, you spot a null value causing issues. It's time to act! Will you: "
        "COMPARE it with expected values, MODIFY it to test a fix, or LOG it for later analysis? " 
        "Your choices reveal the bug's root cause. ")


move = ("\nMoving over the line, you skip a complex method but land in a loop. What next? Do you: " 
        "PROCEED cautiously, JUMP to a specific label, or RESTART the debugging session? Each "
        "move teaches you about control flow. ")

# Level 4 adventure story when the players chooses refactor under step
# Words where not capped anymore because questions were asked to unlock their prices.
test = ("\nYou test each refactored part and find one failing unit test. It's time to fix it! Do you: debug the test, "
        "update the test case, or mock dependencies? Thorough testing ensures reliability. \n\nNo need to bother, "
        "you are a competent programmer, you are doing hard things, having come this far. Answer this "
        "question and unlock your reward: What are the errors in codes or programs called? ")

# using \n\n in the middle of the text breakline and and print blank line space
document = ("\nDocumenting the changes, you create a clear README. But you wonder if it's enough. "
        "Do you: include code examples, add diagrams, or share with the team? Good docs make code accessible. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

optimize = ("\nOptimizing for performance, you profile the code and identify a slow loop. To speed it up, do you: "
        "cache results, reduce iterations, or use a more efficient algorithm? Your optimizations make a difference! "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called?")

# Level 4 adventure story when the players chooses simplify under steps
simplify = ("\nYou simplify the code before commenting, making it more readable. But now, do you: remove "
        "redundant comments, ensure logic is clear, or validate with tests? Simplicity is key to understanding. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

add = ("\nYou add examples in comments to illustrate usage. This helps, but the code might still need work. Do "
        "you: test the examples, expand the documentation, or refine the code? Examples bridge the gap between "
        "code and users. \n\nNo need to bother, you are a competent programmer, you are doing hard things, having "
        "come this far. Answer this question and unlock your reward: What are the errors in codes or programs called? ")

ask = ("\nYou ask a colleague to review your comments. They suggest improvements. Do you: incorporate their feedback, "
        "discuss further, or thank them and move on? Collaboration improves code quality. \n\nNo need to bother, you are a "
        "competent programmer, you are doing hard things, having come this far. Answer this question and unlock your "
        "reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses rewrite under step

use = ("\nYou use a new algorithm from a research paper. It's efficient but complex. Do you: verify its correctness, "
        "benchmark it, or seek expert advice? Innovation requires careful implementation. \n\nNo need to bother, "
         "you are a competent programmer, you are doing hard things, having come this far. Answer this question "
         "and unlock your reward: What are the errors in codes or programs called? ")

copy = ("\nYou copy code snippets from online, but worry about licensing and bugs. Do you: check the license, "
        "review the code, or modify to fit your needs? Borrowing code comes with responsibilities. \n\nNo need "
        "to bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

iterate = ("\nYou iterate on the rewrite with feedback from peers. Each version gets better. Do you: "
        "gather more feedback, set a deadline, or deploy the current version? Iteration leads to excellence. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses inspect under watch
correct = ("\nCorrecting the pointer, you fix the memory address. The code runs smoother now! But wait, "
        "do you: verify the fix, run tests, or document the change? Ensuring stability is key. \n\nNo need to "
        "bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

check = ("\nChecking for null values, you find one that shouldn't be there. This causes a crash! Do you: "
        "handle the null, assert for safety, or ignore it? Proper error handling prevents failures. \n\nNo need "
        "to bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

analyze = ("\nAnalyzing the heap, you discover a memory leak. This is draining resources! Do you: free unused "
        "memory, use a garbage collector, or optimize allocations? Memory management is crucial for performance."
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses track under watch
log = ("\nLogging the values, you capture detailed data during execution. Now you have too much info! Do you: "
        "filter the logs, search for patterns, or corrolate with events? Effective logging reveals insights. \n\nNo "
        "need to bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

setting = ("\nSetting a watchpoint, you pause when the variable changes. This catches the exact moment of bug! "
        "Do you: examine the stack, modify the value, or continue execution? Watchpoints are powerful tools. \n\nNo "
        "need to bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

graph = ("\nGraphing the data, you visualize the variable's behavior over time. A pattern emerges! "
        "Do you: zoom in on anomalies, export the graph, or share with the team? Visualizations make data clear. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses compare under watch
validate = ("\nValidating the input, you find invalid data causing the issue. Time to sanitize! Do "
        "you: sanitize the input, throw an error, or apply defaults? Input validation is a key defense. \n\nNo need "
        "to bother, you are a competent programmer, you are doing hard things, having come this far. Answer this "
        "question and unlock your reward: What are the errors in codes or programs called? ")

review = ("\nReviewing the logic, you spot a flawed condition in the code. This explains the bug! Do "
        "you: adjust the condition, add more cases, or simplify the logic? Clear logic reduces errors. \n\nNo "
        "need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

test = ("\nTesting with different data, you reproduce the bug consistently. Now to fix it! Do you: "
        "Isolate the cause, impliment a fix, or regression test? Thorough testing ensures quality. \n\nNo need to "
        "bother, you are a competent programmer, you are doing hard things, having come this far. Answer this "
        "question and unlock your reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses supervise under set
trace = ("\nTracing back, you find a recursive function without a base case! It's causing a stack overflow. Will you: "
        "add a base case now, increase the stack size temporarily, or optimize the algorithm entirely? Your solution "
        "prevents crashes. \n\nNo need to bother, you are a competent programmer, you are doing hard things, having come "
        "this far. Answer this question and unlock your reward: What are the errors in codes or programs called? ")

analyzing = ("\nAnalyzing parameters, you notice inconsistent data types being passed. This leads to runtime errors. "
        "Do you: validate the inputs first, cast them to correct types, or refactor the function signature? Your fix "
        "ensures type safety. \n\nNo need to bother, you are a competent programmer, you are doing hard things, having "
        "come this far. Answer this question and unlock your reward: What are the errors in codes or programs called? ")

search = ("\nSearching documentation, you discover a deprecated API causing the bug. Time for an update! Will you: "
        "replace it with a modern version, test the old one for compatibility, or ignore it and hack a workaround? "
        "Learning best practices pays off. \n\nNo need to bother, you are a competent programmer, you are doing hard things, "
        "having come this far. Answer this question and unlock your reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses examination under set
second_compare = ("\nComparing values, you see a mismatch between expected and actual results. The bug is clear! Do you: "
        "adjust the logic, rerun tests with new data, or blame the data source? Your critical thinking saves the day." 
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. Answer this" 
        "question and unlock your reward: What are the errors in codes or programs called? ")

modify = ("\nModifying the variable, you change it to a test value and the code works! But is it safe? Will you: "
        "commit the change, revert to original, or write a unit test? Your decision impacts code quality. \n\nNo need " 
        "to bother, you are a competent programmer, you are doing hard things, having come this far. Answer this " 
        "question and unlock your reward: What are the errors in codes or programs called? ")

logging = ("\nLogging the variable, you capture its value over time and spot a pattern. It's fluctuating oddly! Do "
        "you: graph the data for clarity, alert the team, or ignore it as noise? Your observation leads to insights. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. "
        "Answer this question and unlock your reward: What are the errors in codes or programs called? ")

# Level 4 adventure story when the players chooses move under set
proceed = ("\nProceeding cautiously, you encounter an exception handler. It's swallowing errors! Will you: handle the "
        "exception properly, rethrow it for visibility, or disable it temporarily? Your error handling skills improve. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

jump = ("\nJumping to a label, you bypass broken code but miss key logic. This feels risky! Do you: refactor the "
        "skipped section, add comments for clarity, or leave it for later? Your choices affect maintainability. "
        "\n\nNo need to bother, you are a competent programmer, you are doing hard things, having come this far. Answer "
        "this question and unlock your reward: What are the errors in codes or programs called? ")

restart = ("\nRestarting the session, you clear state and begin fresh. The bug reappears! Will you: check environment "
        "variables, review recent changes, or consult a colleague? A fresh perspective often helps. \n\nNo need to bother, "
        "you are a competent programmer, you are doing hard things, having come this far. Answer this question and unlock "
        "your reward: What are the errors in codes or program are called ")

winner = "\nCongratulations! Your answer is correct, and you have won $100. Your consistency has paid off! 🥰 🥳"

try_again = "\nYou are closer to unlocking your prize, take a cup of coffee, calm your nerves and try again. 💪 ⚒ "

if game == "step": # first question from level 1
    display = input(step)
    if display.lower() == "refactor": 
        display = input(refactor)
        if display.lower() == "test":
            display = input(test)
            while display.lower() == "bugs":
                print(winner) # the response to the final questions is "bugs"
            else:
                print(try_again)
        elif display.lower() == "document":
            display = input(document)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "optimize":
            display = input(optimize)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    elif display.lower() == "comments": # check if conditions is met 
        display = input(comments) #then print the expected adventure story 
        if display.lower() == "simplify":
            display = input(simplify)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "add":
            display = input(add)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "ask":
            display = input(ask)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    elif display.lower() == "rewrite":
        display = input(rewrite)
        if display.lower() == "use":
            display = input(use)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "copy":
            display = input(copy)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "iterate":
            display = input(iterate)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    else:
        print("\nDear coder, You can only proceed to the next level if you choose from the three "
            "capped words in the story. Enjoy the coding adventure game!")
elif game == "watch": # elif - once a condition is met the program executes without checking other conditions again.
    display = input(watch)
    if display.lower() == "inspect":
        display = input(inspect)
        if display.lower() == "correct":
            display = input(correct)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "check":
            display = input(check)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "analyze":
            display = input(analyze)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    elif display.lower() == "track":
        display = input(track)
        if display.lower() == "log":
            display = input(log)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "set":
            display = input(setting)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "graph":
            display = input(graph)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    elif display.lower() == "compare":
        display = input(compare)
        if display.lower() == "validate":
            display = input(validate)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "review":
            display = input(review)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "test":
            display = input(test)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    else:
        print("\nDear coder, You can only proceed to the next level if you choose from the three "
            "capped words in the story. Enjoy the coding adventure game!")
elif game == "set":
    display = input(set)
    if display.lower() == "supervise":
        display = input(supervise)
        if display.lower() == "trace":
            display = input(trace)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "analyzing":
            display = input(analyzing)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "search":
            display = input(search)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else: # manage wrong input by players
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    elif display.lower() == "examine":
        display = input(examine)
        if display.lower() == "compare": 
            display = input(second_compare)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "modify":
            display = input(modify)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "log":
            display = input(logging)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    elif display.lower() == "move":
        display = input(move)
        if display.lower() == "proceed":
            display = input(proceed)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "jump":
            display = input(jump)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        elif display.lower() == "restart":
            display = input(restart)
            if display.lower() == "bugs":
                print(winner)
            else:
                print(try_again)
        else:
            print("\nDear coder, You can only proceed to the next level if you choose from the three "
                "capped words in the story. Enjoy the coding adventure game!")
    else:
        print("\nDear coder, You can only proceed to the next level if you choose from the three "
            "capped words in the story. Enjoy the coding adventure game!")
else:       # If  the first respond is incorrect, the the program falls back to this response
    print("\nDear coder, You can only proceed from level 1 to level 2 if you choose from the three "
          "capped words in the story. Enjoy the coding adventure game!") 
print()