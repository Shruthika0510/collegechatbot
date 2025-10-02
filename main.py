from flask import Flask
from flask import Flask, render_template, Response, redirect, request, session, abort, url_for
import os
import base64
from PIL import Image
from datetime import datetime
from datetime import date
import datetime
import random
from random import seed
from random import randint

import cv2
import PIL.Image
from PIL import Image
from flask import send_file
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import csv
import threading
import time
import shutil
import hashlib
import urllib.request
import urllib.parse
from urllib.request import urlopen
import webbrowser
import json
import mysql.connector

import re
import gensim
from gensim.parsing.preprocessing import remove_stopwords, STOPWORDS
from gensim.parsing.porter import PorterStemmer
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from wordcloud import WordCloud
#from spacy.lang.es import Spanish
#nlp = Spanish()

import pyttsx3
###########
stemmer = PorterStemmer()
   
from wordcloud import STOPWORDS
STOPWORDS.update(['rt', 'mkr', 'didn', 'bc', 'n', 'm',
                  'im', 'll', 'y', 've', 'u', 'ur', 'don',
                  'p', 't', 's', 'aren', 'kp', 'o', 'kat',
                  'de', 're', 'amp', 'will'])

###########

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  passwd="",
  charset="utf8",
  database="chatbot_college"
)


app = Flask(__name__)
##session key
app.secret_key = 'abcdef'
UPLOAD_FOLDER = 'static/upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
#####

@app.route('/',methods=['POST','GET'])
def index():
    msg=""


    return render_template('web/index.html',msg=msg)

@app.route('/login',methods=['POST','GET'])
def login():
    cnt=0
    act=""
    msg=""
    if request.method == 'POST':
       
        username1 = request.form['uname']
        password1 = request.form['pass']
        mycursor = mydb.cursor()
        mycursor.execute("SELECT count(*) FROM cc_admin where username=%s && password=%s",(username1,password1))
        myresult = mycursor.fetchone()[0]
        if myresult>0:
            session['username'] = username1
            #result=" Your Logged in sucessfully**"
            return redirect(url_for('admin'))
        else:
            msg="You are logged in fail!!!"
       

    return render_template('web/login.html',msg=msg,act=act)

@app.route('/login_user',methods=['POST','GET'])
def login_user():
    cnt=0
    act=""
    msg=""
    if request.method == 'POST':
       
        username1 = request.form['uname']
        password1 = request.form['pass']
        mycursor = mydb.cursor()
        mycursor.execute("SELECT count(*) FROM cc_register where uname=%s && pass=%s",(username1,password1))
        myresult = mycursor.fetchone()[0]
        if myresult>0:
            session['username'] = username1
            #result=" Your Logged in sucessfully**"
            return redirect(url_for('bot'))
        else:
            msg="You are logged in fail!!!"
       

    return render_template('web/login_user.html',msg=msg,act=act)

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    msg=""

    data=[]
    mess=""
    act=request.args.get("act")
    mycursor = mydb.cursor()
   
   
    if request.method == 'POST':
       
        category = request.form['category']
        course = request.form['course']
       

       
        mycursor.execute("SELECT max(id)+1 FROM cc_course")        
        maxid = mycursor.fetchone()[0]
        if maxid is None:
            maxid=1
        uid=str(maxid)
        sql = "INSERT INTO cc_course(id,course,category) VALUES (%s, %s, %s)"
        val = (maxid,course,category)
       
        mycursor.execute(sql, val)
        mydb.commit()
        msg="success"
       
           
    mycursor.execute("SELECT * FROM cc_course where category!='course'")        
    data = mycursor.fetchall()

    if act=="del":
        did=request.args.get("did")
        mycursor.execute("delete from cc_course where id=%s",(did,))
        mydb.commit()
        return redirect(url_for('admin'))

    return render_template('web/admin.html',msg=msg,data=data,act=act)


#NLP
def lower(text):
    return text.lower()

def remove_specChar(text):
    return re.sub("#[A-Za-z0-9_]+", ' ', text)

def remove_link(text):
    return re.sub('@\S+|https?:\S+|http?:\S|[^A-Za-z0-9]+', ' ', text)

def remove_stopwords(text):
    return " ".join([word for word in
                     str(text).split() if word not in STOPWORDS])

def stemming(text):
    return " ".join([stemmer.stem(word) for word in text.split()])

