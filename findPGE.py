class Solution:
    # Function to find the indices of previous 
    # greater element for each element in the array
    def findPGE(self, arr):
        
        n = len(arr) # size of array
        
        # To store the previous greater elements
        ans = [0] * n
        
        # Stack to get elements in LIFO fashion
        st = []
        
        # Start traversing from the front
        for i in range(n):
            
            # Get the current element
            currEle = arr[i]
            
            # Pop the elements in the stack until 
            # the stack is not empty and the top 
            # element is not the greater element
            while st and arr[st[-1]] <= currEle:
                st.pop()
            
            # If the greater element is not 
            # found, stack will be empty
            if not st:
                ans[i] = -1
                
            # Else store the answer
            else:
                ans[i] = st[-1]
            
            # Push the current index in the stack 
            st.append(i)
        
        # Return the result
        return ans
    
    # Function to find the span of stock prices for each day
    def stockSpan(self, arr, n):
        
        # Get the indices of previous greater elements
        PGE = self.findPGE(arr)
        
        # To store the answer
        ans = [0] * n
        
        # Compute the result
        for i in range(n):
            ans[i] = i - PGE[i]
        
        # Return the result
        return ans


if __name__ == "__main__":
    n = 7
    arr = [120, 100, 60, 80, 90, 110, 115]
    
    # Creating an instance of Solution class
    sol = Solution()
    
    # Function call to find the span of stock prices for each day
    ans = sol.stockSpan(arr, n)
    
    print("The span of stock prices is:", end=" ")
    for span in ans:
        print(span, end=" ")
