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

keyOfMaximalValue :: [(Int, Int)] -> (Int, Int)
keyOfMaximalValue [] = (0, 0)
keyOfMaximalValue ((key, value) : abc) = do let (maxKey, maxValue) = keyOfMaximalValue abc
                                            if value > maxValue
                                                then (key, value)
                                                else (maxKey, maxValue)

keyOfMinimalValue :: [(Int, Int)] -> (Int, Int)
keyOfMinimalValue ((key, value) : []) = (key, value)
keyOfMinimalValue ((key, value) : abc) = do let (minKey, minValue) = keyOfMinimalValue abc
                                            if value < minValue
                                                then (key, value)
                                                else (minKey, minValue)


mostCommon :: Map Int Int -> Int -> [Int]
mostCommon dict 0 = []
mostCommon dict x = do 
    let (maxKey, maxValue) = keyOfMaximalValue $ Map.toList dict
    maxKey : mostCommon (Map.delete maxKey dict) (x - 1)

leastCommon :: Map Int Int -> Int -> [Int]
leastCommon dict 0 = []
leastCommon dict x = do 
    let (minKey, minValue) = keyOfMinimalValue $ Map.toList dict
    minKey : leastCommon (Map.delete minKey dict) (x - 1)


main = do
    let file = "input/day1Input.txt"
    contents <- readFile file
    let nums = map readInt $ lines contents
    print $ product $ mostCommon (appearances nums) 3
    print $ product $ leastCommon (appearances nums) 3