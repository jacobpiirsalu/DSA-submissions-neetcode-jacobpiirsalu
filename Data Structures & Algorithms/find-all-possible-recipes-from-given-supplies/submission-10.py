class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        
        memoCanBeMade = {n:True for n in supplies}
        recipesIdx = {n:i for i,n in enumerate(recipes)}
        ret = []
        def canBeMade(item:str) -> bool:
            if item in memoCanBeMade: 
                return memoCanBeMade[item]

            memoCanBeMade[item]=False
            if item not in recipesIdx:
                return False
            
            for ig in ingredients[recipesIdx[item]]:
                if not canBeMade(ig):
                    return False
            
            memoCanBeMade[item]=True
            return True


        for r in recipes:
            if canBeMade(r):
                ret.append(r)

        return ret