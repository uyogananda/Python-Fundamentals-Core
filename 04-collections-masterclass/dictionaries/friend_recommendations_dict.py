friends = {
    "A": {"B", "C"},
    "B": {"A", "D"},
    "C": {"A", "D"},
    "D": {"B", "C"},
    "E": set()
}

asfrnd = friends["A"]
print("A's Frnds :",asfrnd)

mostfrnds = max (friends,key=lambda user:len(friends[user]))

print("Most Frnds :",mostfrnds)

mutualfrns= friends["A"] & friends["B"]

print(f"mutual friends of A and B",mutualfrns)

nofrnds = { user for user,no_friends in friends.items()
           if len(no_friends)==0}
print("No Frnds :",nofrnds)

def recommendations(user):
    recommendations=set()

    for friend in friends[user]:
        recommendations.update(friends[friend])

    recommendations.discard(user)
    recommendations-=friends[user]
    return recommendations


for main,frnds in friends.items():
    print(f"Frnds recommondations {main} :",recommendations(main))