from flask import Flask, request, jsonify
import pickle
from nltk.stem.porter import PorterStemmer
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.corpus import stopwords

app = Flask(__name__)
port_stem = PorterStemmer()

# Load the model and vectorizer
l_model = pickle.load(open('LogisticRegressionModel.pkl','rb'))
d_model = pickle.load(open('DecissionTreeModel.pkl','rb'))
r_model = pickle.load(open('RandomForestModel.pkl','rb'))
g_model = pickle.load(open('GradientBostingModel.pkl','rb'))
nb_model = pickle.load(open('NByesModel.pkl','rb'))
pac_model = pickle.load(open('PACmodel.pkl','rb'))
svm_model = pickle.load(open('SVMmodel.pkl','rb'))
vectorizer = pickle.load(open('vectorTFIDF.pkl', 'rb'))

def stemming(content):
    stemmed_content = re.sub('[^a-zA-Z]',' ',content)
    stemmed_content = stemmed_content.lower()
    stemmed_content = stemmed_content.split()
    stemmed_content = [port_stem.stem(word) for word in stemmed_content if not word in stopwords.words('english')]
    stemmed_content = ' '.join(stemmed_content)
    return stemmed_content

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from the request
        data = request.get_json(force=True)
        text = data['text']
        news=stemming(text)
        input_data=[news]
        # Preprocess the input using the vectorizer
        features = vectorizer.transform(input_data)

        # Make predictions using the model
        l_prediction = l_model.predict(features)
        d_prediction = d_model.predict(features)
        r_prediction = r_model.predict(features)
        g_prediction = g_model.predict(features)
        nb_prediction = nb_model.predict(features)
        pac_prediction = pac_model.predict(features)
        svm_prediction = svm_model.predict(features)

        # Map prediction to meaningful class labels
        class_labels = {0: "Fake News", 1: "Real News"}
        l_predicted_class = class_labels[l_prediction[0]]
        d_predicted_class = class_labels[d_prediction[0]]
        r_predicted_class = class_labels[r_prediction[0]]
        g_predicted_class = class_labels[g_prediction[0]]
        nb_predicted_class = class_labels[nb_prediction[0]]
        pac_predicted_class = class_labels[pac_prediction[0]]
        svm_predicted_class = class_labels[svm_prediction[0]]
         #Return the prediction as JSON
        response = {
            'Logistic Regression': l_predicted_class,
            'Decision Tree' : d_predicted_class,
            'Random Forest' : r_predicted_class,
            'Gradient Boosting' : g_predicted_class,
            'Naive Bayes' : nb_predicted_class,
            'Passive Aggressive Classifier' : pac_predicted_class,
            'Support Vector Machine' : svm_predicted_class,
            }
        return jsonify(response)

    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)