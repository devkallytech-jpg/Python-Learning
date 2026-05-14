ip=input("請輸入一個IPv4位址(以點分隔):").split(".")
count=len(ip)
i=0
ip_change=''
ip2=''
for i in range(i,count):     
    ip1=f"{int(ip[i]):08b}"
    if i< count-1:
        ip2 += str(int(ip[i])) + '.'         
    else:     
        ip2 += str(int(ip[i]))
    ip_change += str(ip1) + ' '
print(ip2)
print(f"轉二進位後為:"+ip_change)


        

