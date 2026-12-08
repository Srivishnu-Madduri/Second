class Solution:
  def __init__(self,arr:list):
    self.arr=list(arr)
  def merge(self,arr):
    n=len(arr)
    
    m=n//2
    if n==1:
      return arr
    L=arr[:m]
    R=arr[m:]
    L=self.merge(L)
    R=self.merge(R)
    l,r=0,0
    i=0
    so=[0]*n
    while l<len(L) and r<len(R):
      if L[l]<R[r]:
        so[i]=L[l]
        l+=1
      else:
        so[i]=R[r]
        r+=1
      i+=1
    while l<len(L):
      so[i]=L[l]
      l+=1
      i+=1
    while r<len(R):
      so[i]=R[r]
      r+=1
      i+=1

    return so


arr=[-5,6,0,23,54,56,32,54,22,1,111,11]
s=Solution(arr)
print(s.merge(arr))