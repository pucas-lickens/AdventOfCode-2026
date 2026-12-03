import Data.List (sortBy)
import Data.Map (Map)
import qualified Data.Map as Map

readInt :: String -> Int
readInt = read

addOne :: Int -> Int
addOne x = x + 1

appearances :: [Int] -> Map Int Int
appearances [] = Map.empty
appearances (id : abc) = do let rest = appearances abc
                            if Map.notMember id rest
                                then Map.insert id 1 rest
                                else Map.adjust addOne id rest

valueSort :: (Int, Int) -> (Int, Int) -> Ordering
valueSort (aKey, aVal) (bKey, bVal)
    | aVal > bVal = GT
    | aVal < bVal = LT
    | aVal == bVal = EQ


mostCommon :: Map Int Int -> Int -> [Int]
mostCommon dict x = map fst $ take x $ reverse $ sortBy valueSort $ Map.toList dict

leastCommon :: Map Int Int -> Int -> [Int]
leastCommon dict x = map fst $ take x $ sortBy valueSort $ Map.toList dict


main = do
    let file = "input/day1Input.txt"
    contents <- readFile file
    let nums = map readInt $ lines contents
    print $ product $ mostCommon (appearances nums) 3
    print $ product $ leastCommon (appearances nums) 3