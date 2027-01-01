
class User:

    def __init__(self, user_id, username, email):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.videos = []
        self.subscriptions = []

    def upload_video(self, video):
        self.videos.append(video)
        print(self.username, "uploaded a video")

    def subscribe(self, subscription):
        self.subscriptions.append(subscription)
        print(self.username, "subscribed to", subscription.channel)


class Video:

    def __init__(self, video_id, title, duration, channel):
        self.video_id = video_id
        self.title = title
        self.duration = duration
        self.channel = channel
        self.comments = []
        self.likes = []

    def add_comment(self, comment):
        self.comments.append(comment)
        print("Comment added successfully")

    def add_like(self, like):
        self.likes.append(like)
        print("Video liked successfully")

    def display_video(self):
        print("Video ID:", self.video_id)
        print("Title:", self.title)
        print("Duration:", self.duration)
        print("Channel:", self.channel)
        print("Total Likes:", len(self.likes))
        print("Total Comments:", len(self.comments))


class Comment:

    def __init__(self, comment_id, username, text):
        self.comment_id = comment_id
        self.username = username
        self.text = text

    def display_comment(self):
        print(self.username, ":", self.text)


class Like:

    def __init__(self, like_id, username):
        self.like_id = like_id
        self.username = username

    def display_like(self):
        print(self.username, "liked the video")


class Subscription:

    def __init__(self, subscription_id, subscriber, channel):
        self.subscription_id = subscription_id
        self.subscriber = subscriber
        self.channel = channel

    def display_subscription(self):
        print(self.subscriber, "subscribed to", self.channel)


user1 = User(101, "Kaveri", "kaveri@gmail.com")
user2 = User(102, "Priya", "priya@gmail.com")

video1 = Video(
    201,
    "Python OOP Tutorial",
    "15 Minutes",
    "Kaveri Tech"
)

user1.upload_video(video1)

comment1 = Comment(301, "Priya", "Very useful video!")

video1.add_comment(comment1)

like1 = Like(401, "Priya")

video1.add_like(like1)

subscription1 = Subscription(
    501,
    "Priya",
    "Kaveri Tech"
)

user2.subscribe(subscription1)

print("\n===== USER DETAILS =====")
print("User ID:", user1.user_id)
print("Username:", user1.username)
print("Email:", user1.email)

print("\n===== VIDEO DETAILS =====")
video1.display_video()

print("\n===== COMMENTS =====")
for comment in video1.comments:
    comment.display_comment()

print("\n===== LIKES =====")
for like in video1.likes:
    like.display_like()

print("\n===== SUBSCRIPTIONS =====")
subscription1.display_subscription()
