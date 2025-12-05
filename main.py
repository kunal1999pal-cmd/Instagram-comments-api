# Instagram Comments Extractor using Official Meta Graph API (100% Legal & Safe)
# Best for social media analytics and marketing clients

from facebook_business.adobjects.page import Page
from facebook_business.api import FacebookAdsApi
import pandas as pd

# Client will provide these credentials
access_token = "YOUR_ACCESS_TOKEN_HERE"
page_id = "17841405822304992"  # Example public page

FacebookAdsApi.init(access_token=access_token)
page = Page(page_id)
posts = page.get_posts(limit=5)

comments_data = []
for post in posts:
    comments = post.get_comments(fields='message,from{name},created_time')
    for comment in comments:
        comments_data.append({
            "Comment": comment['message'],
            "User": comment['from']['name'],
            "Time": comment['created_time']
        })

df = pd.DataFrame(comments_data)
df.to_excel("instagram_comments.xlsx", index=False)
print("Comments successfully exported to Excel!")
