replace :: [a] -> Int -> a -> [a]
replace list idx new = (take idx list) ++ new : (drop (idx+1) list)

-- This is ugly and probably very ineffecient, but it's 2 in the morning
validSubstring :: [Char] -> Int -> [Char] -> Bool
validSubstring [] _ _ = True
validSubstring (a : abc) ssidx ss = if or [a == '?', ss!!ssidx == a]
    then validSubstring abc (mod (ssidx+1) (length ss)) ss
    else if ss!!ssidx == '.'
        then validSubstring abc (mod (ssidx+1) (length ss)) (replace ss ssidx a)
    else False

substringLength :: [Char] -> Int -> Int
substringLength list l = if or [(l == length list), (validSubstring list 0 (replicate l '.'))]
    then l
    else substringLength list (l+1)

getShortestSubstring :: [Char] -> Int
getShortestSubstring a = substringLength a 1

main = do
    let file = "input/day4Input.txt"
    contents <- readFile file
    print $ sum $ map getShortestSubstring (lines contents) 
    print $ getShortestSubstring $ filter (/= '\n') contents

-- recurse through the list
-- arguments: list, ssindex, ss
-- if head of list is ?, 
--      then recurse with tail, (ssidx+1)%(length ss), ss
-- else if subarray!!ssidx is .
--          then recurse with tail, (ssidx+1)%(length ss), (replace ss ssidx head)
--      else if subarray!!ssidx is head
--              then recurse with tail, (ssidx+1)%(length ss), ss
--           else False