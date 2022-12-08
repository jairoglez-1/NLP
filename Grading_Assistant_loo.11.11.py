# -*- coding: utf-8 -*-
"""
Spyder Editor

Running execute the grading assistant
"""

"""
Import necessary libaries
"""
import pandas as pd  #This is a package you need to learn.  It provides an array format used heavily in the field.
import re #Regular Expression.  Basic Python package for parsing.
import nltk #natural language toolkit
import math #Basic python package


import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
import pandas as pd

import weightedmedianfunc #Anabelle's implementation of my custom weighted median
import SVD_for_S #Annabelle's implementation of Full SVD

from sklearn.decomposition import TruncatedSVD #stopped using package
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
from sklearn.model_selection import train_test_split #stopped using package
from sklearn.metrics import cohen_kappa_score #gets around the falacy of accuracy

from nltk.corpus import stopwords #skips over words like the, an, and and that don't provide context
from nltk.tokenize import word_tokenize #come back to later
from nltk.stem import WordNetLemmatizer #maps words to their basic roots from their various tenses (running, ran, run, etc)

import snowballstemmer #stopped using (more basic form of the lemmatizer)

from scipy import sparse #come back to later
###############

root = tk.Tk()
root.title("Excel File Reader")

def file_Training():
   global Training
   Training = filedialog.askopenfilename(initialdir = "/", title = "Select the first excel file", filetypes = (("Excel files",".xlsx"),("all files",".*")))

def file_Test():
   global Test
   Test = filedialog.askopenfilename(initialdir = "/", title = "Select the second excel file", filetypes = (("Excel files",".xlsx"),("all files",".*")))


def read_file1():
   df1 = pd.read_excel(Training)
   return df1

def read_files2():
    df2 = pd.read_excel(Test)
    return df2


browse_file1_button = tk.Button(root, text = "Browse for first file", command = file_Training)
browse_file2_button = tk.Button(root, text = "Browse for second file", command = file_Test)

root.mainloop()



stop_words = set(stopwords.words('english')) #imports from internet stop words for English
def RemoveStopWords(arrayList): #takes stop words out of a list of words
    newList = [w for w in arrayList if not w in stop_words]
    return ' '.join(newList)


stemmer = nltk.LancasterStemmer() #ignore, stemmer not used
def StemmingWordList(arrayList):
    newList = [stemmer.stem(word) for word in arrayList]
    return ' '.join(newList)

snowball = snowballstemmer.stemmer('english') #ignore, stemmer not used
def SnowballStemmer(arrayList):
    words = snowball.stemWords(arrayList)
    return ' '.join(words)

wordNetLemmna = WordNetLemmatizer() #we did use this
def WordNetLemma(arrayList):
    newList = [wordNetLemmna.lemmatize(word) for word in arrayList]
    return ' '.join(newList)
    
print(read_files2())
print(read_file1())
#-----Import data-----#
train = read_file1() #dataframe is filled from a file
test = read_files2()#dataframe is filled from a file
corpus = pd.concat([train,test], ignore_index = True) #Glue "test" and "training", before we do our own test/train split.
Y = corpus['Score'] #review data frames
X = corpus["Essay Content"] #review data frames

train_numberOfSentences = X.apply(lambda x: len(x.split('.'))) #counts num of sentence
train_numberOfWords = X.apply(lambda x: len(x.split())) #counts num of words
content = X #rename of variable because of history of the developement of this code
content = content.apply(lambda x: re.sub('[^a-zA-Z]+', ' ', x)) #Read on regular expressions.  Be able to explain how this gets rid of non letter characters.
content = content.apply(lambda x: x.lower()) #converts all to lowercase

content = content.apply(lambda x: RemoveStopWords(word_tokenize(x))) #Remove stop words
content = content.apply(lambda x: WordNetLemma(word_tokenize(x))) #Replaces words with their lemmatization token
#content = content.apply(lambda x: SnowballStemmer(word_tokenize(x)))

dimensions = 100
neighbors = 5
#svd = TruncatedSVD(n_components=dimensions)
tfidf = TfidfVectorizer(min_df = 0.01, max_df=0.90, stop_words='english')

x_transform = tfidf.fit_transform(content) #tfidf
x_transform = sparse.hstack((x_transform, train_numberOfSentences[:,None])) #adding columns
x_transform = sparse.hstack((x_transform, train_numberOfWords[:,None]))#adding columns

x_transform = SVD_for_S.SVD(x_transform.toarray(), dimensions) #annabelle's SVD
#x_transform = svd.fit_transform(x_transform)



prediction_list = list()
"""
n = len(test_ind)
for i in range(0, n):
    build model, repeatedly, until good:
        nearestNeighbors = NearestNeighbors(n_neighbors=neighbors+1) #
        nearestNeighbors.fit(x_transform)
        test_dist, test_ind = nearestNeighbors.kneighbors(x_transform)
        loo on n-1:
          scores_list = list()
          dist_list = test_dist[i][1:]
          for j in test_ind[i][1:]:
            scores_list.append(Y[j])
          if round(weightedmedianfunc.weighted_median(scores_list,dist_list)) is good:
             pass
          ow:
             update weights 
    scores_list = list()
    dist_list = test_dist[i][1:]
    for j in test_ind[i][1:]:
        scores_list.append(Y[j])      
    prediction_list.append(round(weightedmedianfunc.weighted_median(scores_list,dist_list))) #augment to include weights from model
"""

nearestNeighbors = NearestNeighbors(n_neighbors=neighbors+1) #
nearestNeighbors.fit(x_transform)
test_dist, test_ind = nearestNeighbors.kneighbors(x_transform)
          
accuracy = cohen_kappa_score(Y, prediction_list,weights='quadratic') 
print('The accuracy of Using weighted median', accuracy)
