# Name= Aarya Upadhyay
# Enrollment No= 0176CD231004
# Batch = Advance Python+DSA Batch 17 (12:10-01:50)


#Q1 Reverse an array
arr=[0,1,0,2,2,1,4,3,4]
arr1=[2,3,4,5]
"""def reverse_array(arr):
    left=0
    right=len(arr)-1
    while left<right:
        arr[left],arr[right]=arr[right],arr[left]
        left+=1
        right-=1
    return arr
arr=[1,2,3,4]
a=reverse_array(arr)
print(a)

#Q2 Find Max and Min Element

def Max_Min(arr):
    arr.sort()
    print(f"the max ele {arr[len(arr)-1]} and min {arr[0]}")
Max_Min(arr) 

#Q3 Find the sum of the elements

def Sum_array(arr):
    sum=0
    for i in range(len(arr)):
        sum+=arr[i]
    print(sum)
Sum_array(arr)

#Q4 Find Second largest element

def Sec_Largest(arr):
    arr.sort()
    print(arr[len(arr)-2])
Sec_Largest(arr)

#Q5 Count Freq of element

def Freq_Ele(arr):
    freq={}
    for ch in arr:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch]=1
    print(freq)
Freq_Ele(arr)

#Q6 Check if array is sorted

def If_Sort(arr):
    max=arr[0]
    for i in range(1,len(arr)):
        if arr[i]>arr[i-1]:
            continue
        else:
            print("not sorted")
            
            break
    
If_Sort(arr)

#Q7 Rotate array by k position to the right
def Rotate_array(arr,k):
    for i in range(k):
        temp=arr[0]
        for j in range(1,len(arr)):
            arr[j-1]=arr[j]
        arr[len(arr)-1]=temp
    print(arr)
Rotate_array(arr,2)

#Q8 Find Pair with Given Sum: Find a pair of elements that adds up to a target sum.

def  pair_sum(arr,s):
    sum=0
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if s==arr[i]+arr[j]:
                a=(arr[i],arr[j])
                print(a)
pair_sum(arr,4)


#Q9. Remove Duplicates from Array: Remove duplicates from the array while maintaining order.

def remove_duplicte(arr):
    a=[]
    for i in range(len(arr)):
        temp=arr[i]
        for j in range(i+1,len(arr)):
            if temp==arr[j]:
                continue
            else:
                if temp not in a:
                    a.append(temp)
    print(a)

   
remove_duplicte(arr)


#Q10 Merge Two Sorted Arrays

#2 pointer method can be used in this condition where 2 sorted arrays are given
def merge_arrays(arr1,arr2):
    merged=[]
    i=0
    j=0
    while i<len(arr1) and j<len(arr2):
        if arr1[i]<arr2[j]:
            merged.append(arr1[i])
            i+=1
        else:
            merged.append(arr2[j])
            j+=1
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])
    print(merged)
arr1=[1,2,3]
arr2=[1,2,3]
merge_arrays(arr1,arr2)

#Q11 Remove given Element from Array

def remove_ele(arr,a):
    arr1=[]
    for i in range(len(arr)):
        if arr[i]!=a:
            arr1.append(arr[i])
    print(arr1)
remove_ele(arr,2)

#Q12 Find the Missing Number: Find the missing number in an array of size n containing numbers from 1 to n.
arr2=[1,2,4,5]
def missing_no(arr2,n):
    expected_sum=n*(n+1)//2
    actul_sum=sum(arr2)
    missing_num=expected_sum-actul_sum
    print(missing_num)
missing_no(arr2,5)

#Q13 Find Duplicates in an Array
def dup(arr):
    d=[]
    for i in range(len(arr)):
        temp=arr[i]
        for j in range(i+1,len(arr)):
            if temp==arr[j]:
                d.append(temp)
            else:
                continue
    print(d)
dup(arr)

#Q14 find intersection elements
def intersection(arr,arr1):
    inter=[]
    for i in range(len(arr)):
        temp=arr[i]
        if temp in arr1:
            if temp not in inter:
               inter.append(temp)
    print(inter)
intersection(arr,arr1)


#Q15 find union of 2 arrays 
def union(arr,arr1):
    result=[]
    seen=set()
    for i in arr+arr1:
        if i not in seen:
            result.append(i)
            seen.add(i)
    print(result)
union(arr,arr1)


#Q16 Check if Two Arrays Are Equal: if two arrays contain the same elements
def check_array(arr,arr1):
    arr.sort()
    arr1.sort()
    return arr==arr1
c=check_array(arr,arr1)
print(c)


#Q17 Find the Leader Elements: An element is a leader if it is greater than all elements to its right.
def leader_element(arr):
    a=[]
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                continue
            else:
                break
    if j==len(arr)-1:
        return arr[i]
    else:
        print("No Leader Element")
l=leader_element(arr)
print(l)


#Q18 Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements.

def pushZerosToEnd( arr):
        pos = 0   # position to place next non-zero

        for i in range(len(arr)):
            if arr[i] != 0:
                arr[pos], arr[i] = arr[i], arr[pos]
                pos += 1

        return arr
pushZerosToEnd(arr)
 

#Q19Find Subarray with Given Sum. 

class Solution:
    def subarraySum(self, arr, target):
        start = 0
        curr_sum = 0
        
        for end in range(len(arr)):
            curr_sum += arr[end]
            
            while curr_sum > target and start <= end:
                curr_sum -= arr[start]
                start += 1
                
            if curr_sum == target:
                return [start + 1, end + 1]   # 1-based indexing
        
        return [-1]


#Q20 Rotate Array to the Left by k Positions

def rotate_left(arr,d):
    n=len(arr)
    d=d%n
    arr[:d]=reversed(arr[:d])
    arr[d:]=reversed(arr[d:])
    arr[:]=reversed(arr)
    return arr
a=rotate_left(arr,2)
print(a)
            


#21  Find the Kth Smallest Element
def k_smallest(arr,k):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                temp=arr[i]
                arr[i]=arr[j]
                arr[j]=temp
    return arr[k-1]
a=k_smallest(arr,2)
print(a) 


#Q22 find all subarrays 
def subarray(arr):
    r=[]
    for i in range(len(arr)):
        for j in range(i,len(arr)):
            r.append(arr[i:j+1])
    print(r)
subarray(arr)


#Q23Maximum Sum Subarray (Kadane's Algorithm)

def maxSubarraySum(arr):
    max_sum = arr[0]
    curr_sum = arr[0]
        
    for i in range(1, len(arr)):
        curr_sum = max(arr[i], curr_sum + arr[i])
        max_sum = max(max_sum, curr_sum)
        
    print(max_sum)
maxSubarraySum(arr)

#Q24 Rearrange Array Alternately: Rearrange an array such that elements alternate between the largest and smallest.
class Solution:
    def rearrange(self, arr):
        n = len(arr)
        
        min_idx = 0
        max_idx = n - 1
        max_elem = arr[n - 1] + 1   # must be greater than any element
        
        # Encode both old and new values
        for i in range(n):
            if i % 2 == 0:
                arr[i] += (arr[max_idx] % max_elem) * max_elem
                max_idx -= 1
            else:
                arr[i] += (arr[min_idx] % max_elem) * max_elem
                min_idx += 1
        
        # Decode to get final values
        for i in range(n):
            arr[i] //= max_elem
        
        return arr


#Q25 Find Majority Element: Find the element that appears more than n/2 times.
def maj(arr):
    from collections import Counter
    count=Counter(arr)
    n=len(arr)
    for k in count:
        if arr[k]>n//2:
            return k
m=maj(arr)
print(m)

#Q26 Find Peak Element: A peak element is greater than its neighbors. Find one such element.
def findPeakElement(self, nums: List[int]) -> int:
        n = len(nums)
    
        if n == 1:
            return 0
    
        if nums[0] > nums[1]:
            return 0
    
        if nums[n-1] > nums[n-2]:
            return n-1
    
        for i in range(1, n-1):
            if nums[i] > nums[i-1] and nums[i] > nums[i+1]:
                return i
            
#Q27 Find the First Missing Positive: Find the smallest positive integer missing in the array.
def firstMissingPositive(self, nums: List[int]) -> int:
        n=len(nums)
        for i in range(n):
            while 1<=nums[i]<=n and nums[nums[i]-1]!=nums[i]:
                c_i=nums[i]-1
                nums[i],nums[c_i]=nums[c_i],nums[i]
        for i in range(n):
            if nums[i]!=i+1:
                return i+1
        return n+1        

#Q28 sort 0s 1s 2s
def sort012(self, arr):
        low = 0
        mid = 0
        high = len(arr) - 1

        while mid <= high:
            if arr[mid] == 0:
                arr[low], arr[mid] = arr[mid], arr[low]
                low += 1
                mid += 1

            elif arr[mid] == 1:
                mid += 1

            else:  # arr[mid] == 2
                arr[mid], arr[high] = arr[high], arr[mid]
                high -= 1

        return arr
#Q29 Find the Longest Consecutive Sequence: Find the length of the longest consecutive sequence of integers.

def longestConsecutive(self, nums: List[int]) -> int:
    if not nums:
        return 0

    nums.sort()

    longest = 1
    current = 1

    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            continue
        elif nums[i] == nums[i - 1] + 1:
            current += 1
        else:
            longest = max(longest, current)
            current = 1

    return max(longest, current)

#Q30 Product of Array Except Self
#Given an array, return a new array where each element is the product of all elements except itself.
#Do not use division.

Input: [1,2,3,4]
Output: [24,12,8,6]

def productExceptSelf(nums):
    n = len(nums)
    result = [1] * n

    # Prefix products
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]

    # Suffix products
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result

#Q31. Find Equilibrium Index: Find an index such that sum of elements on left = sum on right.
def findEquilibriumIndex(nums):
    total_sum = sum(nums)
    left_sum = 0

    for i in range(len(nums)):
        right_sum = total_sum - left_sum - nums[i]

        if left_sum == right_sum:
            return i

        left_sum += nums[i]

    return -1

#Q32. Find Maximum Product Pair: Find two elements whose product is maximum.
def maxProductPair(nums):
    if len(nums) < 2:
        return None

    max1 = max2 = float('-inf')
    min1 = min2 = float('inf')

    for num in nums:
        # Update largest
        if num > max1:
            max2 = max1
            max1 = num
        elif num > max2:
            max2 = num

        # Update smallest
        if num < min1:
            min2 = min1
            min1 = num
        elif num < min2:
            min2 = num

    product1 = max1 * max2
    product2 = min1 * min2

    if product1 > product2:
        return (max1, max2)
    else:
        return (min1, min2)


#Q33. Find Maximum Difference (j > i)
def maxDifference(nums):
    if len(nums) < 2:
        return 0

    min_so_far = nums[0]
    max_diff = float('-inf')

    for i in range(1, len(nums)):
        diff = nums[i] - min_so_far
        max_diff = max(max_diff, diff)
        min_so_far = min(min_so_far, nums[i])

    return max_diff



        


"""
