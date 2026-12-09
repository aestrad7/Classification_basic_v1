"""Compara LogisticRegression (modelo del notebook) vs RandomForest y GradientBoosting.
Mismo split que el notebook: StandardScaler sobre todo X, test_size=0.20, random_state=0."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

df = pd.read_csv("df1.csv")
x = StandardScaler().fit_transform(df.iloc[:, :-1].values)
y = df.iloc[:, -1].values
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.20, random_state=0)

modelos = {
    "LogisticRegression": LogisticRegression(),
    "RandomForest": RandomForestClassifier(n_estimators=300, random_state=0),
    "GradientBoosting": GradientBoostingClassifier(random_state=0),
}
print(f"{'modelo':20s} acc    prec_m recall_m f1_m")
for n, m in modelos.items():
    p = m.fit(x_train, y_train).predict(x_test)
    print(f"{n:20s} {accuracy_score(y_test,p):.4f} {precision_score(y_test,p,average='macro'):.4f} "
          f"{recall_score(y_test,p,average='macro'):.4f}  {f1_score(y_test,p,average='macro'):.4f}")
