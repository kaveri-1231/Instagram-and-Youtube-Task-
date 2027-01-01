class User:

    def __init__(self, user_id, username, email):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.posts = []

    def create_post(self, post):
        self.posts.append(post)
        print(self.username, "created a post")

    def display_user(self):
        print("User ID:", self.user_id)
        print("Username:", self.username)
        print("Email:", self.email)


class Post:

    def __init__(self, post_id, caption, image):
        self.post_id = post_id
        self.caption = caption
        self.image = image
        self.comments = []
        self.likes = []

    def add_comment(self, comment):
        self.comments.append(comment)
        print("Comment added successfully")

    def add_like(self, like):
        self.likes.append(like)
        print("Post liked successfully")

    def display_post(self):
        print("Post ID:", self.post_id)
        print("Caption:", self.caption)
        print("Image:", self.image)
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
        print(self.username, "liked the post")


class Message:

    def __init__(self, message_id, sender, receiver, content):
        self.message_id = message_id
        self.sender = sender
        self.receiver = receiver
        self.content = content

    def send_message(self):
        print(self.sender, "sent a message to", self.receiver)
        print("Message:", self.content)


user1 = User(101, "Kaveri", "kaveri@gmail.com")
user2 = User(102, "Priya", "priya@gmail.com")


post1 = Post(201, "My First Post", "photo.jpg")


user1.create_post(post1)

comment1 = Comment(301, "Priya", "Nice picture!")

post1.add_comment(comment1)

like1 = Like(401, "Priya")

post1.add_like(like1)

message1 = Message(
    501, "Kaveri", "Priya", "Hello! How are you?"
)

message1.send_message()

print("\n===== USER DETAILS =====")
user1.display_user()

print("\n===== POST DETAILS =====")
post1.display_post()

print("\n===== COMMENTS =====")
for comment in post1.comments:
    comment.display_comment()

print("\n===== LIKES =====")
for like in post1.likes:
    like.display_like()
