from sklearn import tree
import matplotlib.pyplot as plt



X = [
    [0, 0],  
    [0, 1],  
    [1, 0],  
    [1, 1]   
]


y = [0, 1, 1, 1]


model = tree.DecisionTreeClassifier()


model.fit(X, y)


plt.figure(figsize=(8,6))
tree.plot_tree(model,
               feature_names=["Outlook", "Temperature"],
               class_names=["No", "Yes"],
               filled=True)

plt.title("Decision Tree")
plt.show()