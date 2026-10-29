# 3.
# Write a function display_friends() that takes a dictionary of Instagram usernames as keys and their follower counts as values, and prints each username with their followers in the format: 'username: 2.3K followers'.




def display_friends(friends):
    for username, followers in friends.items():
        print(f"{username}: {followers / 1000:.1f}K followers")

friends = {
    "ayan_123": 2300,
    "riya_456": 1500,
    "jay_789": 4200
}

display_friends(friends)