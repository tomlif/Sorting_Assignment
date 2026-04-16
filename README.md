# Sorting Algorithm Runtime Experiments

Student Names and id -  Tom lifshitz 209225515 , inbar ozer 206693160 


## Selected Algorithms
1. Bubble Sort
2. Merge Sort
3. Quick Sort

## Part 1: Random Arrays

![result1graph](result1.png)

This chart shows the test with totally random numbers. 

Bubble sort gets very slow as the array gets bigger. Merge sort and Quick sort are way faster. Quick sort is the fastest one here.


## Part 2: Nearly Sorted Arrays (5% Noise)

![result2graph](result2.png)

This chart shows arrays that are almost sorted, with just a little bit of mess (5% noise). 

Running times changed compared to the first test. Bubble sort is a bit faster now because the array is mostly sorted, so it stops early. Merge and Quick sort are still very fast. They handle the small noise with no problem.