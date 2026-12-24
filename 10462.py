import sys
input = sys.stdin.buffer.readline

class DSU:
    def __init__(self , n):
        self.size = [1]*n
        self.parent = list(range(n))
    def find(self , x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self , a , b):
        roota , rootb = self.find(a) , self.find(b)
        if roota != rootb:
            if self.size[roota] < self.size[rootb]:
                roota , rootb = rootb , roota
            self.size[roota] += self.size[rootb]
            self.parent[rootb] = roota
            return True
        return False
def special_kruskal(n , l , lines , ban):

    dsu = DSU(n)
    v = 0
    w = 0
    for i in range(l):
        if i == ban:continue
        d , a , b = lines[i]
        if dsu.find(a) != dsu.find(b):
            dsu.union(a , b)
            v += 1
            w += d
            if v == n-1:
                return w
    return -1

def main():
    t = int(input())
    for case in range(t):
        n , l = map(int , input().split())
        lines = []
        for i in range(l):
            a , b , d = map(int , input().split())
            a -= 1
            b -= 1
            lines.append([d , a , b])
        if n == 1:
            print(f"Case #{case+1} : No second way")
            continue       
        dsu = DSU(n)
        lines = sorted(lines)
        v = 0
        flag = False
        w = 0
        used = [False]*l
        for i in range(l):
            d , a , b = lines[i]
            if dsu.find(a) != dsu.find(b):
                dsu.union(a , b)
                used[i] = True
                v += 1
                w += d
                if v == n-1:
                    flag = True
                    break
        if not flag:
            print(f"Case #{case+1} : No way")
        else:
            found = float("inf")
            for i in range(l):
                if used[i]:
                    c = special_kruskal(n , l , lines , i)
                    if c != -1:
                        found = min(found , c)
            if found == float("inf"):
                print(f"Case #{case+1} : No second way")
            else:
                print(f"Case #{case+1} : {found}")

if __name__ == "__main__":
    main()
