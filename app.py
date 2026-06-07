import matplotlib.pyplot as plt
import os
from flask import Flask, render_template, request
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import random

app = Flask(__name__)

# Load dataset
columns = ["duration","protocol_type","service","flag","src_bytes","dst_bytes",
"land","wrong_fragment","urgent","hot","num_failed_logins","logged_in",
"num_compromised","root_shell","su_attempted","num_root",
"num_file_creations","num_shells","num_access_files","num_outbound_cmds",
"is_host_login","is_guest_login","count","srv_count","serror_rate",
"srv_serror_rate","rerror_rate","srv_rerror_rate","same_srv_rate",
"diff_srv_rate","srv_diff_host_rate","dst_host_count","dst_host_srv_count",
"dst_host_same_srv_rate","dst_host_diff_srv_rate",
"dst_host_same_src_port_rate","dst_host_srv_diff_host_rate",
"dst_host_serror_rate","dst_host_srv_serror_rate",
"dst_host_rerror_rate","dst_host_srv_rerror_rate","label"]

train_data = pd.read_csv("KDDTrain+.txt", names=columns)
test_data = pd.read_csv("KDDTest+.txt", names=columns)

# Convert labels
train_data['label'] = train_data['label'].apply(lambda x: 0 if x == 'normal' else 1)
train_data['label'] = train_data['label'].apply(lambda x: 0 if x == 'normal' else 1)

# Combine
data = pd.concat([train_data, test_data])
print(data['label'].value_counts())
# Encoding
data = pd.get_dummies(data)

X = data.drop("label", axis=1)
y = data["label"]
print(y.value_counts())
model = RandomForestClassifier(n_estimators=100, max_depth=10, class_weight='balanced')
model.fit(X, y)
# Create graph (Attack vs Normal)
counts = y.value_counts()

plt.figure()
counts.plot(kind='bar')
plt.title("Attack vs Normal Traffic")
plt.xlabel("Class (0 = Normal, 1 = Attack)")
plt.ylabel("Count")

# Save graph image
if not os.path.exists("static"):
    os.makedirs("static")

plt.savefig("static/graph.png")
plt.close()
@app.route('/')
def home():
    return render_template("index.html", result="")

import random

@app.route('/predict', methods=['POST'])
def predict():
    normal_data = X[y == 0]
    attack_data = X[y == 1]

    # check if both exist
    if len(normal_data) > 0 and len(attack_data) > 0:
        if random.random() < 0.5:
            sample = normal_data.sample(1)
        else:
            sample = attack_data.sample(1)
    else:
        # fallback: random from all data
        sample = X.sample(1)

    result = model.predict(sample)

    if result[0] == 1:
        output = "⚠️ Attack Detected"
    else:
        output = "✅ Normal Traffic"

    return render_template("index.html", result=output)
if __name__ == "__main__":
    app.run(debug=True)
