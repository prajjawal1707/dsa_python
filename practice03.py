# arr = [5, 2, 8, 1]
# target = 8
# for i in range(len(arr)):
#     if arr[i] == target:
#         print(i)
        
# arr = [5,2,8,1]
# target = 8
# for i in range(len(arr)):
#     if arr[i] == target:
#         print(i)


# Linear serach 

# arr = [5,2,8,1]
# target = 8
# for i in range(len(arr)):
#     if arr[i] == target:
#         print(i)

# Practice:
# - Search for an element
# - Count occurrences
# - First occurrence

# s = "hElLo"
# print(s.lower())
# # print(s.upper())
# # print(s.lower())
# print(s.upper())

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0) + 1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch,0) + 1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0) +1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch,0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch,0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch,0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = 0
# for ch  in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# freq = {}
# for ch in "apple":
#     freq[ch] = freq.get(ch, 0)+1
# print(freq)

# arr = [12,7,19,25]
# target = 19
# for i in range(len(arr)):
#     if arr[i] == target:
#         print("Found at", i)
        
# arr = [12,7,19,25]
# target = 19
# for i in range(len(arr)):
#     if arr[i] == target:
#         print(i)

# arr = [12,7,19,25]
# target = 19
# for i in range(len(arr)):
#     if arr[i] == target:
#         print(i)


# nums = [2,7,11,15]
# target = 9
# j = 0
# for i in range(len(nums)):
#     if nums[i] + nums[j] == target:
#         print(i,j)
#         j = j +1
    # for j in range(len(nums)):
    #     if nums[i]+nums[j] == target:
    #         print(i,j)
    #         break
        
# nums = [2,7,11,15]
# target = 18
# seen = {}
# for i,x in enumerate(nums):
#     needed = target - x
#     if needed in seen:
#         print(seen[needed], i)
#     seen[x] = i
# nums = [2,7,11,15]

# s = "A man, a plan, ab canal: Panama"
# # for char in s:
#     key = "".join(char)
#     print(key)

# k = s.lower().replace(" ", "").replace(",", "").replace(":", "")
# i = 0
# j = len(k)-1
# while i < j:
#     if k[i] != k[j]:
#         print(False)
#         break
#         i = i+1
#         j = j-1
#     else:
#         print(True)
#         break

# for i in range(len(nums)):
#     # for j in range(len(nums)):
#         if nums[i]+nums[j] == target:
#             j = j + 1
#             print(i,j)

# count = {}
# count[5] = 2
# count[3] = 1
# print(count)

# s = "pwwkew"
# seen = set()
# i = 0
# for ch in s:
#     if ch in seen:
#         print(seen)
#         i = i+1
#         # break
#     else:
#         seen.add(ch)

# arr = [3, 8, 12, 5, 7, 10, 4]
# count = 0
# for num in arr:
#     if num % 2 == 0:
#         count= count+1
# print(count)

# word = "programming"
# count = {}
# for char in word:
#     if char in count:
#         count[char] = count[char] + 1
#     else:
#         count[char] = 1
# print(count[char])

#  Longest Substring Without Repeating Characters
# s = "abcabcbb"
# seen = set()

# word1 = "listen"
# word2 = "silent"
# count1 = {}
# count2 = {}
# for char in word1:
#     if char in count1:
#         count1[char] = count1[char] + 1
# print(count1)

# word = "mississippi"
# count = {}
# most_frequent = ""
# highest_count = 0
# for char in word:
#     if char in count:
#         count[char] = count[char] + 1
#     else:
#         count[char] = 1
# for char in count:
#     if count[char] > highest_count:
#         highest_count = count[char]
#         most_frequent = char
# print(most_frequent)

# s = "leetcode"
# s = list(s)
# print(s)
# s = "abciiidef"
# k = 3
# for char in s:
#     print(char)


# s = "pwwkew"
# s = "abciiidef"
# k = 3
# vowel = {'a','e','i','o','u'}
# window_count = 0
# for i in range(k):
#     if s[i] in vowel:
#         window_count += 1
# max_vowels = window_count
# for i in range(k, len(s)):
#     if s[i-k] in vowel:
#         window_count -= 1
#     if s[i] in vowel:
#         window_count += 1
#     max_vowel = max(max_vowel, window_count)

# s = "abciiidef"
# k = 3
# vowel = {'a,','e','i','o','u'}
# window_count = 0
# for i in range(k):
#     if s[i] in vowel:
#         window_count += 1
# max_vowel = window_count
# for i in range(k,len(s)):
#     if s[i-k] in vowel:
#         window_count -=1
#     if s[i] in vowel:
#         window_count += 1
#     max_vowel = max(max_vowel, window_count)


