class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        basket={}
        left=0
        max_len=0
        
        for right in range(len(fruits)):
            element=fruits[right]
            basket[element]=basket.get(element,0)+1

            while len(basket)>2:
                basket[fruits[left]]-=1

                if basket[fruits[left]]==0:
                    del basket[fruits[left]]

                left+=1
            length=right-left+1
            max_len=max(max_len,length)

        return max_len