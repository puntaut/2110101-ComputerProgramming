def index_of(grades, ID):
    index = -1
    for i in range(len(grades)) :
        if grades[i][0] == ID :
            index = i
    return index

def upgrade(grades, IDs):
    letter = ["F", "D", "D+", "C", "C+", "B", "B+", "A"]
    grades.sort()
    IDs.sort()

    for i in range(len(grades)) :
        for j in range(len(IDs)) :
            if grades[i][0] == IDs[j] :
                grade_index = letter.index(grades[i][1])
                if grade_index != 7 :
                    grades[i][1] = letter[grade_index+1]
                else :
                    grades[i][1] = letter[grade_index]

# DON'T remove the following three lines
exec(input())
exec(input())
exec(input())