# sum = 250+250+600+600+600+600+300+300+600+600
# sum = 250+500+500+250+650+650+600+600+600+600+500+500+900+900+600+250+900+600+600+200
# print(sum)


# s = "pwwkew"
# seen = set()
# count = {}
# for char in s:
#     if char in seen:
#         break
#     else:
#         seen = seen.add(char)
#     print(seen)
# i = 0 
# j = 3
# print(s[i:j])

# s = "pwwkew"
# i = 0
# j = i+1
# while j < len(s)+1:
#     # j = j+1
#     if s[i] != s[j]:
#         j = j+1
#         i = i +1
#         print(s[i:j])
    # else:
    #     print(s[i:j])

# s = "pwwkew"
# seen = ()

# for char in s:
#     if char not in seen:
#         seen = seen.add(char)
#         print(seen)
#     elif char in seen:
#         break
        # print(len(seen))

# how i will solve 
# first take the element between i and j where i and j will be 0 
# and then l and r 
# if char in appeared again we just remove the left element 
# then print len(char)

# s = "pwwkew"
# seen = set()
# i = 0
# j = 1
# for char in s:
#     seen = seen.add(char)
#     print(seen)
    # word = s[i:j]
    # # j = j+1
    # if char not in word:
    #     j = j+1
    #     # print(word)
    # if char in word:
    #     print(word)
    #     i = i +1
    #     break

# s = "pwwkew"
# i = 0
# j = 0
# seen = set()
# max_length = 0
# while j < len(s):
#     if s[j] not in seen:
#         seen.add(s[j])
#         max_length = max(max_length, j-i+1)
#         j = j+1
#     elif s[j] in seen:
#         seen.remove(s[i])
#         i = i+1
# print(max_length)

# Longest Palindromic Substring

# s = "babad"
# i = 0
# j = 1
# seen = set()
# while j < len(s):
    # ...
# s = "babad"

# how to solve it -- first we will take it's first letter then we will add another 
# if both are same then it is also palindrom add in the pd_word if not a palindrome then
# add another check is it palindrom or not if yes add in the pd_word if not exit

# s = "babad"
# seen = set()
# i = 0 
# j = 0
# while j < len(s)-1:
#     j = j+1
#     if s[i] == s[j]:
#         seen.add(s[i])
#         # palindrom =
# print(seen)


# s = "babad"
# seen = set()
# i = 0
# j = 0
# while j < len(s)-1:
#     # if s[i] == s[j]:
#     #     palindrome = True
#     #     j = j+1
#     #     i = i+1
#     # if seen is palindrome:
#     j = j+1
#     seen = seen.add(s[j])
#     print(seen)

# s = "cbbd"
# seen = ""
# for char in s:
#     seen = seen+char
#     i = 0
#     j = len(seen)-1
#     while i < j:
#         if seen[i] != seen[j]:
#             break
#         i = i+1 
#         j = j-1
#         print(seen)

# s = "cbbd"
# i = 0
# j = len(s)
# word = s[i:j]
# print(word)

# how i will solve this question -- first i will take i and j i at 0 and j at len(s)
# and then first check that is it palindrome if not then first i will decrese the value
# of j and still it is not palindrome then i will increase the value of i 

# s = "babad"
# i = 0
# j = len(s)-1
# d_a_ = s[i:j]
# palindrom = True
# while i<j:
#     if s[i] != s[j]:
#         palindrom = False
#         break
#     i += 1
#     j -= 1
# if not palindrom:
#     d_a_ = s[i+1:j]
#     i = i+1
# elif not palindrom:
#     d_a_ = s[i:j-1]
#     j = j-1
# print(d_a_)

# s = "cbbd"
# i = 0
# j = len(s)
# d_a_ = s[i:j]
# # print(d_a_)
# palindrom = True
# while i < j:
#     if s != s[::-1]:
#         palindrom = False
#         break
#     i += 1
#     j -= 1
# if not palindrom:
#     d_a_ = s[i+1:j]
#     i = i+1
# elif not palindrom:
#     d_a_ = s[i:j+1]
#     j = j-1
# print(d_a_)

# a = ""
# b = "def"
# print(a+b)

# s = "b"
# longest = ""

# for i in range(len(s)):
#     for j in range(i + 1, len(s) + 1):
#         substring = s[i:j]

#         if substring == substring[::-1]:
#             if len(substring) > len(longest):
#                 longest = substring

# print(longest)


# s = "cbbd"
# start = 0
# max_length = 0
# for i in range(len(s)):
#     # Case 1: Odd-length palindrome
#     left = i
#     right = i
#     while left >= 0 and right < len(s) and s[left] == s[right]:
#         if right - left + 1 > max_length:
#             start = left
#             max_length = right - left + 1
#         left -= 1
#         right += 1
#     # Case 2: Even-length palindrome
#     left = i
#     right = i + 1
#     while left >= 0 and right < len(s) and s[left] == s[right]:
#         if right - left + 1 > max_length:
#             start = left
#             max_length = right - left + 1
#         left -= 1
#         right += 1
# print(s[start:start + max_length])


