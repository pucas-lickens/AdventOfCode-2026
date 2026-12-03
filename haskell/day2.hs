import Data.List (sortBy)


colorValue :: Char -> Int
colorValue 'r' = 0
colorValue 'o' = 1
colorValue 'y' = 2
colorValue 'g' = 3
colorValue 'b' = 4
colorValue 'v' = 5

-- Maximal distance is putting all like colors together, and ordering those groups such that each color comes before the color it has the farthest distance from
-- since we start with red, r is weighted highest. The farthest from red if violet, so v is next, etc
-- thus r > v > b > g > y > o

-- Could probably do something tricky so we can use the same function for sorting and traversing, but simpler to define a second function
colorWeight :: Char -> Int
colorWeight 'r' = 6
colorWeight 'v' = 5
colorWeight 'b' = 4
colorWeight 'g' = 3
colorWeight 'y' = 2
colorWeight 'o' = 1

-- flip GT and LT since we want longest distance at the front
colorSort :: Char -> Char -> Ordering
colorSort x y
    | colorWeight x < colorWeight y = GT
    | colorWeight x > colorWeight y = LT
    | colorWeight x == colorWeight y = EQ


colorDistance :: Char -> Char -> Int
colorDistance x y = do
    let dist = colorValue y - colorValue x
    if dist < 1
        then dist + 6
        else dist

programDistance :: [Char] -> Int
programDistance (a : []) = 0
programDistance (x : y : rest) = (colorDistance x y) + (programDistance $ y : rest)


main = do
    let file = "input/day2Input.txt"
    input <- readFile file
    print $ programDistance $ 'r' : input
    print $ programDistance $ 'r' : (sortBy colorSort input)
