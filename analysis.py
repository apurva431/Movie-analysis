# analysis.py
movies = [
    {"title": "Inception", "rating": 8.8, "year":2018},
    {"title": "Dangal", "rating": 8.4, "year":2016},
    {"title": "3 idiots", "rating": 8.4, "year":2009},
    {"title": "Coco", "rating": 8.4, "year":2017},
    {"title": "Jawan", "rating": 8.7, "year":2023}
    
]

def average_rating(items):
    total =sum(m["rating"] for m in items)
    return round(total/len(items),2)
def top_movie(items):
    return max(items, key=lambda m:m["rating"])
if __name__ == "__main__":
    print("Movie Analysis Report")
    print("-----------------------")
    print("Total movies : {len(movies)}")
    print(f"Average rating : {average_rating(movies)}")
    best = top_movie(movies)
    print(f"Top movie : {best['title']} {best['rating']}")
