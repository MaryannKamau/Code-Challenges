# count_positives_sum_negatives.py

def count_positives_sum_negatives(arr):
    
    if not arr:
        return []
    
    positives_count = 0
    negatives_sum = 0
    
    
    for num in arr:
        if num > 0:
            positives_count += 1
        elif num < 0:
            negatives_sum += num  
            
    
    return [positives_count, negatives_sum]


if __name__ == "__main__":
    test_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]
    print("Test 1 Result:", count_positives_sum_negatives(test_array)) 
    
    empty_test = []
    print("Test 2 Result:", count_positives_sum_negatives(empty_test)) 
