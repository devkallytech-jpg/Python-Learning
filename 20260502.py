# 檢查是否為IPv4
def check_ip_status(ip4):
    #檢查ipv4的長度是否為4位
    countip=len(ip4)
    if countip !=4:
       return False
    
    i=0
    #檢查ipv4是否數字
    for i in range(i,countip): 
        #檢查是否為純數字且不為空         
        if not ip4[i].isdigit():
            return False
        
        #檢查數字範圍是否在0~255之間
        ip5=int(ip4[i])
        if ip5 < 0 or ip5 > 255:
            return False
        
        #檢查前導零
        if len(ip4[i]) > 1 and ip4[i].startswith('0'):
             return False
    return True
       
# 將IPv4轉二進位 
def bin_conversion(ip):
    count=len(ip)
    i=0
    ip_change=''
    ip2=''
    for i in range(i,count):     
        ip1=f"{int(ip[i]):08b}"      
        if i< count-1:
            ip_change += str(ip1) + '.'         
        else:     
            ip_change += str(ip1)          
    return ip_change
    
#檢查兩IP是否為相同子網路
def check_ip(ip1,ip2,maskip):
    #呼叫IPv4轉二進位的自定函式   
    
    if check_ip_status(ip1):
        binnum_list=bin_conversion(ip1)
    else:
        return False
    
    if check_ip_status(ip2):
        binnum_list1=bin_conversion(ip2)
    else:
        return False
    
    if check_ip_status(maskip):
        binnum_listm=bin_conversion(maskip)
    else:
        return False
        
    ip_num1 = binnum_list.split('.')
    ip_num2 = binnum_list1.split('.')
    ip_mnum = binnum_listm.split('.')
    ip_num11=''
    ip_num21=''
    for i in range(4): 
        ip_num11 += str(int(ip_num1[i],2) & int(ip_mnum[i],2)) + ' '
        ip_num21 += str(int(ip_num2[i],2) & int(ip_mnum[i],2)) + ' ' 
            
    lastans = (ip_num11 == ip_num21)
    return lastans, ip_num11, ip_num21   

ip=input("請輸入一個IPv4位址(以點分隔):").split(".")
count=len(ip)
i=0
ip2, ip_change1, ip_change2='','',''
ip_change=''

for i in range(i,count):     
    ip1=f"{int(ip[i]):08b}"
    if i< count-1:
        ip2 += str(int(ip[i])) + '.'         
    else:     
        ip2 += str(int(ip[i]))

    ip_change += str(ip1) + ' '
print("IP:"+ip2+f"轉二進位後為:"+ip_change)

ip3=input("請輸入第二個IPv4位址(以點分隔):").split(".")
ip4=input("請輸入子網路遮罩(以點分隔):").split(".")
lastans,ip_no1,ip_no2 = check_ip(ip,ip3,ip4)

count=len(ip)
i=0
for i in range(i,count): 
    if i< count-1:
        ip_change1 += str(int(ip3[i])) + '.'   
        ip_change2 += str(int(ip4[i])) + '.'        
    else:     
        ip_change1 += str(int(ip3[i]))
        ip_change2 += str(int(ip4[i]))
     
    
print(f"{ip2}與{ip_change2}運算後結果為{ip_no1}")
print(f"{ip_change1}與{ip_change2}運算後結果為{ip_no2}")   
    
if lastans == True:
    print(f"{ip2}和{ip_change1}是相同子網路")       
else:      
    print(f"{ip2}和{ip_change1}不是相同子網路") 