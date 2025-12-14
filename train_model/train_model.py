import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib
from sklearn.model_selection import cross_val_score, StratifiedKFold

# 1. Muat Data
dataset = pd.read_csv('internet_service_churn.csv')

# 2. Hapus Kolom, Tangani Nilai Hilang
after_preprocessing = dataset.copy()
after_preprocessing.drop(['id'], axis=1, inplace=True)
after_preprocessing['reamining_contract'].fillna(0, inplace=True)
after_preprocessing['download_avg'].fillna(0, inplace=True)
after_preprocessing['upload_avg'].fillna(0, inplace=True)

# 3. Pisahkan Fitur dan Target
X = after_preprocessing.drop('churn', axis=1)
y = after_preprocessing['churn']

# 4. Latih Model dengan cv 10
model_dt = KNeighborsClassifier(
    algorithm='ball_tree', metric='cityblock', n_neighbors=7, weights='distance')
cv = StratifiedKFold(n_splits=10, shuffle=True, random_state=42)
scores = cross_val_score(model_dt, X, y, cv=cv, scoring='accuracy')
print(f'10-fold CV accuracy: {scores.mean():.4f} ± {scores.std():.4f}')
model_dt.fit(X, y)

# 5. Simpan Model dan Nama Kelas
joblib.dump(model_dt, 'model_knn.pkl')
joblib.dump(model_dt.classes_, 'model_knn_label.pkl')
