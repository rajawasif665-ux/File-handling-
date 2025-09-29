with open("sample.txt",'r') as f:
    count=1
    for line_reader in f:
        print(f"{count}. {line_reader}")
        count+=1