# //


# d = ()
# if d != d[::-1]:
#     palindrome = False

# s = "cbbd"

# start = 0
# max_length = 0

# for i in range(len(s)):
#     # Case 1: Odd-length palindrome
#     left = i
#     right = i
#     while left >= 0 and right < len(s) and s[left] == s[right]:
#         if right - left + 1 > max_length:
#             start = left
#             max_length = right - left + 1
#         left -= 1
#         right += 1
#     left = i
#     right = i + 1
#     while left >= 0 and right < len(s) and s[left] == s[right]:
#         if right - left + 1 > max_length:
#             start = left
#             max_length = right - left + 1

#         left -= 1
#         right += 1

# print(s[start:start + max_length])

# height = [1,8,6,2,5,4,8,3,7]

# Palindromic Substrings

# s = "aaa"
# palindrome = True
# count = 0
# i = 0
# for char in s:
#     count = count+1
# if s == s[::-1]:
#     palindrome = True
#     if s[i:] is palindrome:
#         count = count +1
#         i = i+1
#     print(count)

# how we gonna to solve this problem -- dheere dheere pahle i barhao till last element and then start from j and dheere j ko ghatao till the first element

# s = "aaa"
# i = 0
# j = len(s)
# seen = ""
# for char in s:
#     seen = seen + char
    
#     seen = seen + s[i:]
#     i = i+1
#     seen = seen + s[j:]
#     j = j-1
#     print(seen)

# s = "aaa"
# count = 0
# for i in range(len(s)-1):
#     for j in range(len(s)):
#         if (s[i:j]) == s[i:j][::-1]:
#             count += 1
# print(count)

# Container With Most Water

# height = [1,8,6,2,5,4,8,3,7]
# i = 0
# max_area = 0
# for i in range(len(height)):
#     for j in range(len(height)):
#         length = (i-j)
#         a = height[i]
#         b = height[j]
#         c_ht = min(a,b)
#         area = (c_ht * length)
#         if area > max_area:
#             max_area = area
# print(max_area)

# height = [1,8,6,2,5,4,8,3,7]
# i = 0
# j = len(height)-1
# max_area = 0
# while i < j:
#     a = height[i]
#     b = height[j]
#     length = j-i
#     c_ht = min(a,b)
#     area = (c_ht * length)
    
#     if area > max_area:
#         max_area = area
#     if a < b:
#         i = i+1
#     else:
#         j = j-1
# print(max_area)

        # print(length)
        # print(height[i],height[j])
# i = i+1
# j = j+1
        # c_le = (count)
    # count += 1
# c_le = len(height[a:b])
# print(c_le)
# print(a,b)

# Input: s = "leetcode", wordDict = ["leet","code"]
# Output: true
# Explanation: Return true because "leetcode" can be segmented as "leet code".

# s = "leetcode"
# wordDict = ["leet","code"]
# i = 0
# j = len(s)-1
# while i < j:
#     if s[i:] not in wordDict:
#         i = i+1
#         print(False)
#     elif s[:j] not in wordDict:
#         j = j-1
#         print(False)
#     else:
#         print(True)

# s = "leetcode"
# wordDict = ["leet","code"]
# p = ""
# i = 0
# for char in wordDict:
#     p = p+char
#     if p == s:
#         print(True)
#     if wordDict[i] in s:
#         print(True)
#     else:
#         print(False)

# s = "applepenapple", 
# wordDict = ["apple","pen"]
# for char in wordDict:
#     # if char in s:
#     #     print(True)
#     # else:
#     #     print(False)
#     if s.startswith(char) and s == s[len(char):]:
#         print(True)

# def wordBreak(s, wordDict):
#     if s == "":
#         return True
#     for word in wordDict:
#         if s.startswith(word):
#             remaining = s[len(word):]
#             if wordBreak(remaining, wordDict):
#                 return True
#     return False

# nums = [3,0,1]
# tsum = 0
# # actual_sum = 0
# n = len(nums)
# actual_sum = (n*(n+1))//2
# for num in nums:
#     tsum = tsum + num
# print(actual_sum - tsum)

# Output: [[-1,-1,2],[-1,0,1]]
# 3Sum

# nums = [-1,0,1,2,-1,-4]
# nums = sorted(nums)
# new_arr = []
# i = 0
# j = len(nums)-1
# k = len(nums)-2
# sum_t = nums[i]+nums[j]+nums[k]
# for i in range(len(nums)):
#     if sum_t > 0:
#         j -= 1
#         k -= 1
#         print(i,j,k)
#     if sum_t < 0:
#         ...

