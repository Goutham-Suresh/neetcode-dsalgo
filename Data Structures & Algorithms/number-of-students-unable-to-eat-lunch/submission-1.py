from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        sutdentCount = {0:students.count(0),1:students.count(1)}

        for i in sandwiches:
            if sutdentCount[i] == 0:
                break
            if sutdentCount[i]>0:
                sutdentCount[i]-=1
        
        return sutdentCount[0]+sutdentCount[1]

    def countFaster(self, students: List[int], sandwiches: List[int]) -> int:
        students = deque(students)
        sandwiches = deque(sandwiches)
        while sandwiches:
            if students[0] == sandwiches[0]:
                students.popleft()
                sandwiches.popleft()
            else:
                students.append(students.popleft())
            if sandwiches and (sandwiches[0] not in students):
                return len(students)
            
        return 0