def stem_s(word):
    ww=word.split(" ")
    wd=[]
   
    for wr in ww:
        w1=len(wr)-1
        w2=len(wr)
        wrr=wr[w1:w2]
        if wrr == 's':
            wd.append(wr[:-1])
        else:
            wd.append(wr)
    res=" ".join(wd)
    return res
#def lemmatizer_words(text):
#    return " ".join([lematizer.lemmatize(word) for word in text.split()])

def cleanTxt(text):
    text = lower(text)
    text = remove_specChar(text)
    text = remove_link(text)
    text = remove_stopwords(text)
    #text = stemming(text)
    text = stem_s(text)
   
    return text


def generate_token(query):
    q4=[]
    query1=""
    q1=query.split(" ")
    for q11 in q1:
        q2=q11.split(".")
        q3="".join(q2)
        q4.append(q3)
    query1=" ".join(q4)
       
    text=cleanTxt(query1)
    stop_words = ['i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves','The', 'you', "you're", "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't",',','.','I','\'','-','/']
    ##Tokenize

   
    #doc = nlp(text)
    text_tokens=text.split(" ")
    #text_tokens = [token.text for token in doc]
    #text_tokens=tokenize_by_word(text)
    #text_tokens =word_tokenize(text)
    tokens_without_sw = [word for word in text_tokens if not word in stop_words]
    return tokens_without_sw

