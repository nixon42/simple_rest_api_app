from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
import joblib

# 1. Muat Data
iris = load_iris()
X, y = iris.data, iris.target 

# 2. Latih Model (Contoh: KNN)
model_knn = KNeighborsClassifier(n_neighbors=3)
model_knn.fit(X, y)

# 3. Simpan Model dan Nama Kelas
joblib.dump(model_knn, 'iris_model_knn.pkl')
joblib.dump(iris.target_names, 'iris_species_names.pkl')