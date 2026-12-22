import json

ANSWERS = {  # id: letter
    "2005-12B-1": "A",
    "2012-10A-2": "E",
    "2018-10A-3": "E",
    "2018-10B-4": "B",
    "2021Fall-12A-5": "B",
    "2005-10B-6": "B",
    "2009-10A-7": "C",
    "2021-10A-8": "E",
    "2021-12B-9": "D",
    "2019-12B-10": "E",
    "2015-10B-11": "B",
    "2020-10B-12": "D",
    "2019-12A-13": "E",
    "2024-10B-14": "B",
    "2025-12B-15": "D",
    "2025-12A-16": "D",
    "2017-12A-17": "D",
    "2025-10A-18": "B",
    "2025-12A-19": "E",
    "2020-12B-20": "D",
    "2016-10A-21": "D",
    "2009-12A-22": "E",
    "2002-10A-23": "D",
    "2021-12A-24": "D",
    "2004-12A-25": "E"

}

HINTS = {  # id: your own one or two sentence hint
    "2005-12B-1": "Find what one candy bar costs and what one sells for, then compare.",
    "2002-10A-23": "E is the same distance from B and C, so it sits directly above the midpoint of BC, which is also the midpoint of AD. Find how high E is above the line, then write the perimeter of AED in terms of AB.",
    "2004-12A-25": "Turn the repeating base-n number into a fraction first. Then try writing the numerator in terms of n+1 and see what cancels when you multiply the terms together.",
    "2005-10B-6": "Work out how many A's she needs in total for 80% of 50 quizzes, then subtract the ones she already has.",
    "2009-10A-7": "40% less than the whole-milk amount means the 2% is 60% of it. Call the whole-milk percentage w and write that as an equation.",
}
SOLUTIONS = {  # id: short solution in your own words
    "2005-12B-1": "Each bar costs 2/5 of a dollar and sells for 1/2 of a dollar, so each bar earns 1/10 of a dollar. For 1000 bars the profit is 100 dollars, which is choice A.",
    "2002-10A-23": "Let AB = CD = x. Triangle BEC has perimeter 10 + 10 + 12 = 32, so AED has perimeter 64. E is above the midpoint of BC, which is also the midpoint of AD, and its height is sqrt(10^2 - 6^2) = 8. So AE = DE = sqrt((x+6)^2 + 64) and AD = 2x + 12. The perimeter gives 2x + 12 + 2*sqrt((x+6)^2 + 64) = 64, so sqrt((x+6)^2 + 64) = 26 - x. Squaring gives 12x + 100 = 676 - 52x, so x = 9, choice D.",
    "2004-12A-25": "In base n, 0.133 repeating equals (n^2 + 3n + 3)/(n^3 - 1). Let f(n) = n^2 + n + 1. Then n^2 + 3n + 3 = f(n+1) and n^3 - 1 = (n-1)f(n), so a_n = f(n+1)/((n-1)f(n)). Multiplying from n = 4 to 99, the f terms telescope to f(100)/f(4) = 10101/21 = 481, and the factors 1/(n-1) give 1/(3*4*...*98) = 2/98!. The product is 962/98!. Since 98 does not divide 962, n cannot be smaller, so m = 962, choice E.",
    "2005-10B-6": "80% of 50 quizzes is 40 A's. She already has 22, so she needs 18 more A's from the 20 remaining quizzes. That leaves room for at most 20 - 18 = 2 quizzes below an A, choice B.",
    "2009-10A-7": "Let w be the fat percentage of whole milk. Milk that has 40% less fat has 60% of w, so 0.6w = 2. Then w = 2/0.6 = 10/3, choice C.",
}

