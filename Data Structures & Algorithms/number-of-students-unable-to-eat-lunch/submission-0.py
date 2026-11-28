class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        c=students.count(0)
        s=students.count(1)
        for i in sandwiches:
            if i==1 and s!=0:
                s-=1
            elif i==0 and c!=0:
                c-=1
            else:
                break
        return c+s


        