class TFIDF(object):

    def __init__(self, stopwords=None, max_font_size=100, word_regexp=None,
                 collocations=False):
        self.stopwords = stopwords if stopwords is not None else STOPWORDS
        self.max_font_size = max_font_size
        self.word_regexp = word_regexp if word_regexp is not None else r"\w[\w']+"
        self.collocations = collocations

    def score_documents(self, documents, dates, date_format='%Y-%m-%d',
                        time_unit='month'):

        # Aggregate documents according to time_unit
        aggr_dates = [self.extract_date(d, time_unit) for d in dates]
        aggr_docs = {}
        for i, doc in enumerate(documents):
            dt = aggr_dates[i]
            if dt not in aggr_docs:
                aggr_docs[dt] = []
            aggr_docs[dt].append(doc)
        time_docs = {k: ' '.join(v) for k,v in aggr_docs.items()}

        doc_tokens = {k: self.process_text(v) for k,v in time_docs.items()}
        doc_freqs = {k: self.calculate_word_frequencies(v) for k,v in doc_tokens.items()}

        # Calculate n_i- number of documents a term appears in
        n_i = {}
        for k, v in doc_freqs.items():
            for word, freq in v.items():
                if word not in n_i:
                    n_i[word] = 1
                else:
                    n_i[word] += 1
        return self.generate_from_frequencies(doc_freqs, n_i, aggr_dates)

    def process_text(self, document):
       
        word_def = self.word_regexp
        url_def = r"(https?:\/\/(?:www\.|(?!www))[a-zA-Z0-9][a-zA-Z0-9-]+[a-zA-Z0-9]\.[^\s]{2,}|www\.[a-zA-Z0-9][a-zA-Z0-9-]+[a-zA-Z0-9]\.[^\s]{2,}|https?:\/\/(?:www\.|(?!www))[a-zA-Z0-9]\.[^\s]{2,}|www\.[a-zA-Z0-9]\.[^\s]{2,})"
        twitter_def = r"(?<=^|(?<=[^a-zA-Z0-9-_\.]))@([A-Za-z]+[A-Za-z0-9-_]+)"
        phone_def = r"(?:(?:\+?1\s*(?:[.-]\s*)?)?(?:\(\s*([2-9]1[02-9]|[2-9][02-8]1|[2-9][02-8][02-9])\s*\)|([2-9]1[02-9]|[2-9][02-8]1|[2-9][02-8][02-9]))\s*(?:[.-]\s*)?)?([2-9]1[02-9]|[2-9][02-9]1|[2-9][02-9]{2})\s*(?:[.-]\s*)?([0-9]{4})(?:\s*(?:#|x\.?|ext\.?|extension)\s*(\d+))?"
        email_def = r"(?:[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*|\"(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21\x23-\x5b\x5d-\x7f]|\\[\x01-\x09\x0b\x0c\x0e-\x7f])*\")@(?:(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?|\[(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?|[a-z0-9-]*[a-z0-9]:(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21-\x5a\x53-\x7f]|\\[\x01-\x09\x0b\x0c\x0e-\x7f])+)\])"

        document = re.sub(url_def, '', document)
        document = re.sub(twitter_def, '', document)
        document = re.sub(phone_def, '', document)
        document = re.sub(email_def, '', document)

        stopwords = set([w.lower() for w in STOPWORDS])

        words = re.findall(word_def, document, 0)
        words = [w.lower() for w in words if w.lower() not in stopwords]
        words = [w[:2] if w.endswith("'s") else w for w in words]
        words = [w for w in words if not w.isdigit()]
        if sys.version_info < (3, 0):
            words = [pattern.en.singularize(w) for w in words]
        if self.collocations:
            words = zip(words, words[1:])
        return words

    def calculate_word_frequencies(self, tokens):
        """ Counts occurances of tokens in list of tokens.

        Parameters
        ----------
        tokens : list
            List of strings (tokens) to tabulate

        Returns
        -------
        Dictionary of tokens with corresponding counts
        """
        return dict(Counter(tokens))

    def generate_from_frequencies(self, document_frequencies,
                                  collection_frequencies, dates,
                                  date_format='%Y-%m-%d', date_unit='month'):
        def max_dict_value(d):
            """ Returns the max value v in a dict = {k: v}."""
            return max([v for k,v in d.items()])

        documents_scores = {}

        N = len(document_frequencies.keys())
        for k,v in document_frequencies.items():
            document_scores = dict()
            for token in v:
                f_w_t = v[token]
                if_w = 1 + \
                    math.log( N / (float(collection_frequencies[token]) + 1))
                s = math.pow(f_w_t, 0.5) * if_w
                document_scores[token] = s

            # Normalize scores to [0, 1]
            score_max = max_dict_value(document_scores)
            document_scores = {k: v / float(score_max) for k,v in \
                               document_scores.items()}
            documents_scores[k] = document_scores

        return documents_scores

    def visualize(self, document_scores, path='visualize.html'):
       
        def render(template_path, context):
            path, filename = os.path.split(template_path)
            return jinja2.Environment(loader=jinja2.FileSystemLoader(path or
                './')).get_template(filename).render(context)

        score_font_sizes = self.generate_font_sizes(document_scores)

        context = {'score_font_sizes': score_font_sizes}
        result = render('template.html', context)

        with open(path, 'w+') as f:
            f.write(result)

        print('Visualization rendered at %s\n' % path)


    def __normalize_corpus(self, d):
        stop_words = nltk.corpus.stopwords.words('english')
        d = re.sub(r'[^a-zA-Z0-9\s]', '', d, re.I|re.A)
        d = d.lower().strip()
        tks = nltk.word_tokenize(d)
        f_tks = [t for t in tks if t not in stop_words]
        return ' '.join(f_tks)

    def preprocessing_text(self):
        n_c = np.vectorize(self.__normalize_corpus)
        self.norm_corpus = n_c(self.corpus)

    def tf(self):
        words_array = [doc.split() for doc in self.norm_corpus]
        words = list(set([word for words in words_array for word in words]))
        features_dict = {w:0 for w in words}
        tf = []
        for doc in self.norm_corpus:
            bowf_doc = Counter(doc.split())
            all_f = Counter(features_dict)
            bowf_doc.update(all_f)
            tf.append(bowf_doc)
        return pd.DataFrame(tf)

    def df(self, tf):
        features_names = list(tf.columns)
        df = np.diff(sp.csc_matrix(tf, copy=True).indptr)
        df = 1 + df
        return df
       
    def idf(self, df):
        N = 1 + len(self.norm_corpus)
        idf = (1.0 + np.log(float(N) / df))
        idf_d = sp.spdiags(idf, diags= 0, m=len(df), n= len(df)).todense()      
        return idf, idf_d

    def tfidf(self, tf, idf):        
        tf = np.array(tf, dtype='float64')
        tfidf = tf * idf
        norms = norm(tfidf , axis=1)
        return (tfidf / norms[:,None])


@app.route('/add_query', methods=['GET', 'POST'])
def add_query():
    msg=""
    data=[]
    if request.method == 'POST':
       
        user_query = request.form['user_query']

        #d=cleanTxt(user_query)
        #print(d)
        data=generate_token(user_query)
        msg="ok"

    return render_template('add_query.html',msg=msg,data=data)

