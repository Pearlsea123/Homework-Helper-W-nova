# ========================== Homework Helper ===============================
print("========================== Homework Helper ===============================")
print("Hi! I am Rose, your homework helper. I will track your progress to help you complete 4 homeworks! bye!")
# I will ALWAYS do my inputs... and NOBODY WILL STP ME! MWA HAHAHAHA!
Hw1= input("What is your 1st homework: ")
Hw2= input("What is your 2nd homework: ")
Hw3= input("What is your 3rd homework: ")
Hw4= input("What is your 4th homework: ")

totHomework = 4
original_count = totHomework
print(f"You have {original_count} homework tasks to finish today!\n")
print()
print("="*35)
print()

completed_count = 0
Hnum = 1
 
while Hnum <= totHomework:
 
    
    if Hnum == 1:
        next_task = Hw1
    elif Hnum == 2:
        next_task = Hw2
    elif Hnum == 3:
        next_task = Hw3
    else:
        next_task = Hw4
 
    answer = input(f"Have you finished: {next_task}? (yes/no): ")
 

    if answer == "yes":
        completed_count += 1
        Hnum += 1
        print("YAY! AMAZING & ASTONISHING job! keep up the good work to finish all your homeworks'! ")
    else:
        print("Whenever your ready! If you want chillax or a while then complete your homework. Soooo... I'll be waiting!")
 
    
    print("Homeworks' remaining... ", totHomework - completed_count)
    print()
print("Dear Homeworker," 
 "Good job at finishing all your homeworks so now.. time for summary! ee next homework. From Rose. P.S Please come again, I get very lonely. So-anyways-BYEBYEBYE")
 
# SUMMARY THEN FINISH.. SAD ME CUASE VERY LESS INPUTTING HAPPENING SO ^_^ me... 
print("\n===== HOMEWORK COMPLETION SUMMARY =====")
print("Homework Assigned Today:", original_count)
print("Homework Completed:", completed_count)
print("Homework Remaining:", totHomework - completed_count)
print("=======================================")
