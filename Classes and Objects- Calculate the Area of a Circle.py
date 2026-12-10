class cse:
    def mech(self, r):
        area = 3.14159 * r * r
        print("Area of circle:", area)

r = float(input("Enter radius: "))
obj = cse()
obj.mech(r)
