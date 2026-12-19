import requests

def get_info_by_id(movie_id):
    
    url = f"https://moviesapi.ir/api/v1/movies/{movie_id}"
    
    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        return "Error"
    
    
    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        
        title = response.get("title")
        year = response.get("year")
        director = response.get("director")
        country = response.get("country")
        imdb = response.get("imdb_rating")

        return title, year, director, country, imdb
    
#================================================
    
def get_info_by_name(name):
    url = f"https://moviesapi.ir/api/v1/movies"
    
    new_params = {
        'q' : name, 
    }

    try:
        response = requests.get(url, params=new_params, timeout=10)
    except requests.exceptions.RequestException:
        return "Error"
        
    
    if response.status_code != 200:
        return "Error"
    
    response = response.json()
    movie_data=[]
    
    for movie in response["data"]:
        mydict = {
            "id" : movie.get("id"),
            "title" : movie.get("title"),
            "year" : movie.get("year"), 
            "imdb" : movie.get("imdb_rating"),
            "genres" : movie.get("genres")
        }
        
        movie_data.append(mydict)
        
    return movie_data    
#================================================
def get_movie_list(page=1):
    movie_data = []
    url = f"https://moviesapi.ir/api/v1/movies" 
    params = {
        "page" : page
    }
    
    try:
        response = requests.get(url, params=params)
    except requests.exceptions.RequestException:
        return "Error"
    
        
    if response.status_code != 200:
        return "Error"
    
    else:  
        response = response.json()
        print(response)
        print("Number of movies: ", len(response["data"]))
        print("Movies: ", response["data"])
        
        
        for data in response["data"]:
            title = data["title"]
            year = data["year"]
            country = data["country"]
            genres = data["genres"]
            imdb = data["imdb_rating"]
            
            mydict = {"title" : title, 
                      "year" : year, 
                      "country" : country, 
                      "genres" : genres,
                      "imdb" : imdb 
            }    
            movie_data.append(mydict)
            #print(f"title : {title}, year : {year}, country : {country}, genres : {genres}")
            #print("*" * 20)  
              
        return movie_data
    
    
if __name__ == "__main__":
    #movie_id = input("Enter movie id: ")
    #result = get_info_by_id(movie_id)
    #print(f"result: {result}")
    #movie_name = input("Enter movie name: ")
    #result = get_info_by_name(movie_name)
    #print(f"result: {result}")   
    page = input("enter page:")
    result = get_movie_list(page)