# nums = [-1,0,1,2,-1,-4]
# nums = sorted(nums)
# # print(nums)
# # [-4, -1, -1, 0, 1, 2]
# i = 0
# j = 1
# k = 2
# sum_t = nums[i]+nums[j]+nums[k]
# while i < len(nums) and j < len(nums) and i < len(nums):
#     if sum_t < 0:
#         i = i+1
#     elif sum_t == 0:
#         print(i,j,k)
#     else:
#         j -= 1
#         k -= 1


# arr = [2, 1, 5, 1, 3, 2]
# k = 3
# l = 0
# window_sum = arr[k-3] + arr[k-2] + arr[k-1]
# mx = window_sum
# for e in range(k, len(arr)):
#     window_sum = window_sum - arr[l] + arr[e]
#     l = l + 1
#     if window_sum > mx:
#         mx = window_sum
# print(mx)

# nums = [-1,0,1,2,-1,-4]
# k = 3
# l = 0
# mn = 0
# w_s = nums[k-3]+nums[k-2]+nums[k-1]
# for e in range(k, len(nums)):
#     w_s = w_s - nums[l]+nums[e]
#     l = l + 1
#     if w_s == mn:
#         print(l,e)
        
# Input: "aabbcdeff"
# Output: "c"

# a_t = "aabbcdeff"
# seen = {}
# for char in a_t:
#     if char not in seen:
#         seen  = seen.add(char)
#         # print(char)
#     else:
#         print(char)



# s = "aabbcde"
# count = {}
# for char in s:
#     if char in count:
#         count[char] = count[char] + 1
#     else:
#         count[char] = 1
#         # break
# for char in count:
#     if count[char] == 1:
#         print(char)
#         break


        # print(char)
        # ...
    # else:
        # count[char] = count[char] + 1
        # print(char)

# s = "aabcc"
# count = {}

# for char in s:
#     if char in count:
#         count[char] += 1
#     else:
#         count[char] = 1

# for char in count:
#     if count[char] == 1:
#         print(char)
#         break
# else:
#     print("No non-repeating character")


# nums = [-1, 0, 1, 2, -1, -4]
# #output  [[-1,-1,2],[-1,0,1]]
# i = 0
# j = len(nums)-1


# for num in nums:
#     sum = num + nums[i] + nums[j]
#     i = i + 1
#     j = j-1

#     if sum == 0:
#         print(nums, i, j)
#     else:
#         break
#     ...

# nums = [-1, 0, 1, 2, -1, -4]
# num1 = sorted(nums)
# i = 0
# for i in range(len(num1)):
#     if i > 0 and num1[i] == num1[i-1]:
#         continue
#     j = i +1
#     k = len(num1)-1
#     while j < k:
#         total = num1[i] + num1[j]+ num1[k]
#         if total > 0:
#             k = k-1
#         elif total < 0:
#             j = j+1
#         elif total == 0:
#             print([num1[i],num1[j],num1[k]])
#             k = k-1
#             j = j+1
            

# if i > 0 and num1[i] == num1[i-1]:
#                 continue
# while j < k and num1[j] == num1[j-1]:
#                         j += 1
#                     while j < k and num1[k] == num1[k+1]:
#                         k = k -1

# in this code we use it here to remove the duplicate 
# and we use res for the list as after return it gets out from the function 

# Input: head = [1,2,3,4]
# Output: [1,4,2,3]
# [1,5,2,4,3]

# h = [1,2,3,4,5]
# j = len(h)-1
# for i in range(1,len(h),1):
#     # while i < j:
#     h[i],h[j] = h[j], h[i]
#     print(h)


# class node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# # creating nodes
# node1 = Node(10)
# node2 = Node(20)

# # connecting nodes 
# node1.next = node2

# # traversing a linked list
# current = head
# while current != None:
#     print(current.data)
#     current = current.next

# # insert at the beginning
# new_node.next = head
# head = new_node

# # insert at the end
# current = head
# while current.next != None:
#     current = current.next
# current.next = new_node

# delete a middle node 
# node1.next = node3

# # delete the last node 
# node2.next = None

# # search 
# if current.data == target

# def insert_at_beginning(self,dat):
#     self.data = data 
#     newnode = newnode(data)
#     newnode.head = head
#     head = newnode

# # insert at the End 

# def insert_at_end(self,data):
#     new_node = Node(data)
#     if self.head == None:
#         self.head = new_node
#         return
#     current = self.head
#     while current.next != None:
#         current = current.next
#     current.next = new_node


# list1 = [1,2,4]
# list2 = [1,3,4]
# # Output: [1,1,2,3,4,4]
# if list1.val <= list2.val:
#     current.next = list1
#     list1 = list1.next


# first we chose the head from any list either list 1 or list 2


