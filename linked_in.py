# def Anagram(a,b):
#     if len(a)!=len(b):
#         return False
#     dict={}
#     for i in a:
#         if i not in dict:
#             dict[i]=1
#         else:
#             dict[i]+=1
#     for i in b:
#         if i not in dict:
#             return "False"
#         else:
#             dict[i]-=1
#     for values in dict.values():
#         if values>0:
#             return "False"
#     return True

# print(Anagram("listen","silent"))  #True
# print(Anagram("heart","earth"))  #True
# print(Anagram("cat","dog"))  #False



    
# def rotate_array(list):
#     n=len(list)-1
#     for i in range(len(list)//2):
#         list[i],list[n-i]=list[n-i],list[i]
#     return list

# print(rotate_array([1,2,3,4,5,6,7,8,9]))   # [9,8,7,6,5,4,3,2,1]




# def kth_largest_element(list,n):
#     if n<=len(list):
#         temp=list[:]
#         for i in range(n):
#             max_value=temp[0]
#             max_index=0
#             for j in range(len(temp)):
#                 if max_value<list[j]:
#                     max_value=list[j]
#                     max_index=j
#             temp.pop(max_index)
#         return max_value
#     else:
#         return None

# print(kth_largest_element([34,12,56,89,98],2))  #89
# print(kth_largest_element([34,12,56,89,98],3))  #56


# def palindromic_substring(s):
#     def explore(left,right):
#         while left>=0 and right<len(s) and s[left]==s[right]:               
#             left-=1
#             right+=1
#         return s[left+1:right]

#     longest= ""
#     for i in range(len(s)):
#         odd = explore(i,i)
#         even = explore(i,i+1)
#         longest = max(longest,odd,even,key=len)

#     return longest

# print(palindromic_substring("aabbaabbccdd"))


# def valid_perfect_square(num):
#     if num<0:
#         return False
#     left = 1
#     right = num
#     while left<=right:
#         mid = (left+right)//2
#         sq_mid = mid**2
#         if num == sq_mid:
#             return True
#         elif num<sq_mid:
#             right = mid-1
#         else:
#             left = mid+1
#     return False

# print(valid_perfect_square(18))      #False
# print(valid_perfect_square(64))      #True


# def longest_common_prefix(li):
#     prefix=""
#     start=li[0]
#     for i in range(len(start)):                                                                     
#         ch = start[i]
#         for str in li[1:]:
#             if ch!=str[i] or i>=len(str):
#                 return prefix
#         prefix+=ch
#     return prefix

# print(longest_common_prefix(["flower","flight","flow"]))      #fl


def rotate(arr,k):
    n = len(arr)
    k = k%n
    def internal_rotate(start,end):
        while start<end:
            temp = arr[start]
            arr[start] = arr[end]
            arr[end] = temp
            start+=1
            end-=1
    internal_rotate(0,n-1)
    internal_rotate(0,k-1)
    internal_rotate(k,n-1)
    return arr


print(rotate([1,2,3,4,5,6,7],2))          #Output :- [6, 7, 1, 2, 3, 4, 5]
