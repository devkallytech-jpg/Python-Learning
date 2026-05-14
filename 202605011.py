# 二進位換算先存入陣列中
def bin_conversion(num):
    binnum_list=[]
    for i in range(8): 
        binnum_list.insert(0, num%2)
        num//=2
        
    return binnum_list

#將陣列中的文字轉成數字顯示
def list_string_conversion(binnum):
    bnum = "".join(str(binnum1) for binnum1 in binnum)
      
    return int(bnum)


ip=input("請輸入一個IPv4位址(以點分隔):").split(".")
count=len(ip)
i=0
ip_change=''
for i in range(i,count):     
    ip1=list_string_conversion(ip[i])
    ip2=f"{list_string_conversion(bin_conversion(ip1)):08d}"
    ip_change += str(ip2) + ' '

print(ip)
print(f"轉二進位後為:"+ip_change)
        

