def intersection(nums1, nums2):
    # Convert to sets to get unique elements
    set1 = set(nums1)
    set2 = set(nums2)

    # Intersection of two sets
    return list(set1 & set2)

# Get input from user and convert to list of ints
nums1 = list(map(int, input("Enter nums1 (space-separated): ").strip().split()))
nums2 = list(map(int, input("Enter nums2 (space-separated): ").strip().split()))

# Get intersection
result = intersection(nums1, nums2)

print(f"Intersection: {result}")
