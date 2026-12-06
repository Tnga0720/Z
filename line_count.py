line_count = 0
char_count = 0
a = {}

with open(r"D:\桌面\111.txt",encoding="utf-8") as f:
    for line in f:
        line_count += 1
        line = line.rstrip("\n")
        char_count += len(line)
        for c in line:
            if'\u4e00'<=c<='\u9fff':
                a[c] = a.get(c,0)+1
    top5  = sorted(a.items(),key = lambda x:x[1],reverse=True)[:5]

    print("总行数为",line_count)
    print("总字数为",char_count)
    for char,n in top5:
        print(char,"出现了",n,"次")
    

