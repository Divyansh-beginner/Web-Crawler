class Config:
    def __init__(self,mode:str,target_list:list,fetcher_no:int,processor_no:int):
        self.mode = mode
        self.target_list = target_list
        self.fetcher_no = fetcher_no
        self.processor_no = processor_no
    @classmethod
    def run(cls,mode):
        if mode.lower() == "fake":
            target_list = [
                # USERS
                {"url": "http://localhost/users", "method": "GET"},
                {"url": "http://localhost/users/12", "method": "GET"},
                {"url": "http://localhost/users/8", "method": "GET"},   # should 404
                {"url": "http://localhost/users", "method": "POST", "data": {"name": "Alice"}},
                
                # POSTS
                {"url": "http://localhost/posts", "method": "GET"},
                {"url": "http://localhost/posts", "method": "POST", "data": {"title": "My new post"}},
                
                # SEARCH
                {"url": "http://localhost/search?q=test_query", "method": "GET"},
                
                # REDIRECT (old endpoint)
                {"url": "http://localhost/old-endpoint/resource", "method": "GET"},
                
                # DOWNLOAD (binary)
                {"url": "http://localhost/download/file123", "method": "GET"},
                
                # PRIVATE (unauthorized)
                {"url": "http://localhost/private/data", "method": "GET"},
                
                # UNKNOWN endpoint
                {"url": "http://localhost/unknown/resource", "method": "GET"},
            ]
        elif mode == "real":
            target_list = [
                # --- JSON APIs (Free & Public) ---
                {"url": "https://api.github.com", "method": "GET"},
                {"url": "https://api.coindesk.com/v1/bpi/currentprice.json", "method": "GET"},
                {"url": "https://catfact.ninja/fact", "method": "GET"},
                {"url": "https://dog.ceo/api/breeds/image/random", "method": "GET"},
                {"url": "https://api.agify.io/?name=michael", "method": "GET"},
                {"url": "https://api.genderize.io/?name=sarah", "method": "GET"},
                {"url": "https://api.nationalize.io/?name=lucas", "method": "GET"},
                {"url": "https://jsonplaceholder.typicode.com/posts", "method": "GET"},
                {"url": "https://reqres.in/api/users?page=2", "method": "GET"},
                {"url": "https://randomuser.me/api/", "method": "GET"},
                {"url": "https://official-joke-api.appspot.com/jokes/random", "method": "GET"},
                {"url": "https://api.spacexdata.com/v5/launches/latest", "method": "GET"},

                # --- HTML Pages (Scraping Practice) ---
                {"url": "https://example.com", "method": "GET"},
                {"url": "https://www.wikipedia.org/", "method": "GET"},
                {"url": "https://www.python.org/", "method": "GET"},
                {"url": "https://quotes.toscrape.com/", "method": "GET"},
                {"url": "https://books.toscrape.com/", "method": "GET"},
                {"url": "https://news.ycombinator.com/", "method": "GET"},
                {"url": "https://www.bbc.com/news", "method": "GET"},
                {"url": "https://www.imdb.com/chart/top/", "method": "GET"},

                # --- XML / RSS Feeds ---
                {"url": "https://www.w3schools.com/xml/note.xml", "method": "GET"},
                {"url": "https://www.w3schools.com/xml/simple.xml", "method": "GET"},
                {"url": "https://www.nasa.gov/rss/dyn/breaking_news.rss", "method": "GET"},
                {"url": "https://feeds.bbci.co.uk/news/world/rss.xml", "method": "GET"},

                # --- CSV Endpoints ---
                {"url": "https://people.sc.fsu.edu/~jburkardt/data/csv/hw_200.csv", "method": "GET"},
                {"url": "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/iris.csv", "method": "GET"},
                {"url": "https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv", "method": "GET"},

                # --- Slow, Broken, or Error Simulation URLs ---
                {"url": "https://httpstat.us/404", "method": "GET"},
                {"url": "https://httpstat.us/500", "method": "GET"},
                {"url": "https://httpstat.us/418", "method": "GET"},
                {"url": "https://httpstat.us/200?sleep=5000", "method": "GET"},
                {"url": "https://jsonplaceholder.typicode.com/invalid_endpoint", "method": "GET"},
                {"url": "https://postman-echo.com/delay/3", "method": "GET"},

                # --- Authenticated APIs (Free keys available) ---
                {"url": "https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY", "method": "GET"},
                {"url": "https://api.openweathermap.org/data/2.5/weather?q=London&appid=demo", "method": "GET"},
                {"url": "https://newsapi.org/v2/top-headlines?country=us&apiKey=demo", "method": "GET"},
                {"url": "https://api.themoviedb.org/3/movie/popular?api_key=demo", "method": "GET"}
            ]
        return cls(mode=mode,target_list=target_list,fetcher_no =5,processor_no =3)