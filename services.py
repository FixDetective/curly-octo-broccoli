def discriminant(a, b, c):
    """
    функция для нахождения дискриминанта
    """
    return b**2 - 4 * a * c


def solution(a, b, c):
    """
    функция для нахождения корней уравнения
    """
    d = discriminant(a, b, c)
    if d < 0:
        return None
    elif d > 0:
        return (-b + d**0.5) / (2 * a), (-b - d**0.5) / (2 * a)
    else:
        return -b / (2 * a)

def vote(votes):
    unique_votes = set(votes)
    max_count_votes = 0
    max_value = None
    for vote in unique_votes:
        count_votes = votes.count(vote)
        if count_votes > max_count_votes:
            max_count_votes = count_votes
            max_value = vote
    return max_value