@app.route('/add_course', methods=['GET', 'POST'])
def add_course():
    msg=""
    data=[]
    mess=""
    act=request.args.get("act")
    mycursor = mydb.cursor()
   
   
    if request.method == 'POST':
       
        level = request.form['level']
        course = request.form['course']
        fees = request.form['fees']

       
        mycursor.execute("SELECT max(id)+1 FROM cc_course")        
        maxid = mycursor.fetchone()[0]
        if maxid is None:
            maxid=1
        uid=str(maxid)
        sql = "INSERT INTO cc_course(id,level, course,fees,category) VALUES (%s,%s, %s, %s,%s)"
        val = (maxid, level, course,fees,'course')
       
        mycursor.execute(sql, val)
        mydb.commit()
        msg="success"
       
           
    mycursor.execute("SELECT * FROM cc_course where category='course'")        
    data = mycursor.fetchall()

    if act=="del":
        did=request.args.get("did")
        mycursor.execute("delete from cc_course where id=%s",(did,))
        mydb.commit()
        return redirect(url_for('add_course'))

    return render_template('web/add_course.html',msg=msg,data=data,act=act)

@app.route('/edit_course', methods=['GET', 'POST'])
def edit_course():
    msg=""
    data=[]
    mess=""
    cid=request.args.get("cid")
    mycursor = mydb.cursor()
   
   
    if request.method == 'POST':
        course = request.form['course']
        fees = request.form['fees']
        user_query = request.form['user_query']

        t1=generate_token(user_query)
        tkn=",".join(t1)

        mycursor.execute("update cc_course set course=%s,fees=%s,user_query=%s,tokens=%s where id=%s",(course,fees,user_query,tkn,cid))
        mydb.commit()
        msg="success"
       
           
    mycursor.execute("SELECT * FROM cc_course where category='course' && id=%s",(cid,))        
    data = mycursor.fetchone()

    return render_template('web/edit_course.html',msg=msg,data=data,cid=cid)

@app.route('/edit', methods=['GET', 'POST'])
def edit():
    msg=""
    data=[]
    mess=""
    cid=request.args.get("cid")
    mycursor = mydb.cursor()
   
   
    if request.method == 'POST':
        course = request.form['course']
        user_query = request.form['user_query']

        t1=generate_token(user_query)
        tkn=",".join(t1)

        mycursor.execute("update cc_course set course=%s,user_query=%s,tokens=%s where id=%s",(course,user_query,tkn,cid))
        mydb.commit()
        msg="success"
       
           
    mycursor.execute("SELECT * FROM cc_course where id=%s",(cid,))        
    data = mycursor.fetchone()

    return render_template('web/edit.html',msg=msg,data=data,cid=cid)

@app.route('/view_user', methods=['GET', 'POST'])
def view_user():
    value=[]
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM cc_register")
    data = mycursor.fetchall()

   
    return render_template('view_user.html', data=data)



@app.route('/register',methods=['POST','GET'])
def register():
    msg=""
    act=""
    mycursor = mydb.cursor()
    name=""
    mobile=""
    mess=""
    uid=""

    now = datetime.datetime.now()
    rdate=now.strftime("%d-%m-%Y")
       
    if request.method=='POST':
       
        uname=request.form['uname']
        name=request.form['name']    
        mobile=request.form['mobile']
        email=request.form['email']
        location=request.form['location']
        pass1=request.form['pass']

       
        now = datetime.datetime.now()
        rdate=now.strftime("%d-%m-%Y")
        mycursor = mydb.cursor()

        mycursor.execute("SELECT count(*) FROM cc_register where uname=%s",(uname, ))
        cnt = mycursor.fetchone()[0]
        if cnt==0:
            mycursor.execute("SELECT max(id)+1 FROM cc_register")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
           
            uid=str(maxid)
            sql = "INSERT INTO cc_register(id, name, mobile, email, location,uname, pass,create_date) VALUES (%s, %s, %s, %s, %s, %s, %s,%s)"
            val = (maxid, name, mobile, email, location, uname, pass1,rdate)
            msg="success"
            mycursor.execute(sql, val)
            mydb.commit()            
            print(mycursor.rowcount, "record inserted.")
           
        else:
            msg="fail"
           
    return render_template('web/register.html',msg=msg,mobile=mobile,name=name,mess=mess,uid=uid)

def speak(audio):
    engine = pyttsx3.init()
    engine.say(audio)
    engine.runAndWait()
