from flask import Flask, request
from flask_restful import Resource, Api
from flasgger import Swagger

app = Flask(__name__)
api = Api(app)
swagger = Swagger(app)

movie_data = [
    {"playlist_id":1,"playlist_name":"datenight","movie_list":["The Notebook", "50 First Dates", "A Walk to Remember"]},
    {"playlist_id":2,"playlist_name":"action","movie_list":["Die Hard", "Mad Max: Fury Road", "John Wick"]},
    {"playlist_id":3,"playlist_name":"comedy","movie_list":["Superbad", "Step Brothers", "The Hangover"]}
]

class Movies(Resource):
    def get(self):
        """ 
        Get a list of all movies 
        ---
        responses:
            200:
                description: A list of movies
        """
        return movie_data, 200

    def post(self):
        """
        Create a new playlist
        ---
        parameters:
            - in: body
              name: Movie
              required: true
              schema: 
                  id: Movie
                  required:
                      - playlist_name
                      - movie_list
                  properties: 
                      playlist_name: 
                          type: string 
                          description: The name of the playlist
                      movie_list:
                          type: array
                          items:
                              type: string
                          description: List of movies
        responses:
            201:
                description: A new playlist created
            400:
                description: Bad request
        """
        new_id = movie_data[-1]['playlist_id'] + 1
        data = request.get_json()       # retrieves the JSON data from the request object
        new_movie = {'playlist_id': new_id, 'playlist_name': data['playlist_name'], 'movie_list': data['movie_list']}
        movie_data.append(new_movie)
        return new_movie, 201


# Routes 
api.add_resource(Movies, '/movies')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)