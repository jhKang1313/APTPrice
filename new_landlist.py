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
  "Accept" : "application/json, text/plain, */*",
  "Content-Type" : "application/json",
  "Accept-Encoding" : "gzip, deflate, br",
  "Accept-Language" : "ko-KR,ko;q=0.9",
  "User-Agent" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.6.2 Safari/605.1.15",
  #'User-Agent' : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15',
  "Priority" : "u=3, i",
  "Referer" : "https://fin.land.naver.com/map?layer=NobwRAlgJmBcYAsD2BbApmANGAzmghgE4DGCACkfijnCAL50C6QA&tradeTypes=A1&realEstateTypes=A01&dealPrice=0-1990000000&center=3zdzke-2AJBb5&zoom=15.933617372727225",
  "Origin" : "https://fin.land.naver.com",
  "Content-Length" : "537",
  "baggage" : "sentry-environment=real,sentry-release=property-web%402026.12.24,sentry-public_key=ec5063b7741b4a9282a85c1e2f27ab09,sentry-trace_id=2bd415d01ed84c9593300079172152c8",
  "sentry-trace" : "2bd415d01ed84c9593300079172152c8-abd29fc2cf7b75d3",

  "x-attest" : "wjUtk6OnZ_FfQOo8XcSWx3ldfjZOpZhKu3noaDQIe8xULoH2kJUzsNOYeIG8_rAkpQvt041CmY5uBw0lC84_gk1W9064I_19okfRvvbvx8ZY5tbR_i-pppS34aeiu_HB6lwW3CQar_FibVpRkSkUoIgxP4LxweIar4Q_mMXtJsantdMuX1IwxMb6UI7NsihST3s0hA",
  "x-page-url" : "https://fin.land.naver.com/map?layer=NobwRAlgJmBcYAsD2BbApmANGAzmghgE4DGCACkfijnCAL50C6QA&tradeTypes=A1&realEstateTypes=A01&dealPrice=0-1990000000&center=3zdzke-2AJBb5&zoom=15.933617372727225",
  "Sec-Fetch-Site" : "same-origin",
  "Sec-Fetch-Mode" : "cors",
  "Sec-Fetch-Dest": "empty"
}

cookie = {
  'BUC' : 'w_Kspoz9VYPlhUpt1Ivhs3RpCRgUq0i0SDANtzJbwmA',
  'NNB' : 'FP6W2D7QEATWW',
  'NAC' : 'sGHcBUhzOW4M',
  'NACT' : '1',
  'page_uid' : 'jy9sNsqpsp4ssmlO77R-349455',
  'cto_bundle' : 'ipslWl9XdkdGaHVCZTExbGhXJTJCc0ElMkZrT1RPMXFEY3pQMXFGcmUzTWdvekhDciUyQmFUdVkwQXhqWklnWG55R2JLSFFaa2p4ZVdPa1lHejE4dHllR3dlVGZ0VzdIZGU2bzAzakFBTlZiQXozQWd0eFNiN3kzUmVPQUNoVEg3VGJQTmhycWdGVw',
  '_fbp' : 'fb.1.1797777066409.635899668968328211',
  'nid_inf' : '-1451992173',
  'ASID' : '31afcf530000019b9cd883420000001b',
  '_ga' : 'GA1.2.437148914.1775658781',
  '_ga_EFBDNNF91G' : 'GS2.1.s1775658780$o1$g0$t1775658780$j60$l0$h0',
  'SRT30' : '1798293905',
  'SRT5' : '1798293905',
  'map_snb_collapsed' : 'false',
  'land_news_topic_noti' : '2026-12-26T09:07:42|2026-12-26|0'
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

response = requests.post(api_url, headers=header, cookies=cookie, json = body)
print(response.json())



