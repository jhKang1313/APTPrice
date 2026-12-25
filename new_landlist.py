import requests as requests
from datetime import datetime as dt
import pandas as pd
from dbConn import DBConnector


NAME_FIELD = "cortarName"
totalRegion = '0000000000'
region_list_url = 'https://new.land.naver.com/api/regions/list?cortarNo={0}'
dong_list_url = 'https://new.land.naver.com/api/complexes/single-markers/2.0'
item_detail_url = 'https://new.land.naver.com/complexes/'


api_url = 'https://fin.land.naver.com/front-api/v1/complex/complexClusters'


header = {
  "Accept" : "*/*",
  "Accept-Encoding" : "gzip, deflate, br",
  "User-Agent" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15"
}

body = {
  "filter":{
    "tradeTypes":["A1"],
    "realEstateTypes":["A01"],
    "roomCount":[],
    "bathRoomCount":[],
    "optionTypes":[],
    "oneRoomShapeTypes":[],
    "moveInTypes":[],
    "dealPrice":{
      "min":0,
      "max":1990000000
      },
    "filtersExclusiveSpace":False,
    "floorTypes":[],
    "directionTypes":[],
    "hasArticlePhoto":False,
    "isAuthorizedByOwner":False,
    "parkingTypes":[],
    "entranceTypes":[],
    "hasArticle":False
  },
  "boundingBox":{
    "left":126.8747317620838,
    "right":126.890275026577,
    "top":37.51009130209704,
    "bottom":37.500367562661
  },
  "precision":15.497442796101593
  ,"userChannelType":"PC"
}

response = requests.get(api_url, headers = header, params= body)
print(response.json())



