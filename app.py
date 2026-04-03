from fastapi import FastAPI
from fastapi.responses import JSONResponse
from typing import Annotated
from pydantic import BaseModel
import pickle
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import requests
import numpy as np

#importing ml models
try:
    with open ('similarity_mat.pkl','rb') as f:
        similirity_model=pickle.load(f)
        print('model loaded similarity_matrix')
    with open ('scaled_x','rb') as f:
        scaledX_model=pickle.load(f)
        print('model loaded saled_x')
    with open ('df_sample.pkl','rb') as f:
        dfsample_model=pickle.load(f)
        print('model loaded df_samples')
except FileNotFoundError:
    print('ERROR: models  not found!')



app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   #  allows every one using for the frontend  
    allow_methods=["*"],
    allow_headers=["*"],
)

api_key="37ca3821b0b1c1c2027ad38b4979602cfs" 

def get_artist_info(artist_name:str):
    try:
        url=f"http://ws.audioscrobbler.com/2.0/?method=artist.getinfo&artist={artist_name}&api_key={api_key}&format=json"
        response=requests.get(url)
        data=response.json()

        if 'error' in data:
            return []
        tags=[tag['name'] for tag in data['artist']['tags']['tag']]
        return tags

    except:
        return []  # when error comes then automatically insert into enpty set 

def recommend_songs(song_name:str , num=10):
    search= dfsample_model[dfsample_model['track_name'].str.lower() == song_name.lower()]

    if len(search)==0:
        return None

    idx=search.index[0]

    scores=similirity_model[idx]
    sorted_idx=np.argsort(scores)[::-1]
    top_idx=sorted_idx[1 : num+1]

    result=[]
    for i in top_idx:
        result.append({
            'track_name':dfsample_model.iloc[i]['track_name'],
            'artists': dfsample_model.iloc[i]['artists'],
            'popularity': int(dfsample_model.iloc[i]['popularity']),
            'similarity':round(float(scores[i]) , 2)
        })
    return result


def get_lastfm(song_name: str, artist_name: str, num=10):
    
   
    url = f"http://ws.audioscrobbler.com/2.0/?method=artist.getsimilar&artist={artist_name}&api_key={api_key}&format=json&limit=5"
    
    response = requests.get(url)
    data = response.json()
    
    print(data)
    
    if 'similarartists' not in data:
        return []
    
    similar_artists = data['similarartists']['artist']
    
    if len(similar_artists) == 0:
        return []
    
    
    result = []
    for artist in similar_artists:
        try:
            url2 = f"http://ws.audioscrobbler.com/2.0/?method=artist.gettoptracks&artist={artist['name']}&api_key={api_key}&format=json&limit=2"
            response2 = requests.get(url2)
            data2 = response2.json()
            
            tracks = data2['toptracks']['track']
            for track in tracks:
                result.append({
                    'song': track['name'],
                    'artist': artist['name'],
                    'listeners': int(track['listeners'])
                })
        except:
            continue
    
    return result[:num]

def new_recommend(song_name:str , artist_name: str =None):

    search=dfsample_model[dfsample_model['track_name'].str.lower()==song_name.lower()]

    if len(search)>0:
        return recommend_songs(song_name) , 'dataset'
    else:
        if artist_name is None:
            return [] , 'not found'
        res= get_lastfm(song_name, artist_name)
        if len(res)==0:
            return [] , 'not found'

        return res , 'api '

@app.get('/')
def home():
    return {'msg:recommendation system from vedlefts'}


@app.get('/recommend')
def rec(song:str , artist :str = None):

    result , source = new_recommend(song, artist)

    if len(result)==0:
        return {'status':'error','message': f"song '{song}' not fount ! plz send the artist name "}

    return{'status':'success','source':source,'song':song,'recommendations':result}





   






    