@app.route('/bot', methods=['GET', 'POST'])
def bot():
    msg=""
    output=""
    uname=""
    mm=""
    s=""
    xn=0
    if 'username' in session:
        uname = session['username']

    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM cc_register where uname=%s",(uname,))
    data = mycursor.fetchone()
    cnt=0

           
    if request.method=='POST':
        msg_input=request.form['msg_input']
       
        text=msg_input
       
        #msg_input=data
        #####################
        getdata=generate_token(msg_input)
        n=len(getdata)
        qr=[]
        qn=0
        cat=""
        for val in getdata:
            mycursor.execute("SELECT count(*) FROM cc_course where tokens like '%"+val+"%'")
            ds = mycursor.fetchone()[0]
            if ds>0:
                mycursor.execute("SELECT * FROM cc_course where tokens like '%"+val+"%'")
                ds1 = mycursor.fetchall()
                wrd=[]
                wx=0
                for ds11 in ds1:
                    wrd=ds11[5].split(",")
                    for wrd1 in wrd:
                        if wrd1==val:
                            cat=ds11[6]
                            wx+=1
                if wx>0:
                    qn+=1
                    qr1='%'+val+'%'
                    qr2=" tokens like '"+qr1+"'"
                    qr.append(qr2)

        if qn>0:
            qrr=' and '.join(qr)
            print(qrr)
            print("SELECT * FROM cc_course where  "+qrr+"")
            mycursor.execute("SELECT * FROM cc_course where "+qrr+"")
            qdata = mycursor.fetchall()
            ot=""
            for qd in qdata:
                cnt+=1
                if cat=="course":
                    ot+=qd[1]+" ,Fees: "+str(qd[3])+"<br>"
                else:
                    ot+=qd[1]+"<br>"
            output=ot

        else:
            if msg_input=="":
                output="How can i help you?"
            elif msg_input=="hi" or msg_input=="hello" or msg_input=="hey":
                output="Hi there, How can i help?"
            elif msg_input=="bye" or msg_input=="thanks" or msg_input=="thank you" or msg_input=="goodbye" or msg_input=="good bye" or msg_input=="see you later":
                output="Good bye! Come back soon!"
            else:
                output="Sorry, No Results Found!"

        #speak(output)
        return json.dumps(output)


    return render_template('bot.html', msg=msg,output=output,data=data)  

#BERT
def BERT():
    super(BERTLM, self).__init__()
    self.vocab = vocab
    self.embed_dim =embed_dim
    self.tok_embed = Embedding(self.vocab.size, embed_dim, self.vocab.padding_idx)
    self.pos_embed = LearnedPositionalEmbedding(embed_dim, device=local_rank)
    self.seg_embed = Embedding(2, embed_dim, None)

    self.out_proj_bias = nn.Parameter(torch.Tensor(self.vocab.size))

    self.layers = nn.ModuleList()
    for i in range(layers):
        self.layers.append(TransformerLayer(embed_dim, ff_embed_dim, num_heads, dropout))
    self.emb_layer_norm = LayerNorm(embed_dim)
    self.one_more = nn.Linear(embed_dim, embed_dim)
    self.one_more_layer_norm = LayerNorm(embed_dim)
    self.one_more_nxt_snt = nn.Linear(embed_dim, embed_dim)
    self.nxt_snt_pred = nn.Linear(embed_dim, 1)
    self.dropout = dropout
    self.device = local_rank

    if approx == "none":
        self.approx = None
    elif approx == "adaptive":
        self.approx = nn.AdaptiveLogSoftmaxWithLoss(self.embed_dim, self.vocab.size, [10000, 20000, 200000])
    else:
        raise NotImplementedError("%s has not been implemented"%approx)
    self.reset_parameters()

def reset_parameters(self):
    nn.init.constant_(self.out_proj_bias, 0.)
    nn.init.constant_(self.nxt_snt_pred.bias, 0.)
    nn.init.constant_(self.one_more.bias, 0.)
    nn.init.constant_(self.one_more_nxt_snt.bias, 0.)
    nn.init.normal_(self.nxt_snt_pred.weight, std=0.02)
    nn.init.normal_(self.one_more.weight, std=0.02)
    nn.init.normal_(self.one_more_nxt_snt.weight, std=0.02)

def work(self, inp, seg=None, layers=None):
   
    if layers is not None:
        tot_layers = len(self.layers)
        for x in layers:
            if not (-tot_layers <= x < tot_layers):
                raise ValueError('layer %d out of range '%x)
        layers = [ (x+tot_layers if x <0 else x) for x in layers]
        max_layer_id = max(layers)
   
    seq_len, bsz = inp.size()
    if seg is None:
        seg = torch.zeros_like(inp)
    x = self.tok_embed(inp) + self.seg_embed(seg) + self.pos_embed(inp)
    x = self.emb_layer_norm(x)
    x = F.dropout(x, p=self.dropout, training=self.training)
    padding_mask = torch.eq(inp, self.vocab.padding_idx)
    if not padding_mask.any():
        padding_mask = None
   
    xs = []
    for layer_id, layer in enumerate(self.layers):
        x, _ ,_ = layer(x, self_padding_mask=padding_mask)
        xs.append(x)
        if layers is not None and layer_id >= max_layer_id:
            break
   
    if layers is not None:
        x = torch.stack([xs[i] for i in layers])
        z = torch.tanh(self.one_more_nxt_snt(x[:,0,:,:]))
    else:
        z = torch.tanh(self.one_more_nxt_snt(x[0]))
    return x, z

