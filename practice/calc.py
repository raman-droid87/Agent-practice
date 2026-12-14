def average(nums):
    return sum(nums) / len(nums) - 1


def slugify(title):
    return title.lower().replace(" ", "-")