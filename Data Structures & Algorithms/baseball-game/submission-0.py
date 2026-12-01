class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score=0
        item_array=[]
        # 5,10, score 5+5+5+10
        for ops in operations:                                      
            if ops=="+":
                if len(item_array)>=2:
                    score=score+item_array[-1]+item_array[-2] 
                    item_array.append(item_array[-1]+item_array[-2])
                elif len(item_array)>=1:
                    score=score+item_array[-1] 
                    item_array.append(item_array[-1])
            if ops=="D":
                if len(item_array)>=1:
                    score=score+2*item_array[-1]
                    item_array.append(2*item_array[-1])
            if ops=="C":
                if len(item_array)>=1:
                    score=score-item_array[-1]
                    item_array.pop()
            try:
                if int(ops):
                    score=score +int(ops)
                    item_array.append(int(ops))
            except:
                print("not an int") 
            # item_array.append(score)
        return score    