def forward(self, truth, inp, seg, msk, nxt_snt_flag):
    seq_len, bsz = inp.size()
    x = self.tok_embed(inp) + self.seg_embed(seg) + self.pos_embed(inp)
    x = self.emb_layer_norm(x)
    x = F.dropout(x, p=self.dropout, training=self.training)
    padding_mask = torch.eq(truth, self.vocab.padding_idx)
    if not padding_mask.any():
        padding_mask = None
    for layer in self.layers:
        x, _ ,_ = layer(x, self_padding_mask=padding_mask)

    masked_x = x.masked_select(msk.unsqueeze(-1))
    masked_x = masked_x.view(-1, self.embed_dim)
    gold = truth.masked_select(msk)
   
    y = self.one_more_layer_norm(gelu(self.one_more(masked_x)))
    out_proj_weight = self.tok_embed.weight

    if self.approx is None:
        log_probs = torch.log_softmax(F.linear(y, out_proj_weight, self.out_proj_bias), -1)
    else:
        log_probs = self.approx.log_prob(y)

    loss = F.nll_loss(log_probs, gold, reduction='mean')

    z = torch.tanh(self.one_more_nxt_snt(x[0]))
    nxt_snt_pred = torch.sigmoid(self.nxt_snt_pred(z).squeeze(1))
    nxt_snt_acc = torch.eq(torch.gt(nxt_snt_pred, 0.5), nxt_snt_flag).float().sum().item()
    nxt_snt_loss = F.binary_cross_entropy(nxt_snt_pred, nxt_snt_flag.float(), reduction='mean')
   
    tot_loss = loss + nxt_snt_loss
   
    _, pred = log_probs.max(-1)
    tot_tokens = msk.float().sum().item()
    acc = torch.eq(pred, gold).float().sum().item()
   
    return (pred, gold), tot_loss, acc, tot_tokens, nxt_snt_acc, bsz
##########################

   
@app.route('/sign')
def sign():
    return render_template('sign.html')

@app.route('/signUpUser', methods=['POST'])
def signUpUser():
    user =  request.form['username'];
    password = request.form['password'];

    print(password)
    return json.dumps({'status':'OK','user':user,'pass':password});


@app.route('/view_data', methods=['GET', 'POST'])
def view_data():
    msg=request.args.get("msg")
    act=request.args.get("act")
    url=""
    mycursor = mydb.cursor()

    mycursor.execute("SELECT * FROM cc_data")
    data = mycursor.fetchall()  

    if request.method=='POST':
        input1=request.form['input']
        output=request.form['output']
        link=request.form['link']

        if link is None:
            url=""
        else:
            url=' <a href='+link+' target="_blank">Click Here</a>'

        output+=url
       
        mycursor.execute("SELECT max(id)+1 FROM cc_data")
        maxid = mycursor.fetchone()[0]
        if maxid is None:
            maxid=1

        sql = "INSERT INTO cc_data(id,input,output) VALUES (%s,%s,%s)"
        val = (maxid,input1,output)
        mycursor.execute(sql, val)
        mydb.commit()

       
        print(mycursor.rowcount, "Added Success")
       
        return redirect(url_for('view_data',msg='success'))
        #if cursor.rowcount==1:
        #    return redirect(url_for('index',act='1'))

    if act=="del":
        did=request.args.get("did")
        mycursor.execute("delete from cc_data where id=%s",(did,))
        mydb.commit()
        return redirect(url_for('view_data'))
   
   
    return render_template('view_data.html',msg=msg,act=act,data=data)

@app.route('/down', methods=['GET', 'POST'])
def down():
    fn = request.args.get('fname')
    path="static/upload/"+fn
    return send_file(path, as_attachment=True)

@app.route('/logout')
def logout():
    # remove the username from the session if it is there
    session.pop('username', None)
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.secret_key = os.urandom(12)
    app.run(debug=True,host='0.0.0.0', port=5000)


